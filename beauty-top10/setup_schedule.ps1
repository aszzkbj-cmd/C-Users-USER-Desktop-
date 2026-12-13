# 정준님이 한 번만 실행: 윈도우 작업 스케줄러에 '뷰티TOP10' 등록
# 평일 17:00, 일요일 15:00. 그 시간에 꺼져 있었으면 켜진 뒤 바로 실행.
$ps1 = Join-Path (Split-Path -Parent $MyInvocation.MyCommand.Path) "run_nightly.ps1"
$a = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$ps1`""
$t1 = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At 17:00
$t2 = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At 15:00
$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 2) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
Register-ScheduledTask -TaskName "BeautyTOP10" -Action $a -Trigger $t1,$t2 -Settings $s -Description "매일 뷰티 TOP10 PDF (Claude)" -Force | Out-Null
"등록 완료. 다음 실행: " + (Get-ScheduledTaskInfo -TaskName "BeautyTOP10").NextRunTime
