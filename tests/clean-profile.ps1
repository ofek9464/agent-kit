#requires -Version 7.0
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot
$destination=Join-Path ([IO.Path]::GetTempPath()) ('kit-clean-'+[guid]::NewGuid().ToString('N'))
$count=@(Get-ChildItem -LiteralPath "$root/skills/approved" -Directory).Count
& "$root/scripts/install.ps1" -ProfileRoot $destination 6>$null
& "$root/scripts/install.ps1" -ProfileRoot $destination -Target Gemini 6>$null
$status=@(& "$root/scripts/status.ps1" -ProfileRoot $destination)
foreach ($hostName in 'Claude','Codex','Gemini') {
    $matches=@($status | Where-Object { $_.Agent -eq $hostName -and $_.Status -in 'Linked','Matching copy' })
    if ($matches.Count -ne $count) { throw "Unexpected installation for $hostName" }
}
if (@($status | Where-Object Status -eq 'Matching rules').Count -ne 4) { throw 'Rule mismatch' }
"PASS: $count packages per agent and four rule checks"
