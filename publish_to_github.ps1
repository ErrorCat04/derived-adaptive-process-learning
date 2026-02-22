param(
  [string]$Owner = "ErrorCat04",
  [ValidateSet("public", "private")][string]$Visibility = "public",
  [switch]$Push
)
$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$tool = Join-Path $scriptRoot "..\tools\publish_repo.ps1"
& $tool -ProjectPath $scriptRoot -RepoName "derived-adaptive-process-learning" -Owner $Owner -Visibility $Visibility -Push:$Push
