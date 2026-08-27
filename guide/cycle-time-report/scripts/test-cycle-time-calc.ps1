# Unit test thuan cho lib/cycle-time-calc.ps1 — KHONG goi Redmine/MCP, chi dung fixture tinh san.
# Chay: powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\test-cycle-time-calc.ps1

. "$PSScriptRoot\lib\cycle-time-calc.ps1"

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

# --- Test 1: Get-BusinessDaysBetween bo qua cuoi tuan --------------------------------------
# Thu 6 09:00 -> Thu 2 09:00 tuan sau = 3 ngay lam viec tron (T6,T7,CN bi loai T7+CN)
# Thuc te: T6 09:00->T7 00:00 (15h) + T2 00:00->09:00 (9h) = 24h = 1.0 ngay lam viec
$fri = [datetime]'2026-08-14 09:00:00'   # thu 6
$mon = [datetime]'2026-08-17 09:00:00'   # thu 2 tuan sau
$bd = Get-BusinessDaysBetween -Start $fri -End $mon
Assert-Equal -Actual $bd -Expected 1 -Name 'Get-BusinessDaysBetween bo qua T7+CN'

# --- Test 2: Get-CalendarDaysBetween khong bo qua cuoi tuan ------------------------------
$cd = Get-CalendarDaysBetween -Start $fri -End $mon
Assert-Equal -Actual $cd -Expected 3 -Name 'Get-CalendarDaysBetween tinh du 3 ngay'

# --- Test 3: Get-TicketCycleTime — ticket binh thuong co start + end ---------------------
$ticket1 = [pscustomobject]@{
    id = 1001; sprint = '260814'; assigned_to = 'Chi Tester'; tracker = 'Bug'
    status_history = @(
        @{ status = 'New'; timestamp = '2026-08-10T09:00:00' }
        @{ status = 'In Progress'; timestamp = '2026-08-11T09:00:00' }
        @{ status = 'Resolved'; timestamp = '2026-08-12T09:00:00' }
        @{ status = 'Closed'; timestamp = '2026-08-13T09:00:00' }
    )
}
$r1 = Get-TicketCycleTime -Ticket $ticket1 -Unit CalendarDays
Assert-Equal -Actual $r1.cycle_time -Expected 1 -Name 'Ticket 1001: cycle time = lan dau In Progress -> lan dau status hoan thanh (Resolved), khong doi den Closed'
Assert-Equal -Actual $r1.skip_reason -Expected '' -Name 'Ticket 1001: khong bi skip'

# --- Test 4: Ticket chua co start status ------------------------------------------------
$ticket2 = [pscustomobject]@{
    id = 1002; sprint = '260814'; assigned_to = 'Dao BE'; tracker = 'Task'
    status_history = @(@{ status = 'New'; timestamp = '2026-08-10T09:00:00' })
}
$r2 = Get-TicketCycleTime -Ticket $ticket2
Assert-Equal -Actual $r2.skip_reason -Expected 'no_start_status' -Name 'Ticket 1002: skip vi chua tung In Progress'
Assert-Equal -Actual $r2.cycle_time -Expected '' -Name 'Ticket 1002: cycle_time null'

# --- Test 5: Ticket dang lam do, chua xong ----------------------------------------------
$ticket3 = [pscustomobject]@{
    id = 1003; sprint = '260814'; assigned_to = 'Dao BE'; tracker = 'Task'
    status_history = @(
        @{ status = 'New'; timestamp = '2026-08-10T09:00:00' }
        @{ status = 'In Progress'; timestamp = '2026-08-11T09:00:00' }
    )
}
$r3 = Get-TicketCycleTime -Ticket $ticket3
Assert-Equal -Actual $r3.skip_reason -Expected 'not_done_yet' -Name 'Ticket 1003: skip vi chua vao status hoan thanh'

# --- Test 6: Ticket bi reopen — phai tinh tu lan DAU TIEN start den lan DAU TIEN done ----
$ticket4 = [pscustomobject]@{
    id = 1004; sprint = '260814'; assigned_to = 'Chi Tester'; tracker = 'Bug'
    status_history = @(
        @{ status = 'In Progress'; timestamp = '2026-08-10T09:00:00' }
        @{ status = 'Resolved'; timestamp = '2026-08-11T09:00:00' }   # lan hoan thanh dau tien
        @{ status = 'Reopened'; timestamp = '2026-08-12T09:00:00' }
        @{ status = 'In Progress'; timestamp = '2026-08-12T10:00:00' }
        @{ status = 'Closed'; timestamp = '2026-08-20T09:00:00' }     # lan hoan thanh thu 2 -- KHONG duoc tinh
    )
}
$r4 = Get-TicketCycleTime -Ticket $ticket4 -Unit CalendarDays
Assert-Equal -Actual $r4.cycle_time -Expected 1 -Name 'Ticket 1004: reopen khong lam phinh cycle time (lay lan Resolved dau tien, khong lay Closed sau reopen)'

