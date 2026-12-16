#requires -Version 7.0
[CmdletBinding()]
param(
    [string]$ProfileRoot = $env:USERPROFILE
)

$ErrorActionPreference = 'Stop'
$kitRoot = Split-Path -Parent $PSScriptRoot
$approvedSource = Join-Path $kitRoot 'skills\approved'
$geminiRuleSource = Join-Path $kitRoot 'rules\gemini\GEMINI.md'

if (-not (Test-Path -LiteralPath $approvedSource -PathType Container)) {
    throw "Could not find skills at $approvedSource"
}

function Install-RuleBlock {
    param(
        [string]$RuleSource,
        [string]$RuleTarget
    )

    $begin = '<!-- BEGIN AGENT-KIT -->'
    $end = '<!-- END AGENT-KIT -->'
    $ruleBody = (Get-Content -Raw -LiteralPath $RuleSource).Trim()
    $block = "$begin`r`n$ruleBody`r`n$end"

    $parent = Split-Path -Parent $RuleTarget
    New-Item -ItemType Directory -Force -Path $parent | Out-Null

    if (Test-Path -LiteralPath $RuleTarget) {
        $existing = Get-Content -Raw -LiteralPath $RuleTarget
        $pattern = [regex]::Escape($begin) + '[\s\S]*?' + [regex]::Escape($end)
        if ($existing -match $pattern) {
            $updated = [regex]::Replace($existing, $pattern, [System.Text.RegularExpressions.MatchEvaluator]{ param($match) $block })
        } else {
            $updated = $existing.TrimEnd() + "`r`n`r`n" + $block + "`r`n"
        }
    } else {
        $updated = $block + "`r`n"
    }

    Set-Content -LiteralPath $RuleTarget -Value $updated -Encoding utf8NoBOM -NoNewline
}

function Sync-DirectoryCopy {
    param([string]$Source, [string]$Destination)
    $current = Get-Item -LiteralPath $Destination -Force -ErrorAction SilentlyContinue
    if ($current.LinkType) {
        if ($current.ResolveLinkTarget($true).FullName -eq $Source) { return }
        throw "Unexpected link at $Destination. No files copied there."
    }
    New-Item -ItemType Directory -Force -Path $Destination | Out-Null
    foreach ($item in Get-ChildItem -LiteralPath $Source -Force) {
        if ($item.LinkType) { throw "Unexpected source link: $($item.FullName)" }
        $target = Join-Path $Destination $item.Name
        if ($item.PSIsContainer) {
            Sync-DirectoryCopy $item.FullName $target
        } else {
            $old = Get-Item -LiteralPath $target -Force -ErrorAction SilentlyContinue
            if ($old.LinkType -or $old.PSIsContainer) { throw "Unexpected destination: $target" }
            if (!$old -or (Get-FileHash -LiteralPath $target).Hash -ne (Get-FileHash -LiteralPath $item.FullName).Hash) {
                Copy-Item -LiteralPath $item.FullName -Destination $target -Force
            }
        }
    }
}

# 1. Install/update ~/.gemini/GEMINI.md
$userGeminiMd = Join-Path $ProfileRoot '.gemini\GEMINI.md'
Install-RuleBlock -RuleSource $geminiRuleSource -RuleTarget $userGeminiMd
Write-Host "Updated $userGeminiMd"

# 2. Collect skill sources (real directories only; never junctions in Antigravity/T3 Code)
$skillSources = [ordered]@{}
foreach ($dir in (Get-ChildItem -LiteralPath $approvedSource -Directory)) {
    if (Test-Path -LiteralPath (Join-Path $dir.FullName 'SKILL.md') -PathType Leaf) {
        $skillSources[$dir.Name] = $dir.FullName
    }
}

$extraCandidates = @(
    @{ Name = 'create-3d-model'; Path = (Join-Path $ProfileRoot '.codex\skills\create-3d-model') },
    @{ Name = 'reverse-engineer-anything'; Path = (Join-Path $ProfileRoot '.agents\skills\reverse-engineer-anything') },
    @{ Name = 'codebase-memory'; Path = (Join-Path $ProfileRoot '.claude\skills\codebase-memory') }
)
foreach ($extra in $extraCandidates) {
    if (-not $skillSources.Contains($extra.Name) -and (Test-Path -LiteralPath (Join-Path $extra.Path 'SKILL.md') -PathType Leaf)) {
        $resolved = (Get-Item -LiteralPath $extra.Path -Force).ResolveLinkTarget($true)
        $skillSources[$extra.Name] = if ($resolved) { $resolved.FullName } else { $extra.Path }
    }
}

# Build personal-rules skill content (so Antigravity ACP agents receive rules via <skills>)
$personalRulesSkill = @"
---
name: personal-rules
description: Always-on personal rules, prose standards (unslop), workflow routing (choose-workflow), natural-language presentations, ask_question popups, learn-project, handoff checkpoints, verification, codebase-memory-mcp preference, and GitHub README patch notes. Read SKILL.md at the start of substantive tasks.
---


"@

# 3. Determine all target Antigravity skill roots
$skillDestinations = @(Join-Path $ProfileRoot '.gemini\config\skills')
$t3AntigravityRoot = Join-Path $ProfileRoot '.t3\userdata\providers\antigravity'
if (Test-Path -LiteralPath $t3AntigravityRoot -PathType Container) {
    foreach ($profileDir in (Get-ChildItem -LiteralPath $t3AntigravityRoot -Directory)) {
        $skillDestinations += Join-Path $profileDir.FullName 'config\skills'
        Install-RuleBlock -RuleSource $geminiRuleSource -RuleTarget (Join-Path $profileDir.FullName 'GEMINI.md')
    }
}

foreach ($destRoot in $skillDestinations) {
    $existing = Get-Item -LiteralPath $destRoot -Force -ErrorAction SilentlyContinue
    if ($existing.LinkType) { throw "Unexpected linked skill root: $destRoot" }
    New-Item -ItemType Directory -Force -Path $destRoot | Out-Null

    foreach ($name in $skillSources.Keys) {
        Sync-DirectoryCopy -Source $skillSources[$name] -Destination (Join-Path $destRoot $name)
    }

    $rulesSkillDir = Join-Path $destRoot 'personal-rules'
    $target = Join-Path $rulesSkillDir 'SKILL.md'
    foreach ($item in @($rulesSkillDir, $target)) {
        if ((Get-Item -LiteralPath $item -Force -ErrorAction SilentlyContinue).LinkType) {
            throw "Unexpected linked rule path: $item"
        }
    }
    New-Item -ItemType Directory -Force -Path $rulesSkillDir | Out-Null
    $profileRules = Join-Path (Split-Path (Split-Path $destRoot)) 'GEMINI.md'
    $profileText = (Get-Content -Raw -LiteralPath $profileRules).Trim()
    Set-Content -LiteralPath $target -Value ($personalRulesSkill + $profileText) -Encoding utf8NoBOM -NoNewline
    Write-Host "Synced $($skillSources.Count + 1) skills to $destRoot"
}
