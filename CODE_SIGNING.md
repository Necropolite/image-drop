# Code signing policy

Image Drop is being prepared for an application to SignPath Foundation. It has not been accepted, no signing certificate has been assigned, and the current review builds are unsigned.

If accepted, the required attribution will be:

> Free code signing provided by [SignPath.io](https://signpath.io), certificate by [SignPath Foundation](https://signpath.org).

The Foundation's name would appear as the certificate publisher. That would identify the signing service; it would not make Image Drop a Microsoft or SignPath product.

## People and responsibilities

- Maintainer, committer and reviewer: Clint Ramey ([Necropolite](https://github.com/Necropolite)).
- Proposed release-signing approver: Clint Ramey. This role must be confirmed in SignPath during onboarding.
- Outside contributions require maintainer review, including changes to build files and workflows.
- Maintainers and signing approvers must use MFA for GitHub and SignPath. GitHub MFA was not exposed by the current API session and must be confirmed by Clint; no account setting is claimed to have been changed.

## What may be signed

Only Image Drop's own application, study helper and installer, built from the public project source in a GitHub-hosted workflow. Signing configurations use exact filenames and enforce product name and version. Third-party DLLs, Python components, codecs and Microsoft assemblies must not be re-signed as Image Drop.

The application and helper are signed before the installer is compiled. The resulting installer is then submitted as a separate signing artifact. The installer contains third-party Inno Setup uninstallation code; signing the outer installer does not imply every bundled third-party executable is re-signed.

Every production signing request needs explicit human approval under a SignPath policy configured to require approval. The workflow also uses a protected GitHub environment. Do not enable production signing until the approver and source restrictions have been configured and tested.

## Build and release rules

1. Use the reviewed source on the default branch, or an approved release tag.
2. Build on GitHub-hosted Windows runners with the committed dependency lock file.
3. Run the automated tests and packaged self-tests. Attach installer validation results.
4. Upload the unsigned binaries as a GitHub workflow artifact for origin verification.
5. Submit them through the official SignPath GitHub action. A local unsigned download is not substituted for a hosted artifact.
6. Verify valid, timestamped signatures on returned Image Drop files and confirm their product/version metadata.
7. Calculate release checksums after signing and attach the matching source and dependency materials.

Signing is disabled unless explicitly enabled in repository configuration after Foundation approval. A missing token, unknown configuration, failed signature check or missing approval must stop signing; it must never silently publish an unsigned file as signed.

## Privacy and service terms

See [PRIVACY.md](PRIVACY.md) for local file handling and the user-initiated Keystone network workflow. SignPath receives build artifacts and build provenance, not the user's pictures or saved emails.

The application is subject to [SignPath Foundation's requirements](https://signpath.org/terms). Acceptance and project-reputation assessment belong to SignPath; this policy is not a statement of eligibility or approval.
