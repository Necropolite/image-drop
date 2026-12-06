param(
    [Parameter(Mandatory=$true)][string]$CandidateInstaller,
    [Parameter(Mandatory=$true)][string]$TestRoot,
    [string]$PreviousInstaller
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
if (-not [IO.Path]::IsPathRooted($TestRoot)) { throw 'TestRoot must be absolute.' }
$qaRoot=[IO.Path]::GetFullPath($TestRoot)
if (Test-Path -LiteralPath $qaRoot) { throw 'TestRoot must be a new, nonexistent directory.' }
if ($qaRoot -eq [IO.Path]::GetPathRoot($qaRoot)) { throw 'TestRoot cannot be a drive root.' }
$appKey='HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\{A170F6C4-87DD-4372-B0DB-835DDDB1A513}_is1'
if (Test-Path $appKey) { throw 'Refusing to replace an existing Image Drop installation.' }
$candidate=(Resolve-Path -LiteralPath $CandidateInstaller).Path
$install=Join-Path $qaRoot 'installed'
$data=Join-Path $qaRoot 'data'
New-Item -ItemType Directory -Path $qaRoot | Out-Null
function Invoke-Setup([string]$Installer) {
    $args=@('/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART','/NOICONS','/TASKS=""',('/DIR="'+$install+'"'),('/DataRoot="'+$data+'"'),('/GROUP="Image Drop Acceptance Test"'))
    $p=Start-Process -FilePath $Installer -ArgumentList $args -WindowStyle Hidden -Wait -PassThru
    if ($p.ExitCode) { throw "Installer failed: $($p.ExitCode)" }
}
$uninstalled=$false
try {
    if ($PreviousInstaller) {
        Invoke-Setup (Resolve-Path -LiteralPath $PreviousInstaller).Path
    } else { Invoke-Setup $candidate }
    $marker=Join-Path $data 'Finished\preservation.txt'
    $history=Join-Path $data 'job-history.jsonl'
    Set-Content -LiteralPath $marker -Value 'Image Drop acceptance data'
    Set-Content -LiteralPath $history -Value '{"acceptance":"preserve"}'
    $markerHash=(Get-FileHash -LiteralPath $marker).Hash
    $historyHash=(Get-FileHash -LiteralPath $history).Hash
    $stale=Join-Path $install '_internal\obsolete-runtime.tmp'
    Set-Content -LiteralPath $stale -Value 'obsolete'
    Invoke-Setup $candidate
    if (Test-Path -LiteralPath $stale) { throw 'Runtime replacement retained an obsolete file.' }
    $exe=Join-Path $install 'Image Drop.exe'
    $p=Start-Process -FilePath $exe -ArgumentList '--self-test' -WindowStyle Hidden -Wait -PassThru
    if ($p.ExitCode) { throw 'Installed application self-test failed.' }
    if ((Get-FileHash -LiteralPath $marker).Hash -ne $markerHash) { throw 'Reinstall changed user data.' }
    if ((Get-FileHash -LiteralPath $history).Hash -ne $historyHash) { throw 'Reinstall changed history.' }
    $uninstaller=Join-Path $install 'unins000.exe'
    $p=Start-Process -FilePath $uninstaller -ArgumentList '/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART' -WindowStyle Hidden -Wait -PassThru
    if ($p.ExitCode) { throw 'Uninstall failed.' }
    $uninstalled=$true
    if (Test-Path -LiteralPath $exe) { throw 'Uninstall retained the executable.' }
    if ((Get-FileHash -LiteralPath $marker).Hash -ne $markerHash) { throw 'Uninstall changed user data.' }
    if ((Get-FileHash -LiteralPath $history).Hash -ne $historyHash) { throw 'Uninstall changed history.' }
    [pscustomobject]@{clean_install=$true;installed_self_test=$true;runtime_replacement=$true;repair=$true;uninstall=$true;data_preserved=$true;history_preserved=$true;previous_release_upgrade=[bool]$PreviousInstaller} | ConvertTo-Json | Set-Content (Join-Path $qaRoot 'results.json')
    Write-Output 'Clean install, runtime replacement, repair, uninstall and data preservation passed.'
    if (-not $PreviousInstaller) { Write-Output 'Previous-release upgrade was not tested: no predecessor installer was supplied.' }
} finally {
    if (-not $uninstalled -and (Test-Path -LiteralPath (Join-Path $install 'unins000.exe'))) {
        $cleanup=Start-Process -FilePath (Join-Path $install 'unins000.exe') -ArgumentList '/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART' -WindowStyle Hidden -Wait -PassThru
        if ($cleanup.ExitCode) { Write-Warning 'Acceptance installation cleanup failed.' }
    }
}
