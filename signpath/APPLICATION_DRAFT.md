# Image Drop — application draft

This is a draft for Clint to review and use in SignPath's application. It has not been submitted. Complete the account and public-release checks in [README.md](README.md) first.

**Project:** Image Drop

**Maintainer:** Clint Ramey, GitHub [Necropolite](https://github.com/Necropolite)

**Repository:** [Necropolite/image-drop](https://github.com/Necropolite/image-drop), published publicly under AGPL-3.0-only. Attach the successful hosted-build and current unsigned-review-release links before submitting.

**License:** AGPL-3.0-only for Image Drop's own code. Dependencies retain their respective open-source licenses. Image Drop does not offer commercial dual licensing. PyMuPDF and some native codec projects offer alternative commercial licensing upstream; Image Drop uses their open-source distributions and should disclose this if SignPath needs clarification of its dependency conditions.

**What the application does:** Image Drop is a Windows desktop utility that converts pictures to JPEG and extracts embedded pictures from ZIP archives, DOCX/PDF documents, and saved EML/MSG emails. It watches a local drop folder, groups output into batches, preserves original sources, retains failed inputs in Needs Attention, and records local job history.

**Network behavior:** Normal conversion is local. A user-initiated drop of a supported Asteris Keystone share email can open the shared study through WebView2 and download JPEGs. This is documented in the README, installer privacy notice and privacy policy. There is no added analytics, advertising, user account or conversion upload service. Automatic updates are disabled pending a separate verified release channel.

**History and reputation:** Image Drop is a new public-facing adaptation of the maintainer's Dad Image Tool. It has been built and tested locally and in GitHub-hosted Windows builds. The current suite has 71 tests, with packaged startup and isolated install/repair/uninstall checks. Clint has reported the saved-email and linked-study workflows working in his own use. No public user count, downloads, third-party endorsement or established reputation is claimed. Use the current public release link and the successful hosted build linked from that release. The initial successful hosted build is https://github.com/Necropolite/image-drop/actions/runs/47682339056; use the newer successful release build when available.

**Build process:** GitHub-hosted Windows runners, committed Python dependency lock and NuGet lock, pinned GitHub actions, automated regression tests, packaged runtime self-tests and isolated installer validation. The workflow uploads artifacts for origin verification before requesting signing. Production signing is disabled until Foundation acceptance and approval-policy configuration.

**Artifacts to sign:** Image Drop.exe, ImageDropAsterisViewer.exe, and Image-Drop-Setup.exe. Product metadata is intended to match Image Drop and the current application version. Third-party dependencies are not re-signed as project-owned code.

**Proposed roles:** Maintainer/committer/reviewer: Clint Ramey. Proposed signing approver: Clint Ramey, subject to his service-account confirmation. Require MFA and manual production approval for each signing request. Confirm whether SignPath needs an additional independent approver for this sole-maintainer project.

**Supporting documents:** README, LICENSE, THIRD_PARTY_NOTICES.md, PRIVACY.md, CODE_SIGNING.md, CONTRIBUTING.md, SECURITY.md, dependency source inventory, current release/source assets, and successful GitHub Actions build.

**Items to confirm before submission:** GitHub MFA; SignPath account/MFA; public repository and release URLs; hosted-build success; corresponding native/dependency source completeness; the Foundation's interpretation of upstream alternative commercial licensing; and suitability of this new sole-maintainer project for reputation review.
