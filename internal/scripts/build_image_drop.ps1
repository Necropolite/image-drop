param([Parameter(Mandatory=$true)][string]$InnoCompiler, [switch]$SkipInstaller)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
Push-Location (Join-Path $PSScriptRoot '..\..')
try {
    $env:PYTHONPATH = (Resolve-Path internal\src).Path
    python -m unittest discover -s tests -v
    if ($LASTEXITCODE) { throw 'Automated tests failed.' }
    python internal\src\build_icon.py Image-Drop.ico
    if ($LASTEXITCODE) { throw 'Icon generation failed.' }
    python internal\src\build_version_info.py version_info.txt
    if ($LASTEXITCODE) { throw 'Version metadata generation failed.' }
    dotnet restore internal\asteris-viewer\AsterisViewer.csproj --locked-mode
    if ($LASTEXITCODE) { throw 'Locked study viewer restore failed.' }
    dotnet build internal\asteris-viewer\AsterisViewer.csproj -c Release -o build\asteris-viewer --no-restore
    if ($LASTEXITCODE) { throw 'Study viewer build failed.' }
    python internal\src\build_installer_config.py
    if ($LASTEXITCODE) { throw 'Installer metadata generation failed.' }
    python -m PyInstaller --add-data 'build/asteris-viewer;asteris-viewer' --add-data 'third_party;third_party' --add-data 'LICENSE;legal' --add-data 'PRIVACY.md;legal' --add-data 'THIRD_PARTY_NOTICES.md;legal' --add-data 'CODE_SIGNING.md;legal' --distpath dist/release --workpath build/pyinstaller-release-clean --noconfirm --clean --onedir --windowed --name 'Image Drop' --icon Image-Drop.ico --version-file version_info.txt --exclude-module zipfile64 --collect-all pillow_heif --collect-all inflate64 --collect-all pymupdf --collect-all extract_msg internal\src\main.py
    if ($LASTEXITCODE) { throw 'Application packaging failed.' }
    $smoke = Start-Process -FilePath 'dist\release\Image Drop\Image Drop.exe' -ArgumentList '--self-test' -WindowStyle Hidden -Wait -PassThru
    if ($smoke.ExitCode) { throw 'Packaged application self-test failed.' }
    if ($SkipInstaller) { return }
    & $InnoCompiler 'installer\ImageDrop.iss'
    if ($LASTEXITCODE) { throw 'Installer compilation failed.' }
    python internal\scripts\normalize_installer_metadata.py 'installer-output\Image-Drop-Setup.exe'
    if ($LASTEXITCODE) { throw 'Installer identity normalization failed.' }
    $setup = Get-Item 'installer-output\Image-Drop-Setup.exe'
    $hash = (Get-FileHash -LiteralPath $setup.FullName -Algorithm SHA256).Hash.ToLower()
    "$hash  $($setup.Name)" | Set-Content ($setup.FullName + '.sha256') -Encoding ascii
    Write-Output $setup.FullName
} finally { Pop-Location }
