<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-search-filter-faceted-ux.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-search-filter-faceted-ux'
)

$ErrorActionPreference = 'Stop'
$SkillId = '291'
$SkillSlug = 'uxd-search-filter-faceted-ux'
$RepoUrl = 'https://github.com/vbc-official/uxd-search-filter-faceted-ux.git'

$RequiredInputs = @(
    @{ Field = 'Dataset & Facet Schema'; Detail = 'Searchable fields, filter types (multi-select, range, date, boolean), and typical result volume.' },
    @{ Field = 'Sort & Ranking Options'; Detail = 'Default sort (Relevance, Newest, Price) and user-selectable sort modes.' },
    @{ Field = 'Latency Profile'; Detail = 'Whether filtering is instant client-side or async server-side requiring debounce/apply.' },
    @{ Field = 'Responsive Targets'; Detail = 'Desktop sidebar/top-bar layout and mobile filter sheet behavior.' }
)
$Checklist = @(
    'Search & faceted filter layout spec for desktop and mobile drawer.',
    'Applied filter chip bar, result counter, and sort control specification.',
    'Zero-result recovery state with one-click filter relaxation and typo fallback.',
    'URL state synchronization and keyboard accessibility checklist.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Fast Faceted Search, Applied Filter Chips, and Zero-Result Recovery'
            Category = 'UI/UX & Design Systems'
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
