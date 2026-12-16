#requires -Version 7.0
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot
$profilePath=Join-Path ([IO.Path]::GetTempPath()) ('kit-gemini-'+[guid]::NewGuid().ToString('N'))
$skills=Join-Path $profilePath '.gemini/config/skills'
$t3=Join-Path $profilePath '.t3/userdata/providers/antigravity/sample'
New-Item -ItemType Directory -Force -Path "$skills/unmanaged",$t3 | Out-Null
Set-Content "$skills/unmanaged/SKILL.md" 'User skill'
Set-Content "$t3/GEMINI.md" 'Local profile preferences'
function Test-GeminiStatus {
    @(& "$root/scripts/status.ps1" -Target Gemini -ProfileRoot $profilePath)
}
function Invoke-GeminiInstall {
    & "$root/scripts/install.ps1" -Target Gemini -ProfileRoot $profilePath
}
Invoke-GeminiInstall
$count = @(Get-ChildItem "$root/skills/approved" -Directory).Count
$initial=Test-GeminiStatus
if (@($initial | Where-Object Status -eq 'Matching copy').Count -ne $count -or
    @($initial | Where-Object Status -eq 'Matching rules').Count -ne 2) { throw "Incomplete sync: $($initial.Status)" }
Set-Content "$skills/retro/LICENSE" 'Simulated drift'
Set-Content "$skills/personal-rules/SKILL.md" 'Simulated drift'
if (@(Test-GeminiStatus | Where-Object Status -like 'Different*').Count -ne 2) { throw 'Drift not detected' }
$blocked = $false
try { Invoke-GeminiInstall } catch {
    if ($_.Exception.Message -notlike 'Sync incomplete*') { throw }
    $blocked = $true
}
if (!$blocked -or (Get-Content "$skills/retro/LICENSE") -ne 'Simulated drift' -or
    (Get-Content "$skills/personal-rules/SKILL.md") -ne 'Simulated drift') { throw 'Local changes overwritten' }
# After a handled conflict, keep the test process exit status independent of the child.
$global:LASTEXITCODE=0
if ((Get-Content "$skills/unmanaged/SKILL.md") -ne 'User skill') {throw 'User skill changed'}
if (!(Select-String -Quiet -Path "$t3/config/skills/personal-rules/SKILL.md" -Pattern 'Local profile preferences')) {throw 'Profile preferences lost'}
"PASS: Gemini and T3 sync, preservation, and drift checks ($count skills)"
