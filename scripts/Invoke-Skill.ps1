<#
.SYNOPSIS
PowerShell runner for standalone skill repository dat-chart-selection-truthful-viz.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dat-chart-selection-truthful-viz'
)

$ErrorActionPreference = 'Stop'
$SkillId = '218'
$SkillSlug = 'dat-chart-selection-truthful-viz'
$RepoUrl = 'https://github.com/vbc-official/dat-chart-selection-truthful-viz.git'

$RequiredInputs = @(
    @{ Field = 'Data Relationship'; Detail = 'What is being shown (trend over time, category ranking, distribution, part-to-whole, correlation).' },
    @{ Field = 'Series & Cardinality'; Detail = 'Number of categories, series, and data points.' },
    @{ Field = 'Existing Chart (Optional)'; Detail = 'Description or image/spec of an existing chart to audit.' },
    @{ Field = 'Target Medium'; Detail = 'Executive slide, interactive BI dashboard, or written report.' }
)
$Checklist = @(
    'Recommended chart type and layout specification with rationale.',
    'Axis, scale, and Lie-Factor audit results (passing or specific fixes).',
    'Insight-driven title, subtitle, and annotation copy.',
    'Color and accessibility check (legible labels, colorblind-safe palette).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Selecting Honest Chart Types and Avoiding Misleading Axes'
            Category = 'Data Analytics & Spreadsheets'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
