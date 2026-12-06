# Read-only PATH check; installed applications may not be on PATH.
$toolsToCheck = @('git', 'python', 'py', 'blender', 'scs_extractor', 'scs_packer')
Write-Host 'Tool availability on PATH (not a complete installation check):'
foreach ($toolName in $toolsToCheck) {
    $foundTool = Get-Command $toolName -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($foundTool) {
        Write-Host ("  {0}: {1}" -f $toolName, $foundTool.Source)
    } else {
        Write-Host ("  {0}: not found on PATH" -f $toolName)
    }
}
Write-Host 'Check the game, DLC, SCS tools, and their versions manually.'
