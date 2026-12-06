# SignPath preparation

This folder contains proposed artifact configurations for an application to SignPath Foundation. They are not activated signing permissions and do not imply acceptance.

## Before applying

- Publish this AGPL-3.0-only project and a documented unsigned review release with matching source.
- Check the bundled dependency notices and matching source materials, including the native HEIF/MuPDF components.
- Confirm GitHub MFA for the maintainer. The authenticated API did not report its status.
- Create a SignPath account with MFA and read the Foundation's current terms.
- Review the [code signing policy](../CODE_SIGNING.md) and [privacy policy](../PRIVACY.md).
- Use the successful GitHub-hosted build as verifiable provenance. Do not claim local validation is a hosted build.
- Be candid that Image Drop is new and has little public reputation. Foundation acceptance is discretionary.

Do not claim that signing has been provided before approval. The required Foundation attribution is recorded conditionally in the code-signing policy and must be updated when service is actually granted.

## Proposed signing setup after acceptance

Create two artifact configurations from `application-binaries.xml` and `installer.xml`, using slugs `application-binaries` and `installer`. Both expect GitHub's normal ZIP artifact wrapper. They sign only named Image Drop executables, enforce product name and version, and leave third-party libraries unchanged.

Link the project to GitHub's trusted build system. Restrict production origin to this repository and its reviewed default branch. Configure the SignPath policy to require human approval of **every** signing request. Assign Clint Ramey as proposed approver only after he confirms that role in the service.

The GitHub environment `release-signing` has been created with a `main` branch restriction and required review by Necropolite. `SIGNPATH_ENABLED` is explicitly false. Do not enable signing until these restrictions have been checked. Some personal-repository approval settings differ by GitHub plan; if an environment gate cannot enforce the intended approval, leave signing disabled and resolve it with SignPath first. SignPath's own approval gate remains required.

Set repository/environment variables:

```text
SIGNPATH_ENABLED=true                  # only after acceptance and gate verification
SIGNPATH_ORGANIZATION_ID=<assigned value>
SIGNPATH_PROJECT_SLUG=<assigned value>
SIGNPATH_SIGNING_POLICY_SLUG=<approved production policy>
```

Store the submitter token as the protected environment secret `SIGNPATH_API_TOKEN`. Never commit it or place it in the application.

Run **Build and validate Image Drop** manually from `main` with **sign** enabled. Normal pushes and pull requests build unsigned review artifacts without a SignPath token. The signed run requests app/helper signing, verifies the returned binaries, builds the installer, requests installer signing, verifies it, and calculates the final checksum. Each signing stage waits for the configured manual approval.

Publishing a release is separate and deliberate. The workflow does not automatically create a public release, and a missing signing configuration does not fall back to publishing unsigned files as signed.

## Configuration checks

The XML uses the documented schema `http://signpath.io/artifact-configuration/v1`. Validate it against SignPath's current schema and test a non-production policy during onboarding. Actual signing cannot be tested until SignPath assigns the account, project, policy and certificate.

The unsigned installer contains an Inno Setup-generated uninstaller. The outer installer signature does not imply the uninstaller or third-party files are re-signed.

Sources: [Foundation requirements](https://signpath.org/terms), [GitHub integration](https://docs.signpath.io/trusted-build-systems/github), [artifact configuration](https://docs.signpath.io/artifact-configuration/syntax).
