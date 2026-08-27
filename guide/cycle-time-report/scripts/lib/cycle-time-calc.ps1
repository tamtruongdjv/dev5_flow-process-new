# Thu vien logic tinh Cycle Time — thuan tinh toan, KHONG goi Redmine/MCP.
# Input generic: mang ticket co .status_history = @(@{status=...; timestamp=...}, ...)
# Xem references/reference.md de biet schema day du + vi du.

function Get-BusinessHoursBetween {
    <#
        Cong don so gio nam trong ngay lam viec (khong tinh Thu 7/CN va ngay le trong HolidayDates)
        giua Start va End. Khong gia dinh khung gio hanh chinh (9h-18h) vi du lieu status_history
        co the doi status vao bat ky gio nao trong ngay — coi ca ngay lam viec la 24h kha dung.
    #>
    param(
        [Parameter(Mandatory)][datetime]$Start,
        [Parameter(Mandatory)][datetime]$End,
        [string[]]$HolidayDates = @()
    )
    if ($End -le $Start) { return 0.0 }
    $totalHours = 0.0
    $cursor = $Start
    while ($cursor -lt $End) {
        $dayBoundary = [datetime]($cursor.Date.AddDays(1))
        $segmentEnd = if ($dayBoundary -lt $End) { $dayBoundary } else { $End }
        $isWeekend = ($cursor.DayOfWeek -eq [System.DayOfWeek]::Saturday) -or ($cursor.DayOfWeek -eq [System.DayOfWeek]::Sunday)
        $isHoliday = $HolidayDates -contains $cursor.ToString('yyyy-MM-dd')
        if (-not $isWeekend -and -not $isHoliday) {
            $totalHours += ($segmentEnd - $cursor).TotalHours
        }
        $cursor = $segmentEnd
    }
    return $totalHours
}

function Get-BusinessDaysBetween {
    param(
        [Parameter(Mandatory)][datetime]$Start,
        [Parameter(Mandatory)][datetime]$End,
        [string[]]$HolidayDates = @()
    )
    $hours = Get-BusinessHoursBetween -Start $Start -End $End -HolidayDates $HolidayDates
    return [math]::Round($hours / 24, 2)
}

function Get-CalendarDaysBetween {
    param(
        [Parameter(Mandatory)][datetime]$Start,
        [Parameter(Mandatory)][datetime]$End
    )
    if ($End -le $Start) { return 0.0 }
    return [math]::Round(($End - $Start).TotalHours / 24, 2)
}

function Get-TicketCycleTime {
    <#
        Tinh cycle time cho 1 ticket: tu lan DAU TIEN ticket vao 1 trong StartStatuses,
        den lan DAU TIEN (sau moc do) ticket vao 1 trong EndStatuses.

        Ly do lay "lan dau tien" thay vi "lan cuoi": ticket bi reopen/quay lai status truoc do
        (vd Resolved -> Reopened -> In Progress -> Resolved) van tinh tu moc bat dau lam that su
        dau tien toi moc hoan thanh dau tien — phan anh dung "thoi gian tu luc cham vao ticket
        den luc xong lan dau", khong bi keo dai boi vong lap rework sau do. Neu muon do ca rework,
        dung field skip_reason/history rieng de phan tich sau, KHONG sua ham nay.

        Tra ve $null cho cycle_time (kem skip_reason) khi:
          - Khong tim thay status "bat dau" nao trong history -> no_start_status
          - Co bat dau nhung chua tung vao status "hoan thanh" sau moc bat dau -> not_done_yet
    #>
    param(
        [Parameter(Mandatory)]$Ticket,
        [string[]]$StartStatuses = @('In Progress', 'Doing'),
        [string[]]$EndStatuses = @('Closed', 'Resolved', 'Done'),
        [string[]]$HolidayDates = @(),
        [ValidateSet('BusinessDays', 'CalendarDays')][string]$Unit = 'BusinessDays'
    )

    $history = @($Ticket.status_history | Sort-Object { [datetime]$_.timestamp })

    $startEvent = $history | Where-Object { $StartStatuses -contains $_.status } | Select-Object -First 1
    if (-not $startEvent) {
        return [pscustomobject]@{
            id = $Ticket.id; cycle_time = $null; unit = $Unit; skip_reason = 'no_start_status'
            started_at = $null; ended_at = $null
            sprint = $Ticket.sprint; assigned_to = $Ticket.assigned_to; tracker = $Ticket.tracker
        }
    }
    $startTime = [datetime]$startEvent.timestamp

    $endEvent = $history | Where-Object {
        ($EndStatuses -contains $_.status) -and ([datetime]$_.timestamp -ge $startTime)
    } | Select-Object -First 1
    if (-not $endEvent) {
        return [pscustomobject]@{
            id = $Ticket.id; cycle_time = $null; unit = $Unit; skip_reason = 'not_done_yet'
            started_at = $startTime; ended_at = $null
            sprint = $Ticket.sprint; assigned_to = $Ticket.assigned_to; tracker = $Ticket.tracker
        }
    }
    $endTime = [datetime]$endEvent.timestamp

    $value = if ($Unit -eq 'BusinessDays') {
        Get-BusinessDaysBetween -Start $startTime -End $endTime -HolidayDates $HolidayDates
    } else {
        Get-CalendarDaysBetween -Start $startTime -End $endTime
    }

    return [pscustomobject]@{
        id = $Ticket.id; cycle_time = $value; unit = $Unit; skip_reason = $null
        started_at = $startTime; ended_at = $endTime
        sprint = $Ticket.sprint; assigned_to = $Ticket.assigned_to; tracker = $Ticket.tracker
    }
}

