param([Parameter(Mandatory=$true)][string[]]$Files, [Parameter(Mandatory=$true)][string]$Version)
$ErrorActionPreference='Stop'
foreach ($file in $Files) {
    $item=Get-Item -LiteralPath $file
    $signature=Get-AuthenticodeSignature -LiteralPath $item.FullName
    if ($signature.Status -ne 'Valid') { throw "Invalid signature: $($item.Name)" }
    if (-not $signature.TimeStamperCertificate) { throw "Missing trusted timestamp: $($item.Name)" }
    if ($signature.SignerCertificate.Subject -notmatch '(^|,\s*)CN=SignPath Foundation(,|$)') { throw "Unexpected signing publisher: $($item.Name)" }
    if ($item.VersionInfo.ProductName -ne 'Image Drop' -or $item.VersionInfo.ProductVersion -ne $Version) { throw "Unexpected product/version metadata: $($item.Name)" }
}
Write-Output 'Signatures, timestamps, publisher and product metadata verified.'
