# Unit test cho lib/cycle-time-groups.ps1 (logic ticket goc bi tach thanh nhieu ticket con).
# Chay: & .\scripts\test-cycle-time-groups.ps1   (khong bung nested "powershell -File")

. "$PSScriptRoot\lib\cycle-time-calc.ps1"
. "$PSScriptRoot\lib\cycle-time-groups.ps1"

$script:failCount = 0
$script:passCount = 0

function Assert-Equal {
    param($Actual, $Expected, [string]$Name)
    if ("$Actual" -eq "$Expected") {
        Write-Host "PASS  $Name" -ForegroundColor Green
        $script:passCount++
    } else {
        Write-Host "FAIL  $Name -- expected [$Expected] but got [$Actual]" -ForegroundColor Red
        $script:failCount++
    }
}

# --- Test 1: Test-PartialReleaseTitle nhan dien ca 2 tag that (Nhat) + trich thang -------
# Tag that quan sat duoc tren du lieu Redmine Dr.JOY (xac nhan voi user 2026-08-27):
# ticket goc dung "N月一部実装", ticket con dung "N月事前開発"
$m1 = Test-PartialReleaseTitle -Subject 'JP_AT0029 - ABC 【7月一部実装】'
Assert-Equal -Actual $m1.is_match -Expected $true -Name 'Test-PartialReleaseTitle: khop tag goc "7月一部実装"'
Assert-Equal -Actual $m1.month -Expected 7 -Name 'Test-PartialReleaseTitle: trich dung thang 7'

$m2 = Test-PartialReleaseTitle -Subject 'JP_AT0029 - ABC sub 【6月事前開発】'
Assert-Equal -Actual $m2.is_match -Expected $true -Name 'Test-PartialReleaseTitle: khop tag con "6月事前開発"'
Assert-Equal -Actual $m2.month -Expected 6 -Name 'Test-PartialReleaseTitle: trich dung thang 6'

$m3 = Test-PartialReleaseTitle -Subject 'JP_AT0030 - Sua loi hien thi ngay cong'
Assert-Equal -Actual $m3.is_match -Expected $false -Name 'Test-PartialReleaseTitle: tieu de binh thuong khong khop'

# --- Test 2: Resolve-CycleTimeContentGroup — ticket goc bi tach + co ticket con lien quan ----
$subA = [pscustomobject]@{
    id = 2001; subject = 'JP_AT0029 - sub phan API 【6月事前開発】'
    sprint = '260714'; assigned_to = 'Dao BE'; tracker = 'Task'
    status_history = @(
        @{ status = 'In Progress'; timestamp = '2026-06-10T09:00:00' }
        @{ status = 'Closed'; timestamp = '2026-06-15T09:00:00' }
    )
}
$subB_wrongTitle = [pscustomobject]@{
    id = 2002; subject = 'JP_AT0029 - Task khong lien quan pattern'
    sprint = '260714'; assigned_to = 'Chi Tester'; tracker = 'Task'
    status_history = @(@{ status = 'In Progress'; timestamp = '2026-06-01T09:00:00' })
}
$root = [pscustomobject]@{
    id = 2000; subject = 'JP_AT0029 - goc 【7月一部実装】'
    sprint = '260728'; assigned_to = 'Dao BE'; tracker = 'Feature'
    status_history = @(
        @{ status = 'In Progress'; timestamp = '2026-07-01T09:00:00' }
        @{ status = 'Closed'; timestamp = '2026-07-20T09:00:00' }
    )
    related = @($subA, $subB_wrongTitle)
}
$group = Resolve-CycleTimeContentGroup -RootTicket $root
Assert-Equal -Actual $group.is_split -Expected $true -Name 'Resolve-CycleTimeContentGroup: root khop pattern -> is_split true'
Assert-Equal -Actual $group.sub_tickets.Count -Expected 1 -Name 'Resolve-CycleTimeContentGroup: chi lay related co tieu de khop pattern (loai subB)'
Assert-Equal -Actual $group.sub_tickets[0].id -Expected 2001 -Name 'Resolve-CycleTimeContentGroup: dung sub ticket duoc lay la 2001'