function Get-Median {
    param([double[]]$Values)
    if (-not $Values -or $Values.Count -eq 0) { return $null }
    $sorted = @($Values | Sort-Object)
    $n = $sorted.Count
    if ($n % 2 -eq 1) { return $sorted[[int](($n - 1) / 2)] }
    return ($sorted[$n / 2 - 1] + $sorted[$n / 2]) / 2
}

function Get-Percentile {
    <#
        Phuong phap "nearest-rank" (khong noi suy tuyen tinh): rank = ceil(P/100 * N).
        Chon phuong phap nay vi don gian, deterministic, va la cach pho bien nhat dung cho
        bao cao cycle time (Kanban/Jira mac dinh cung dung nearest-rank hoac tuong duong).
    #>
    param([double[]]$Values, [double]$Percentile)
    if (-not $Values -or $Values.Count -eq 0) { return $null }
    $sorted = @($Values | Sort-Object)
    $rank = [math]::Ceiling(($Percentile / 100) * $sorted.Count)
    if ($rank -lt 1) { $rank = 1 }
    if ($rank -gt $sorted.Count) { $rank = $sorted.Count }
    return $sorted[$rank - 1]
}

function Get-CycleTimeStats {
    param([double[]]$Values)
    if (-not $Values -or $Values.Count -eq 0) {
        return [pscustomobject]@{ count = 0; mean = $null; median = $null; p85 = $null; min = $null; max = $null }
    }
    $mean = ($Values | Measure-Object -Average).Average
    return [pscustomobject]@{
        count  = $Values.Count
        mean   = [math]::Round($mean, 2)
        median = [math]::Round((Get-Median -Values $Values), 2)
        p85    = [math]::Round((Get-Percentile -Values $Values -Percentile 85), 2)
        min    = [math]::Round(($Values | Measure-Object -Minimum).Minimum, 2)
        max    = [math]::Round(($Values | Measure-Object -Maximum).Maximum, 2)
    }
}

function Group-CycleTimeBy {
    <# Nhom cac ket qua Get-TicketCycleTime (chi lay ticket da co cycle_time) theo 1 field. #>
    param(
        [Parameter(Mandatory)][object[]]$Results,
        [Parameter(Mandatory)][string]$GroupField
    )
    $done = @($Results | Where-Object { $null -ne $_.cycle_time })
    $out = [ordered]@{}
    foreach ($g in ($done | Group-Object -Property $GroupField)) {
        $out[[string]$g.Name] = Get-CycleTimeStats -Values ($g.Group | ForEach-Object { [double]$_.cycle_time })
    }
    return $out
}

