# Changes

## 0.1.1 — open-source review build

- Released Image Drop's own code under AGPL-3.0-only, with dependency notices, privacy information and a proposed code-signing policy.
- Replaced the ZIP wrapper with an independently written Deflate64 reader using inflate64. Kept archive extraction support and added streaming, seek and CRC regression checks.
- Updated Pillow and pillow-heif. The new HEIC decoder reports libheif 1.23.7, replacing a version affected by published security advisories.
- Made the study helper's product name and version match the main application.
- Added a locked Windows build environment, NuGet lock, GitHub-hosted validation and optional signing stages that remain disabled pending approval.
- Included the project license and privacy notice in setup and third-party notices in the packaged app.

This build is unsigned. It is being prepared for a SignPath Foundation application; no Foundation approval or signing certificate is claimed.

## 0.1.0 — initial local review

- Created Image Drop as a separate adaptation of Dad Image Tool.
- Gave it its own application name, Windows identity, install location and picture folders.
- Kept conversion, document/email extraction, original preservation, job history and supported linked-study imports.
- Split the desktop shortcuts into independent installer choices.
- Left automatic updates disabled until a separate release channel is ready.