# --- Test 3: Get-GroupCycleTime — start = som nhat trong group (tu sub, thang 6), end = root dong (thang 7) --
$gct = Get-GroupCycleTime -Group $group -Unit CalendarDays
Assert-Equal -Actual $gct.started_at -Expected '06/10/2026 09:00:00' -Name 'Get-GroupCycleTime: started_at lay tu sub ticket (2026-06-10), khong phai tu root (2026-07-01)'
Assert-Equal -Actual $gct.ended_at -Expected '07/20/2026 09:00:00' -Name 'Get-GroupCycleTime: ended_at lay tu root ticket (2026-07-20)'
Assert-Equal -Actual $gct.cycle_time -Expected 40 -Name 'Get-GroupCycleTime: cycle_time = 2026-06-10 -> 2026-07-20 = 40 ngay lich'
Assert-Equal -Actual $gct.sub_ticket_count -Expected 1 -Name 'Get-GroupCycleTime: sub_ticket_count = 1'

# --- Test 4: Root khong bi tach (khong khop pattern) -> group chi co minh no ------------
$rootNoSplit = [pscustomobject]@{
    id = 3000; subject = 'JP_AT0031 - Sua loi tinh cong'
    sprint = '260728'; assigned_to = 'Minh Tester'; tracker = 'Bug'
    status_history = @(
        @{ status = 'In Progress'; timestamp = '2026-07-05T09:00:00' }
        @{ status = 'Closed'; timestamp = '2026-07-06T09:00:00' }
    )
    related = @($subA)
}
$groupNoSplit = Resolve-CycleTimeContentGroup -RootTicket $rootNoSplit
$gctNoSplit = Get-GroupCycleTime -Group $groupNoSplit -Unit CalendarDays
Assert-Equal -Actual $groupNoSplit.is_split -Expected $false -Name 'Resolve-CycleTimeContentGroup: root khong khop pattern -> is_split false'
Assert-Equal -Actual $gctNoSplit.cycle_time -Expected 1 -Name 'Get-GroupCycleTime: khong split thi cycle time = cua rieng root (1 ngay), khong dinh sub'

# --- Test 5: Root chua dong -> skip ro rang, khong tinh nham ----------------------------
$rootNotDone = [pscustomobject]@{
    id = 4000; subject = 'JP_AT0032 - dang lam 【8月一部実装】'
    sprint = '260814'; assigned_to = 'Dao BE'; tracker = 'Feature'
    status_history = @(@{ status = 'In Progress'; timestamp = '2026-08-01T09:00:00' })
    related = @()
}
$groupNotDone = Resolve-CycleTimeContentGroup -RootTicket $rootNotDone
$gctNotDone = Get-GroupCycleTime -Group $groupNotDone -Unit CalendarDays
Assert-Equal -Actual $gctNotDone.skip_reason -Expected 'root_not_done_yet' -Name 'Get-GroupCycleTime: root chua dong -> skip_reason root_not_done_yet'
Assert-Equal -Actual $gctNotDone.cycle_time -Expected '' -Name 'Get-GroupCycleTime: root chua dong -> cycle_time null'

# --- Test 6: Invoke-CycleTimeGroupAnalysis gop nhieu group ------------------------------
$analysis = Invoke-CycleTimeGroupAnalysis -RootTickets @($root, $rootNoSplit) -Unit CalendarDays -SprintOrder @('260728')
Assert-Equal -Actual $analysis.overall.count -Expected 2 -Name 'Invoke-CycleTimeGroupAnalysis: 2 group tinh duoc (khong tinh rootNotDone vi khac sprint filter khong lien quan, chi truyen 2 root)'
Assert-Equal -Actual $analysis.split_group_count -Expected 1 -Name 'Invoke-CycleTimeGroupAnalysis: 1 group la split (root #2000)'

# --- Test 7: Get-LatestLogDate --------------------------------------------------------
$logs = @(
    [pscustomobject]@{ spent_on = '2026-07-01' }
    [pscustomobject]@{ spent_on = '2026-08-15' }
    [pscustomobject]@{ spent_on = '2026-07-20' }
)
Assert-Equal -Actual (Get-LatestLogDate -TimeEntries $logs) -Expected (Get-Date '2026-08-15') -Name 'Get-LatestLogDate: lay ngay muon nhat trong danh sach'
Assert-Equal -Actual (Get-LatestLogDate -TimeEntries @()) -Expected '' -Name 'Get-LatestLogDate: mang rong -> null'
Assert-Equal -Actual (Get-EarliestLogDate -TimeEntries $logs) -Expected (Get-Date '2026-07-01') -Name 'Get-EarliestLogDate: lay ngay som nhat trong danh sach'
Assert-Equal -Actual (Get-EarliestLogDate -TimeEntries @()) -Expected '' -Name 'Get-EarliestLogDate: mang rong -> null'

