# Image Drop User Guide

## Install and open

Image Drop is for 64-bit Windows 10 or later. Linked Keystone imports require .NET Framework 4.8 and Microsoft Edge WebView2 Runtime. This review build is not yet a public release, and its installer is unsigned. Only install a copy whose source you trust; a SHA-256 checksum detects a changed file but does not verify its publisher.

Run **Image-Drop-Setup.exe** and follow setup. The installer has separate checkboxes for the **Image Drop** desktop shortcut and the **Drop Images Here** desktop shortcut, so you can choose either, both, or neither. Both are selected by default. **Start Image Drop when I sign in** is a separate option and off by default. You can open the app from the Start menu at any time.

## Convert your files

1. Save or download the original files normally.
2. Open Image Drop and its **Drop Images Here** folder.
3. Put pictures, folders, ZIPs, DOCX, PDF, EML or MSG files into that folder.
4. Wait for processing. The finished JPEG batch opens automatically.

Keep the app running for folder watching. Items dropped together stay in one batch. Phone-photo orientation is corrected when metadata is present; transparency is flattened for JPEG output. Duplicate names do not overwrite existing results.

## Supported content

Image formats: JPG/JPEG, PNG, HEIC/HEIF, WebP, TIFF and BMP.

Folders are searched recursively. ZIP files can contain more folders, ZIPs, supported documents and images. Deflate64 ZIPs are supported. Archive safety checks limit nesting, extracted size and file counts.

DOCX extraction keeps supported embedded pictures in document order. PDF extraction retrieves embedded raster pictures at their embedded resolution where possible. It does not render whole pages as screenshots. If photos were flattened into a single image, separate originals may not be recoverable.

Saved EML and Outlook MSG files can contain inline and attached pictures. Image Drop reads the saved file; it does not log into your email account. Classic Outlook is not required to stay open while a saved MSG is processed.

Videos, old DOC files and unsupported formats are retained in Needs Attention. Image Drop does not read DICOM studies; use the original viewer and preserve the study originals.

## Linked Keystone emails

A supported Asteris Keystone study link can be imported from a saved EML or MSG dropped while Image Drop is running. This workflow accesses the remote provider and can accept its terms. Only use studies you are authorized to access. Existing linked emails present at app startup do not open automatically; attachments can still convert.

If import fails, use the original email's viewer to export JPEGs or a ZIP, then drop that download into Image Drop. Other providers' links are not opened automatically. JPEGs are convenience copies, not replacements for original studies.

## Where your files go

```text
Pictures\Image Drop\
  Drop Images Here\
  Finished\
  Originals Archive\
  Needs Attention\
  job-history.jsonl
```

Successful sources are kept unchanged in Originals Archive. Damaged, unsupported or incomplete sources go to Needs Attention. View History shows job outcomes and useful error details. Inspect partial results rather than assuming every source completed.

Dad Image Tool's installation, Pictures folders and shortcuts are separate.

## Updates, repair and uninstall

This review build does not automatically check for updates. A separate Image Drop release channel must be set up before that feature is enabled.

Reinstall the trusted Image Drop installer to repair the app. Uninstall through Windows Settings. Repair and uninstall are designed to preserve the Pictures data folders and history.

## If something fails

Check Needs Attention and History first. Ensure the source finished downloading or copying. Keep the original when reporting a problem. Password-protected, corrupt or unusually encoded content may require manual extraction. If the linked-study viewer cannot open, check that WebView2 is installed and use the original provider viewer if necessary.
