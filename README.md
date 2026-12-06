# Image Drop

Image Drop is a Windows app for getting pictures out of the files people send you and saving them as JPEGs. You can drop in pictures, folders, ZIP files, documents, or saved emails. It handles the conversion and keeps your originals.

I wanted something you could install and use without having to unpack everything or copy pictures out of documents by hand.

Version 0.1.1 is being prepared for an open-source release. Review builds are unsigned, and automatic updates are turned off for now. Signed releases will be labeled separately if the signing application is accepted.

## Installing it

You'll need a 64-bit Windows 10 or Windows 11 computer. Python and the conversion libraries are included in the installer.

Run `Image-Drop-Setup.exe` from your trusted copy of the release files and follow the setup steps. You can choose which desktop shortcuts you want:

- **Image Drop** opens the app.
- **Drop Images Here** opens the folder where you put your files.

Both boxes start checked, but you can choose either one, both, or neither. There's a separate option to start Image Drop when you sign in to Windows. That one starts unchecked.

You can also open Image Drop from the Start menu.

## Using it

1. Open Image Drop.
2. Click **Open Drop Folder**, or use the **Drop Images Here** shortcut.
3. Put your files in that folder.
4. Leave the app running while it works.

When it's finished, the folder containing your JPEGs opens automatically.

You can drop in several files at once. Image Drop waits for files to finish copying, puts the results in dated batches, and keeps the folder structure where it can. It also corrects picture orientation when that information is available and gives duplicate filenames different names so they don't overwrite each other. Transparent backgrounds become white when saved as JPEGs.

## What you can put in it

- JPG/JPEG, PNG, HEIC/HEIF, WebP, TIFF, and BMP pictures.
- Folders, including folders inside other folders.
- ZIP files, including nested ZIPs and Deflate64 ZIPs.
- DOCX and PDF files with embedded pictures.
- Saved EML and Outlook MSG emails with attached or inline pictures.
- Supported Asteris Keystone share emails, using the included viewer.

For documents and emails, it pulls out the pictures stored in the file. It doesn't take screenshots of the pages. If a PDF already has several pictures combined into one image, it may only be able to recover that combined image.

It doesn't convert videos, old `.doc` files, or DICOM studies. Files it can't finish go into **Needs Attention** so you can check them yourself.

## Where your files go

Everything is kept under **Image Drop** in your Windows Pictures folder:

```text
Pictures/
└── Image Drop/
    ├── Drop Images Here/
    ├── Finished/
    │   └── Dated batch/
    ├── Originals Archive/
    ├── Needs Attention/
    └── job-history.jsonl
```

- **Drop Images Here** is where you put files for the app to process.
- **Finished** holds the converted JPEGs.
- **Originals Archive** holds the original files after a successful conversion. They're moved here unchanged.
- **Needs Attention** holds files that were damaged, unsupported, or had a problem during processing.

Those folders stay separate. You can use **View History** to see what happened with a file. If something only converted partway, check the history before assuming you have all the pictures.

## A few things to know

Regular conversion happens on your computer. Image Drop doesn't upload your files to a conversion service or sign in to your email account. You save the email first, then drop that saved file into the folder.

Keystone study links do need an internet connection. That feature uses .NET Framework 4.8 and Microsoft Edge WebView2 Runtime. Dropping a supported share email while the app is running can open the study and accept Asteris's terms, so only use studies you have permission to access. Linked emails already waiting in the folder when the app starts aren't opened automatically, although their attachments can still convert.

If that import doesn't work, open the original provider viewer, download JPEGs or a ZIP, and drop those into Image Drop. Other providers' links aren't opened automatically. Keep the original study files; the JPEGs are just copies for convenience.

The checksum supplied with the installer lets you check whether the file has changed. It doesn't prove who published it. This review build is unsigned, and the separate update channel still needs to be set up.

## If something goes wrong

First, make sure the app is running and the file has finished downloading or copying. Then check **Needs Attention** and **View History**. Keep the original file if you need to try again or work out what happened.

Some documents store pictures as links or combine them into one image. Image Drop can only extract the supported pictures actually stored in the file.

If the Keystone viewer won't open, check that .NET Framework 4.8 and WebView2 are installed. You can still download the pictures through the original viewer and drop those in instead.

There's more detail in the [User Guide](USER_GUIDE.md).

## Repairing or removing it

You can run the trusted installer again to repair the app. To remove it, use Windows Settings or its Start menu uninstall entry. Repairing or uninstalling leaves your Pictures folders and job history in place.

## Working on the code

The main app is Python. The Keystone viewer uses .NET Framework and WebView2. The Windows build uses PyInstaller and Inno Setup.

From the project folder, install the [dependencies](internal/requirements.txt) and run the checks:

```powershell
python -m pip install -r requirements-lock.txt
$env:PYTHONPATH = (Resolve-Path internal/src).Path
python -m unittest discover -s tests -v
python internal/src/main.py --self-test
```

With the .NET SDK and Inno Setup installed, the [build script](internal/scripts/build_image_drop.ps1) builds the viewer, app, and installer:

```powershell
.\internal\scripts\build_image_drop.ps1 -InnoCompiler "C:\path\to\ISCC.exe"
```

The installer and its checksum end up in `installer-output/`. [FEATURE_PARITY.txt](FEATURE_PARITY.txt) records what's been tested and what still needs checking with real files or a live study. A startup check passing doesn't mean a live Keystone download has been tested.

Image Drop is based on Dad Image Tool, starting from revision `5378a6b81079cd1a5a4052d84d78698a5b8280cb`. It has its own install folder, data folders, Windows identity, and release settings. Dad Image Tool stays separate.

The `browser/` folder is an earlier experiment. The app we're building now installs on Windows.

## License

Image Drop's own code is available under the [GNU Affero General Public License, version 3](LICENSE), identified as AGPL-3.0-only. You can use it, change it, and share it under that license. Third-party code keeps its own license; see [the dependency notices](THIRD_PARTY_NOTICES.md).

## Code signing policy

We're preparing an application to SignPath Foundation. No approval or signing certificate has been granted yet. See the [code signing policy](CODE_SIGNING.md) for the proposed approver, build rules and signing restrictions, and the [privacy policy](PRIVACY.md) for local files and linked-study access.

If you'd like to help with the project, see [CONTRIBUTING.md](CONTRIBUTING.md). Please follow [SECURITY.md](SECURITY.md) when reporting a security issue.
