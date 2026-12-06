# Third-party software

Image Drop uses the following third-party packages. Their original license terms and copyright notices continue to apply. Image Drop itself uses AGPL-3.0-only; that does not relicense these dependencies.

The exact tested package versions, upstream links, source archive URLs and SHA-256 values are recorded in [the dependency inventory](third_party/python-dependencies.json). The build uses [requirements-lock.txt](requirements-lock.txt).

| Package | Version | Notices |
| --- | --- | --- |
| altgraph | 0.17.5 | [LICENSE](third_party/altgraph/LICENSE) |
| beautifulsoup4 | 4.15.0 | [AUTHORS](third_party/beautifulsoup4/AUTHORS), [LICENSE](third_party/beautifulsoup4/LICENSE) |
| cffi | 2.1.1 | [LICENSE](third_party/cffi/LICENSE) |
| colorclass | 2.2.2 | [LICENSE](third_party/colorclass/LICENSE) |
| compressed-rtf | 1.0.7 | [LICENSE](third_party/compressed-rtf/LICENSE) |
| cryptography | 50.0.0 | [LICENSE](third_party/cryptography/LICENSE), [LICENSE.APACHE](third_party/cryptography/LICENSE.APACHE), [LICENSE.BSD](third_party/cryptography/LICENSE.BSD) |
| easygui | 0.98.3 | [LICENSE](third_party/easygui/LICENSE) |
| ebcdic | 2.0.1 | [LICENSE.txt](third_party/ebcdic/LICENSE.txt) |
| extract-msg | 0.56.1 | [LICENSE.txt](third_party/extract-msg/LICENSE.txt) |
| inflate64 | 1.0.4 | [COPYING](third_party/inflate64/COPYING) |
| lark | 1.3.1 | [LICENSE](third_party/lark/LICENSE) |
| msoffcrypto-tool | 6.0.0 | [LICENSE.txt](third_party/msoffcrypto-tool/LICENSE.txt), [NOTICE.txt](third_party/msoffcrypto-tool/NOTICE.txt) |
| olefile | 0.47 | [LICENSE.txt](third_party/olefile/LICENSE.txt), [License.html](third_party/olefile/License.html), [License.md](third_party/olefile/License.md), [olefile_LICENSE.txt](third_party/olefile/olefile_LICENSE.txt) |
| oletools | 0.60.2 | [COPYING](third_party/oletools/COPYING), [LICENSE.md](third_party/oletools/LICENSE.md), [LICENSE.txt](third_party/oletools/LICENSE.txt), [License.html](third_party/oletools/License.html), [oletools_doc_License.md](third_party/oletools/oletools_doc_License.md), [oletools_thirdparty_xglob_LICENSE.txt](third_party/oletools/oletools_thirdparty_xglob_LICENSE.txt), [oletools_thirdparty_xxxswf_LICENSE.txt](third_party/oletools/oletools_thirdparty_xxxswf_LICENSE.txt) |
| packaging | 26.3 | [LICENSE](third_party/packaging/LICENSE), [LICENSE.APACHE](third_party/packaging/LICENSE.APACHE), [LICENSE.BSD](third_party/packaging/LICENSE.BSD) |
| pcodedmp | 1.2.6 | [LICENSE](third_party/pcodedmp/LICENSE) |
| pefile | 2024.8.26 | [LICENSE](third_party/pefile/LICENSE) |
| pillow | 12.3.0 | [LICENSE](third_party/pillow/LICENSE) |
| pillow-heif | 1.9.0 | [LICENSE.txt](third_party/pillow-heif/LICENSE.txt), [pillow_heif-1.9.0.dist-info_licenses_LICENSES_bundled.txt](third_party/pillow-heif/pillow_heif-1.9.0.dist-info_licenses_LICENSES_bundled.txt) |
| pycparser | 3.0 | [LICENSE](third_party/pycparser/LICENSE) |
| pyinstaller | 6.22.2 | [COPYING.txt](third_party/pyinstaller/COPYING.txt) |
| pyinstaller-hooks-contrib | 2026.6 | [LICENSE](third_party/pyinstaller-hooks-contrib/LICENSE) |
| pymupdf | 1.28.2 | [COPYING](third_party/pymupdf/COPYING) |
| pyparsing | 3.3.2 | [LICENSE](third_party/pyparsing/LICENSE) |
| pywin32-ctypes | 0.2.3 | [LICENSE.txt](third_party/pywin32-ctypes/LICENSE.txt) |
| red-black-tree-mod | 1.22 | [COPYING](third_party/red-black-tree-mod/COPYING) |
| rtfde | 0.1.2.2 | [LICENSE](third_party/rtfde/LICENSE) |
| setuptools | 65.5.0 | [LICENSE](third_party/setuptools/LICENSE) |
| soupsieve | 2.9.2 | [LICENSE.md](third_party/soupsieve/LICENSE.md) |
| typing-extensions | 4.16.0 | [LICENSE](third_party/typing-extensions/LICENSE) |
| tzdata | 2026.3 | [LICENSE](third_party/tzdata/LICENSE), [LICENSE_APACHE](third_party/tzdata/LICENSE_APACHE) |
| tzlocal | 5.4.4 | [LICENSE.txt](third_party/tzlocal/LICENSE.txt) |
| win-unicode-console | 0.5 | [LICENSE](third_party/win-unicode-console/LICENSE) |

## Additional runtime components

- Microsoft.Web.WebView2 SDK 1.0.3650.58: [license](third_party/webview2-sdk/LICENSE.txt). The separately installed Microsoft Edge WebView2 Runtime is a system prerequisite governed by Microsoft's terms.
- Python and its included components: [license](third_party/python/LICENSE.txt). Tcl/Tk notices are also copied from the bundled runtime during packaging.
- pillow-heif includes native codecs. Preserve its bundled-license notice and consult [actual codec versions](third_party/heif-runtime-versions.json); the upstream notice has historical source links that do not match every current binary version. A corresponding-source bundle must include the actual versions shipped.

## Source availability

The project source release includes Image Drop's application code, helper, tests, packaging scripts, lock file, policies, notices, and dependency source inventory. Public binary releases must also make the matching dependency/native-code source available as required by their licenses. The preparation checklist tracks this; package metadata alone is not a claim of complete source-license compliance.

No zipfile64 code is included in the new build. Deflate64 reading uses an independently written adapter over the LGPL-licensed inflate64 library.

The prepared dependency-source release bundle contains the exact Python source archives and the native versions recorded in [native-sources.json](third_party/native-sources.json), with SHA-256 values. The MuPDF archive includes its third-party source trees. Publish that bundle alongside the matching installer and project source.