# --- Test 8: Get-GroupCycleTime -EndMode LastTimeLog ------------------------------------
# Dung lai $group (root #2000 + sub #2001) da resolve o Test 2 -- root vao In Progress 2026-07-01,
# sub vao In Progress 2026-06-10 (som hon) => start van la 2026-06-10 nhu truoc.
# End KHONG con la ngay Closed cua root (2026-07-20) nua, ma la ngay log time (con/chau) MUON NHAT.
$timeEntriesRoot2000 = @(
    [pscustomobject]@{ spent_on = '2026-07-05' }     # log tren chinh ticket goc/con chau no
    [pscustomobject]@{ spent_on = '2026-07-25' }     # log muon nhat -- SAU CA ngay Closed cu (07-20)
    [pscustomobject]@{ spent_on = '2026-06-12' }
)
$gctLog = Get-GroupCycleTime -Group $group -Unit CalendarDays -EndMode LastTimeLog -TimeEntries $timeEntriesRoot2000
Assert-Equal -Actual $gctLog.started_at -Expected '06/10/2026 09:00:00' -Name 'Get-GroupCycleTime LastTimeLog: started_at van tu sub (2026-06-10), khong doi so voi mode Status'
Assert-Equal -Actual $gctLog.ended_at -Expected (Get-Date '2026-07-25') -Name 'Get-GroupCycleTime LastTimeLog: ended_at la ngay log time muon nhat (2026-07-25), KHONG phai ngay Closed cua root (2026-07-20)'
Assert-Equal -Actual $gctLog.skip_reason -Expected '' -Name 'Get-GroupCycleTime LastTimeLog: khong bi skip'

$gctLogEmpty = Get-GroupCycleTime -Group $group -Unit CalendarDays -EndMode LastTimeLog -TimeEntries @()
Assert-Equal -Actual $gctLogEmpty.skip_reason -Expected 'no_time_entries' -Name 'Get-GroupCycleTime LastTimeLog: khong co time entry nao -> skip_reason no_time_entries'
Assert-Equal -Actual $gctLogEmpty.cycle_time -Expected '' -Name 'Get-GroupCycleTime LastTimeLog: khong co time entry -> cycle_time null'

# --- Test 9: Get-GroupCycleTime -StartMode CodingTestLog + -EndMode LastTimeLog (ban FINAL) ---
# Gia lap: nguoi goi da tu loc san StartTimeEntries chi gom log tren nhanh CodingPhase/Test boi
# nguoi Dev/Test (Te/ty/ja) -- o day gia lap 1 log som hon ca ngay In Progress cua sub (2026-06-10),
# de chung minh StartMode=CodingTestLog KHONG con dua vao status In Progress nua.
$startEntries = @(
    [pscustomobject]@{ spent_on = '2026-06-05' }   # som hon In Progress cua sub (06-10)
    [pscustomobject]@{ spent_on = '2026-06-20' }
)
$gctFinal = Get-GroupCycleTime -Group $group -Unit CalendarDays -StartMode CodingTestLog -StartTimeEntries $startEntries -EndMode LastTimeLog -TimeEntries $timeEntriesRoot2000
Assert-Equal -Actual $gctFinal.started_at -Expected (Get-Date '2026-06-05') -Name 'Get-GroupCycleTime CodingTestLog: started_at tu StartTimeEntries (2026-06-05), KHONG phai tu status In Progress (2026-06-10)'
Assert-Equal -Actual $gctFinal.ended_at -Expected (Get-Date '2026-07-25') -Name 'Get-GroupCycleTime CodingTestLog: ended_at van la log time muon nhat (2026-07-25)'
Assert-Equal -Actual $gctFinal.skip_reason -Expected '' -Name 'Get-GroupCycleTime CodingTestLog: khong bi skip'

$gctNoStartEntries = Get-GroupCycleTime -Group $group -Unit CalendarDays -StartMode CodingTestLog -StartTimeEntries @() -EndMode LastTimeLog -TimeEntries $timeEntriesRoot2000
Assert-Equal -Actual $gctNoStartEntries.skip_reason -Expected 'no_start_time_entries' -Name 'Get-GroupCycleTime CodingTestLog: khong co StartTimeEntries -> skip_reason no_start_time_entries'
Assert-Equal -Actual $gctNoStartEntries.cycle_time -Expected '' -Name 'Get-GroupCycleTime CodingTestLog: khong co StartTimeEntries -> cycle_time null'

Write-Host ""
Write-Host "Tong: $script:passCount PASS, $script:failCount FAIL"
if ($script:failCount -gt 0) { exit 1 } else { exit 0 }