function Get-CycleTimeHistogram {
    <#
        Phan bo cycle time vao cac khoang theo BinEdges (mac dinh 1/2/3/5/8/13 ngay — Fibonacci-ish,
        pho bien trong Agile). Bucket dau la "<edge0", bucket cuoi la "edgeN+".
    #>
    param(
        [Parameter(Mandatory)][double[]]$Values,
        [double[]]$BinEdges = @(1, 2, 3, 5, 8, 13)
    )
    $labels = @()
    for ($i = 0; $i -lt $BinEdges.Count; $i++) {
        if ($i -eq 0) { $labels += "<$($BinEdges[0])" } else { $labels += "$($BinEdges[$i - 1])-$($BinEdges[$i])" }
    }
    $labels += "$($BinEdges[-1])+"

    $counts = New-Object int[] ($labels.Count)
    foreach ($v in $Values) {
        $idx = $BinEdges.Count
        for ($i = 0; $i -lt $BinEdges.Count; $i++) {
            if ($v -lt $BinEdges[$i]) { $idx = $i; break }
        }
        $counts[$idx]++
    }

    $result = @()
    for ($i = 0; $i -lt $labels.Count; $i++) {
        $result += [pscustomobject]@{ bucket = $labels[$i]; count = $counts[$i] }
    }
    return $result
}

function Compare-CycleTimeSprints {
    <# So sanh cac sprint theo thu tu SprintOrder (cu -> moi), kem delta median so voi sprint truoc. #>
    param(
        [Parameter(Mandatory)][System.Collections.IDictionary]$SprintStats,
        [Parameter(Mandatory)][string[]]$SprintOrder
    )
    $rows = @()
    $prev = $null
    foreach ($s in $SprintOrder) {
        if (-not $SprintStats.Contains($s)) { continue }
        $stat = $SprintStats[$s]
        $deltaMedian = if ($prev -and $null -ne $stat.median -and $null -ne $prev.median) {
            [math]::Round($stat.median - $prev.median, 2)
        } else { $null }
        $rows += [pscustomobject]@{
            sprint = $s; count = $stat.count; mean = $stat.mean; median = $stat.median
            p85 = $stat.p85; delta_median = $deltaMedian
        }
        $prev = $stat
    }
    return $rows
}

function Invoke-CycleTimeAnalysis {
    <#
        Ham tong hop: nhan mang ticket (schema o reference.md) + config, tra ve 1 object day du
        (by_sprint / by_member / by_tracker / histogram / sprint_comparison / skipped) de layer
        trinh bay (report script) dung truc tiep, khong can tinh lai gi them.
    #>
    param(
        [Parameter(Mandatory)][object[]]$Tickets,
        [string[]]$StartStatuses = @('In Progress', 'Doing'),
        [string[]]$EndStatuses = @('Closed', 'Resolved', 'Done'),
        [string[]]$HolidayDates = @(),
        [ValidateSet('BusinessDays', 'CalendarDays')][string]$Unit = 'BusinessDays',
        [double[]]$HistogramBinEdges = @(1, 2, 3, 5, 8, 13),
        [string[]]$SprintOrder = @()
    )

    $results = @($Tickets | ForEach-Object {
        Get-TicketCycleTime -Ticket $_ -StartStatuses $StartStatuses -EndStatuses $EndStatuses `
            -HolidayDates $HolidayDates -Unit $Unit
    })

    $done = @($results | Where-Object { $null -ne $_.cycle_time })
    $skippedNoStart = @($results | Where-Object { $_.skip_reason -eq 'no_start_status' })
    $skippedNotDone = @($results | Where-Object { $_.skip_reason -eq 'not_done_yet' })

    $bySprint = Group-CycleTimeBy -Results $done -GroupField 'sprint'
    $byMember = Group-CycleTimeBy -Results $done -GroupField 'assigned_to'
    $byTracker = Group-CycleTimeBy -Results $done -GroupField 'tracker'

    $histogram = Get-CycleTimeHistogram -Values ($done | ForEach-Object { [double]$_.cycle_time }) -BinEdges $HistogramBinEdges

    $order = if ($SprintOrder.Count -gt 0) { $SprintOrder } else { @($bySprint.Keys) }
    $sprintComparison = Compare-CycleTimeSprints -SprintStats $bySprint -SprintOrder $order

    return [pscustomobject]@{
        unit              = $Unit
        overall           = Get-CycleTimeStats -Values ($done | ForEach-Object { [double]$_.cycle_time })
        by_sprint         = $bySprint
        by_member         = $byMember
        by_tracker        = $byTracker
        histogram         = $histogram
        sprint_comparison = $sprintComparison
        tickets           = $results
        skipped           = [pscustomobject]@{
            no_start_status = $skippedNoStart.Count
            not_done_yet    = $skippedNotDone.Count
        }
    }
}
