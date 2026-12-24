# Copy the channel's own skills from this repo to the user's skills folder, so every session on this machine has them.
# Every folder in .claude\skills is copied except the remotion-* ones (those come from the Remotion plugin).
# Existing copies are overwritten. Nothing else in the user's folder is touched.
#
#   powershell -ExecutionPolicy Bypass -File scripts\install_skills.ps1
$ErrorActionPreference = "Stop"
$src = Join-Path (Split-Path $PSScriptRoot -Parent) ".claude\skills"
$dst = Join-Path $env:USERPROFILE ".claude\skills"
if (-not (Test-Path $src)) { throw "No skills folder at $src" }
New-Item -ItemType Directory -Force $dst | Out-Null

$copied = @()
foreach ($d in Get-ChildItem $src -Directory | Where-Object { $_.Name -notlike "remotion-*" } | Sort-Object Name) {
    if (-not (Test-Path (Join-Path $d.FullName "SKILL.md"))) { "skipped $($d.Name): no SKILL.md"; continue }
    $to = Join-Path $dst $d.Name
    if (Test-Path $to) { Remove-Item $to -Recurse -Force -Confirm:$false }
    Copy-Item $d.FullName $to -Recurse -Force
    $n = (Get-ChildItem $to -Recurse -File | Measure-Object).Count
    "copied  $($d.Name)  ($n file$(if ($n -ne 1) { 's' })) -> $to"
    $copied += $d.Name
}
"$($copied.Count) skills installed in $dst"
