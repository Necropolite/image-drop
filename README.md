# Image Drop

**Drop your files. Get organized JPEGs. Keep your originals.**

Image Drop is a Windows desktop app that takes the repetitive work out of preparing pictures. Put image files, folders, ZIP archives, documents, or saved emails into a drop folder. Image Drop finds the supported pictures, converts them to JPEG, and opens the finished batch.

There is no need to unpack archives or copy embedded pictures out of documents and emails by hand.

> **Current status:** Version 0.1.0 is a review build. The installer is unsigned, automatic updates are disabled, and a public download has not been published.

## Getting started

### Requirements

- A 64-bit Windows 10 or Windows 11 computer.
- For linked Asteris Keystone imports: .NET Framework 4.8, Microsoft Edge WebView2 Runtime, and an internet connection.

The installer includes the application's Python runtime and conversion libraries. You do not need to install Python to use Image Drop.

### Install

1. Run `Image-Drop-Setup.exe` from your trusted copy of the release files.
2. Choose the desktop shortcuts you want:
   - **Image Drop** opens the application.
   - **Drop Images Here** opens the input folder.
3. Optionally enable **Start Image Drop when I sign in**.
4. Finish setup and open Image Drop.

The two desktop shortcuts have independent checkboxes. You can select either, both, or neither; both are selected by default. Startup at sign-in is off by default. The app is also available from the Start menu.

### Convert your first batch

1. Save or download your source files normally.
2. Open Image Drop and click **Open Drop Folder**.
3. Put your files or folders into **Drop Images Here**.
4. Keep Image Drop running while it processes them.
5. The finished JPEG batch opens automatically when conversion completes.

Image Drop waits for files to finish copying before processing them. It creates dated output batches, preserves useful folder structure where practical, corrects photo orientation when metadata is available, and avoids overwriting duplicate filenames. Transparent areas are placed on a white background for JPEG output.

## Supported inputs

| Input | What Image Drop does |
| --- | --- |
| JPG/JPEG, PNG, HEIC/HEIF, WebP, TIFF, BMP | Converts supported images to JPEG. |
| Folders and nested folders | Searches their contents recursively. |
| ZIP archives | Processes supported contents, including nested ZIPs and Deflate64 compression. |
| DOCX documents | Extracts supported embedded pictures in document order. |
| PDF documents | Extracts embedded raster pictures at their embedded resolution where possible. |
| Saved EML emails | Extracts supported inline and attached pictures. |
| Saved Outlook MSG emails | Extracts supported picture attachments, including inline pictures stored as attachments. |
| Supported Asteris Keystone share emails | Uses the bundled viewer to retrieve the study's JPEG export. |

Documents and emails are treated as picture containers. Image Drop does not turn their text or whole pages into screenshots. If several pictures have been flattened into one image, separate originals may not be recoverable.

Videos, older `.doc` files, DICOM studies, and other unsupported formats are not converted. Sources that cannot be completed successfully are retained in **Needs Attention**.

## Where your files go

By default, Image Drop keeps its working files inside your Windows Pictures folder:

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

| Folder | Purpose |
| --- | --- |
| **Drop Images Here** | The input folder watched while the app is running. |
| **Finished** | JPEG output, grouped into dated batches. |
| **Originals Archive** | Unchanged source files moved here after successful processing. |
| **Needs Attention** | Sources that are unsupported, damaged, or could not be completed successfully. |

The folders stay separate. **View History** shows completed jobs, failures, and useful error details. A source with processing errors can have partial JPEG output, so check its history before treating the batch as complete.

## Privacy and linked studies

Normal image conversion and extraction from saved files happen on your computer. Image Drop does not upload those files to a conversion service or connect to your email account.

Linked Keystone imports are different: they contact Asteris to retrieve a shared study. Dropping a supported saved email while the app is running can open its study link and accept the provider's terms. Use only studies you are authorized to access. Existing linked emails present when the app starts are not opened automatically; their attached pictures can still convert.

If a linked import fails, export JPEGs or a ZIP through the original provider viewer and drop that download into Image Drop. Other providers' links are not opened automatically. Preserve original study files; exported JPEGs are convenience copies.

## Troubleshooting

- **Nothing happens:** Make sure Image Drop is running and that the source has finished downloading or copying.
- **A file needs attention:** Open **Needs Attention** and check **View History**. Keep the original for diagnosis or another attempt.
- **A document produced fewer pictures than expected:** Some files contain flattened page images, external links, or unsupported embedded content.
- **The Keystone viewer cannot open:** Check its .NET Framework and WebView2 requirements, or use the original provider viewer to export the pictures.

See the [User Guide](USER_GUIDE.md) for more detail.

## Updates and uninstalling

Automatic updates are disabled in this review build until an independent Image Drop release channel is configured and verified. The installer is unsigned; a supplied SHA-256 checksum can detect changes to a file, but it does not verify the publisher.

Running the trusted installer again repairs the application. Uninstall through Windows Settings or the Start menu entry. Repair and uninstall preserve Image Drop's separate Pictures folders and job history.

## Development

The app uses Python, Pillow, and format-specific extraction libraries. The linked-study viewer is a .NET Framework application using WebView2. Windows packaging uses PyInstaller and Inno Setup.

From the project directory, install the [Python dependencies](internal/requirements.txt), then run the automated checks:

```powershell
python -m pip install -r internal/requirements.txt
$env:PYTHONPATH = (Resolve-Path internal/src).Path
python -m unittest discover -s tests -v
python internal/src/main.py --self-test
```

To build the helper, app, and installer, install the .NET SDK and Inno Setup, then use the [build script](internal/scripts/build_image_drop.ps1):

```powershell
.\internal\scripts\build_image_drop.ps1 -InnoCompiler "C:\path\to\ISCC.exe"
```

The installer is written to `installer-output/Image-Drop-Setup.exe`, alongside its SHA-256 checksum. Build and validation details are recorded in [FEATURE_PARITY.txt](FEATURE_PARITY.txt), including capabilities still awaiting live acceptance testing. A passing startup self-test does not prove that a live provider export works.

### Project origin

Image Drop is an independent adaptation of Dad Image Tool, based on source revision `5378a6b81079cd1a5a4052d84d78698a5b8280cb`. It uses its own installation directory, data folders, Windows identity, and release configuration. The original application and releases remain separate.

The `browser/` directory contains an early interface experiment. The current product is the installable Windows application.
