# 뷰티 TOP10 — 정준님 컴퓨터에서 매일 실행 (작업 스케줄러가 부름)
# 수동 실행: powershell -ExecutionPolicy Bypass -File run_nightly.ps1 [-Date 2026-12-13]
param([string]$Date = "")
$ErrorActionPreference = "Continue"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$repo = Split-Path -Parent $here
if (-not $Date) { $Date = [DateTime]::UtcNow.AddHours(9).ToString("yyyy-MM-dd") }
$env:BT_DATE = $Date
$env:BT_SHARED = Join-Path $env:USERPROFILE "Documents\claude-work\beauty-top10-data"
$env:PYTHONUTF8 = "1"
if (-not $env:YOUTUBE_API_KEY) { $env:YOUTUBE_API_KEY = [Environment]::GetEnvironmentVariable("YOUTUBE_API_KEY", "User") }
$desk = Join-Path ([Environment]::GetFolderPath("Desktop")) "뷰티TOP10"
New-Item -ItemType Directory -Force $env:BT_SHARED, $desk, (Join-Path $here "logs") | Out-Null
$log = Join-Path $here "logs\$Date.log"
function L($m) { $s = "$(Get-Date -Format 'HH:mm:ss') $m"; Add-Content -Path $log -Value $s -Encoding utf8; Write-Output $s }

L "start $Date"
if (-not $env:YOUTUBE_API_KEY) { L "YOUTUBE_API_KEY 없음 - 중단"; exit 1 }
Set-Location $repo
git pull --ff-only 2>&1 | ForEach-Object { L "git: $_" }

$pdf = Join-Path $here "out\$Date.pdf"
if (Test-Path $pdf) { L "오늘 PDF 이미 있음 - 건너뜀"; exit 0 }

Set-Location $here
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding $false
$OutputEncoding = [Console]::OutputEncoding
# 한글을 파이프로 넘기면 PowerShell 5.1에서 깨지므로 영어 한 줄로 지시문 파일을 읽게 한다
$prompt = "Read nightly_prompt.md in the current folder (UTF-8, Korean) and follow it exactly from start to finish. Today is $Date."
$tools = "Bash,PowerShell,Read,Write,Edit,Glob,Grep,WebFetch,WebSearch,Skill,mcp__claude-in-chrome__*"
& claude -p $prompt --allowedTools $tools 2>&1 | ForEach-Object { L "claude: $_" }

if (-not (Test-Path $pdf)) { L "PDF 못 만듦"; exit 2 }
Copy-Item $pdf (Join-Path $desk "${Date}_뷰티TOP10.pdf") -Force
Set-Location $repo
git add beauty-top10/out/$Date* 2>&1 | Out-Null
git commit -m "뷰티 TOP10 $Date (정준님 컴퓨터)" 2>&1 | ForEach-Object { L "git: $_" }
for ($i = 1; $i -le 4; $i++) { git push origin HEAD 2>&1 | ForEach-Object { L "git: $_" }; if ($LASTEXITCODE -eq 0) { break }; Start-Sleep -Seconds (5 * $i) }
L "done $pdf"
