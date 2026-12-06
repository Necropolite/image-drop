# Privacy

Image Drop normally works on files already saved on your computer. It reads the files you put in its drop folder, writes JPEGs locally, and moves the originals into its archive or Needs Attention folder. Its local job history includes filenames, output paths, counts and processing errors.

Image Drop does not add analytics, advertising, accounts or a file-upload service. It does not sign in to your email account. You control how long the local pictures, originals and history are kept. Uninstalling the app leaves those files in place.

## Linked Asteris Keystone studies

If you drop a supported saved Keystone share email while Image Drop is running, the app can open the share through its WebView2-based viewer and request JPEG downloads. This contacts Asteris and its study resources. The share link can contain recipient-specific access information. The workflow can accept the provider's terms; only drop shares you have permission to access.

Existing linked emails in the drop folder at startup are not opened automatically. To avoid a linked import, export JPEGs or a ZIP through the original viewer and drop those files instead. Other providers' links are not opened automatically.

Temporary study request files and viewer sessions are normally cleaned after import. If completed downloads cannot be imported, some downloaded files may be retained locally for recovery. The app avoids putting study URLs into its error messages.

Asteris controls its service and its privacy practices. Microsoft Edge WebView2 and Windows also have their own network behavior and privacy settings; see [Microsoft's privacy statement](https://privacy.microsoft.com/privacystatement) and [WebView2 documentation](https://learn.microsoft.com/microsoft-edge/webview2/). Image Drop does not claim to control those services.

## Updates

Automatic update checks are disabled in this build. A future version may contact the project's release service when checking for an update; that behavior must be documented before it is enabled.

## Reporting a problem

Do not post private pictures, saved emails, study links or job histories containing personal information in public GitHub issues. Start with a description and a non-sensitive sample. Use the repository's private security reporting option for security-sensitive reports when it is available.