# --- Test 7: Get-Median (le va chan) -----------------------------------------------------
Assert-Equal -Actual (Get-Median -Values @(1,3,2)) -Expected 2 -Name 'Get-Median so le phan tu'
Assert-Equal -Actual (Get-Median -Values @(1,2,3,4)) -Expected 2.5 -Name 'Get-Median so chan phan tu'

# --- Test 8: Get-Percentile p85 nearest-rank --------------------------------------------
# 10 phan tu 1..10 -> rank = ceil(0.85*10) = 9 -> gia tri thu 9 = 9
$p85 = Get-Percentile -Values @(1..10) -Percentile 85
Assert-Equal -Actual $p85 -Expected 9 -Name 'Get-Percentile p85 tren day 1..10 (nearest-rank) = 9'

# --- Test 9: Get-CycleTimeStats tong hop ------------------------------------------------
$stats = Get-CycleTimeStats -Values @(1,2,3,4,5)
Assert-Equal -Actual $stats.count -Expected 5 -Name 'Get-CycleTimeStats count'
Assert-Equal -Actual $stats.mean -Expected 3 -Name 'Get-CycleTimeStats mean'
Assert-Equal -Actual $stats.median -Expected 3 -Name 'Get-CycleTimeStats median'
Assert-Equal -Actual $stats.min -Expected 1 -Name 'Get-CycleTimeStats min'
Assert-Equal -Actual $stats.max -Expected 5 -Name 'Get-CycleTimeStats max'

# --- Test 10: Get-CycleTimeStats voi mang rong ------------------------------------------
$emptyStats = Get-CycleTimeStats -Values @()
Assert-Equal -Actual $emptyStats.count -Expected 0 -Name 'Get-CycleTimeStats mang rong -> count 0'
Assert-Equal -Actual $emptyStats.mean -Expected '' -Name 'Get-CycleTimeStats mang rong -> mean null'

# --- Test 11: Get-CycleTimeHistogram -----------------------------------------------------
$hist = Get-CycleTimeHistogram -Values @(0.5, 1.5, 2.5, 4, 6, 20) -BinEdges @(1,2,3,5,8,13)
$histMap = @{}
foreach ($b in $hist) { $histMap[$b.bucket] = $b.count }
Assert-Equal -Actual $histMap['<1'] -Expected 1 -Name 'Histogram bucket <1'
Assert-Equal -Actual $histMap['1-2'] -Expected 1 -Name 'Histogram bucket 1-2'
Assert-Equal -Actual $histMap['2-3'] -Expected 1 -Name 'Histogram bucket 2-3'
Assert-Equal -Actual $histMap['3-5'] -Expected 1 -Name 'Histogram bucket 3-5'
Assert-Equal -Actual $histMap['5-8'] -Expected 1 -Name 'Histogram bucket 5-8'
Assert-Equal -Actual $histMap['13+'] -Expected 1 -Name 'Histogram bucket 13+'

# --- Test 12: Group-CycleTimeBy + Compare-CycleTimeSprints ------------------------------
$tickets = @(
    [pscustomobject]@{ id=1; sprint='S1'; assigned_to='A'; tracker='Bug'; status_history=@(
        @{status='In Progress';timestamp='2026-08-01T09:00:00'}, @{status='Closed';timestamp='2026-08-03T09:00:00'}) }
    [pscustomobject]@{ id=2; sprint='S1'; assigned_to='B'; tracker='Task'; status_history=@(
        @{status='In Progress';timestamp='2026-08-01T09:00:00'}, @{status='Closed';timestamp='2026-08-05T09:00:00'}) }
    [pscustomobject]@{ id=3; sprint='S2'; assigned_to='A'; tracker='Bug'; status_history=@(
        @{status='In Progress';timestamp='2026-08-10T09:00:00'}, @{status='Closed';timestamp='2026-08-11T09:00:00'}) }
)
$analysis = Invoke-CycleTimeAnalysis -Tickets $tickets -Unit CalendarDays -SprintOrder @('S1','S2')
Assert-Equal -Actual $analysis.by_sprint['S1'].count -Expected 2 -Name 'Invoke-CycleTimeAnalysis by_sprint S1 count'
Assert-Equal -Actual $analysis.by_sprint['S2'].count -Expected 1 -Name 'Invoke-CycleTimeAnalysis by_sprint S2 count'
$s2Row = $analysis.sprint_comparison | Where-Object { $_.sprint -eq 'S2' }
Assert-Equal -Actual $s2Row.delta_median -Expected -2 -Name 'Invoke-CycleTimeAnalysis sprint_comparison delta_median S2 vs S1 (median 1 - median 3)'
Assert-Equal -Actual $analysis.by_member['A'].count -Expected 2 -Name 'Invoke-CycleTimeAnalysis by_member A count'
Assert-Equal -Actual $analysis.by_tracker['Bug'].count -Expected 2 -Name 'Invoke-CycleTimeAnalysis by_tracker Bug count'

# --- Ket qua tong hop --------------------------------------------------------------------
Write-Host ""
Write-Host "Tong: $script:passCount PASS, $script:failCount FAIL"
if ($script:failCount -gt 0) { exit 1 } else { exit 0 }
