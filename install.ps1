<#
.SYNOPSIS
Installs opencode-agent-memory into ~/.opencode-extensions/opencode-agent-memory.
#>
$ErrorActionPreference = "Stop"
$src = Split-Path -Parent $MyInvocation.MyCommand.Path
$dest = Join-Path $env:USERPROFILE ".opencode-extensions\opencode-agent-memory"

New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item (Join-Path $src "scripts") $dest -Recurse -Force

Write-Host "opencode-agent-memory installed to $dest (zero extra dependencies)."
Write-Host "Default log path: $env:USERPROFILE\.opencode-agent-memory\learning_log.jsonl (override via MEMORY_BANK_DIR)."
