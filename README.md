# Image Drop

Image Drop is a Windows app that turns image files, folders, ZIPs, documents and saved emails into organized JPEG batches. Processing happens on your computer. A supported linked Asteris Keystone email can open its remote study to retrieve JPEGs.

This is an independent adaptation of Dad Image Tool. Dad's app, releases and data are separate. Image Drop is currently a local review build; it has not been published.

## What it handles

- JPG/JPEG, PNG, HEIC/HEIF, WebP, TIFF and BMP.
- Folders and nested folders; ZIPs, nested ZIPs and Deflate64 compression.
- Embedded pictures from DOCX and PDF, rather than screenshots of document pages.
- Inline and attached pictures from saved EML and Outlook MSG files.
- Supported linked Asteris Keystone studies through the bundled viewer.
- Correct photo orientation, duplicate-name safety and useful source structure.
- Finished batches, preserved originals, Needs Attention and job history.

## Use it

Install Image Drop, open it, then put your source files in **Drop Images Here**. Finished JPEGs open automatically. Originals from successful jobs go to **Originals Archive**; incomplete or unsupported sources go to **Needs Attention**.

By default, data is under `Pictures\Image Drop`. The Windows installation and instance identity are separate from Dad Image Tool. The installer offers optional startup at sign-in.

See [the user guide](USER_GUIDE.md). The browser/ directory is an earlier design reference and is not the shipping app.

## Review build limitations

Automatic updates are disabled until an independent Image Drop release channel is configured and verified. Update verification code is retained. The local installer is unsigned; do not describe it as signed or warning-free. Real Keystone export needs an authorized live study and is not certified by unit tests or helper startup checks.

Website editing and publication are outside this task. No public download location is claimed.

## Development

Python runtime dependencies are in `internal/requirements.txt`. The Keystone helper uses .NET Framework 4.8 and WebView2. Packaging uses PyInstaller and Inno Setup. See `internal/scripts/build_image_drop.ps1` for the local build.

Run from this project directory:

```powershell
$env:PYTHONPATH = (Resolve-Path internal/src).Path
python -m unittest discover -s tests -v
python internal/src/main.py --self-test
```

Source baseline: Necropolite/dad-image-tool at revision 5378a6b81079cd1a5a4052d84d78698a5b8280cb. Core processing logic is retained; product identity, local storage identity, installer and release configuration are independent.
