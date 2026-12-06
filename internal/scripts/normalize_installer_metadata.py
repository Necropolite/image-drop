"""Remove Inno Setup's fixed-field padding before requesting a signature.

Keep the existing VERSIONINFO allocation and every installer payload byte in
place. Refuse signed files, unexpected product identities or insufficient space.
"""
from pathlib import Path
import hashlib
import struct
import sys

import pefile

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'internal/src'))
from version import APP_NAME, APP_VERSION


def normalize(path: Path) -> None:
    original=path.read_bytes()
    image=pefile.PE(data=original)
    if image.OPTIONAL_HEADER.DATA_DIRECTORY[4].Size:
        raise ValueError('Refusing to change an already signed installer.')
    overlay=image.get_overlay_data_start_offset()
    if overlay is None:
        raise ValueError('Installer overlay is missing.')
    data=bytearray(original)
    found={}
    for group in image.FileInfo:
        for node in group:
            for table in getattr(node,'StringTable',[]):
                for key,expected in [(b'ProductName',APP_NAME),(b'ProductVersion',APP_VERSION)]:
                    if key not in table.entries:continue
                    actual=table.entries[key].decode('utf-8')
                    if actual.rstrip(' ')!=expected:
                        raise ValueError('Unexpected installer identity: '+key.decode())
                    key_offset,value_offset=table.entries_offsets[key]
                    capacity=(table.entries_lengths[key][1]+1)*2
                    encoded=(expected+'\0').encode('utf-16-le')
                    block=key_offset-6
                    block_length,old_length,value_type=struct.unpack_from('<HHH',data,block)
                    if value_type!=1 or len(encoded)>capacity or value_offset+capacity>overlay or block_length<6:
                        raise ValueError('Unexpected VERSIONINFO allocation.')
                    data[value_offset:value_offset+capacity]=encoded+b'\0'*(capacity-len(encoded))
                    struct.pack_into('<H',data,block+2,len(encoded)//2)
                    found[key]=True
    if set(found)!={b'ProductName',b'ProductVersion'}:
        raise ValueError('Required installer product fields are missing.')
    patched=pefile.PE(data=bytes(data))
    checksum=patched.generate_checksum()
    struct.pack_into('<I',data,patched.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),checksum)
    if len(data)!=len(original) or data[overlay:]!=original[overlay:]:
        raise ValueError('Installer payload changed unexpectedly.')
    check=pefile.PE(data=bytes(data))
    for group in check.FileInfo:
        for node in group:
            for table in getattr(node,'StringTable',[]):
                for key,expected in [(b'ProductName',APP_NAME),(b'ProductVersion',APP_VERSION)]:
                    if key in table.entries and table.entries[key].decode('utf-8')!=expected:
                        raise ValueError('Normalized identity did not round-trip.')
    path.write_bytes(data)
    print('Installer identity normalized in place; payload SHA-256 unchanged: '+hashlib.sha256(data[overlay:]).hexdigest())


if __name__=='__main__':
    normalize(Path(sys.argv[1]))
