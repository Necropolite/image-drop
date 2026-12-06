"""Package the corresponding project source without runtime/user data or Git state."""
from pathlib import Path
import hashlib
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'internal/src'))
from version import APP_VERSION

def main():
    destination=ROOT/'installer-output'
    destination.mkdir(exist_ok=True)
    target=destination/f'Image-Drop-{APP_VERSION}-Source.zip'
    excluded={'.git','build','dist','installer-output','__pycache__','obj','bin','.venv','.pytest_cache'}
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(ROOT.rglob('*')):
            rel=path.relative_to(ROOT)
            if not path.is_file() or any(part in excluded for part in rel.parts):continue
            if rel.as_posix()=='installer/generated.iss' or path.name in {'Image-Drop.ico','version_info.txt'} or path.suffix in {'.pyc','.spec'}:continue
            archive.write(path,'Image Drop/'+rel.as_posix())
    digest=hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_name(target.name+'.sha256').write_text(f'{digest}  {target.name}\n',encoding='ascii')
    print(target)

if __name__=='__main__':main()
