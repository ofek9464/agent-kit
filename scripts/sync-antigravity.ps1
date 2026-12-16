#requires -Version 7.0
[CmdletBinding()]
param(
    [string]$ProfileRoot = $env:USERPROFILE,
    [switch]$Preview,
    [switch]$Adopt,
    [string]$Restore
)
$ErrorActionPreference='Stop'
$arguments=@('-B', (Join-Path $PSScriptRoot 'gemini_sync.py'), '--profile', $ProfileRoot)
if ($Preview) { $arguments+='--preview' }
if ($Adopt) { $arguments+='--adopt' }
if ($Restore) { $arguments+=@('--restore',$Restore) }
& python @arguments
$code=$LASTEXITCODE
if ($code -eq 2) { throw 'Sync incomplete. Check reported conflicts or arguments. Local edits were preserved.' }
if ($code -ne 0) { throw "Gemini synchronization failed ($code)" }
