# Layer trinh bay: doc ticket (tu file JSON hoac -- sau nay -- tu Redmine), goi lib tinh toan,
# in bang ra console + ghi file .md vao data/reports/.
#
# HIEN TAI: data source la file JSON local (-TicketsJsonPath), dung cho test/demo va cho toi khi
# user cung cap wiring Redmine that (xem TODO trong Get-CycleTimeTicketsFromRedmine ben duoi).
#
# Vi du chay voi fixture co san:
#   powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\cycle-time-report.ps1 `
#       -TicketsJsonPath .\data\sample\sample-tickets.json -Unit BusinessDays

param(
    [string]$TicketsJsonPath,
    [ValidateSet('BusinessDays', 'CalendarDays')][string]$Unit = 'BusinessDays',
    [string[]]$StartStatuses = @('In Progress', 'Doing'),
    [string[]]$EndStatuses = @('Closed', 'Resolved', 'Done'),
    [string[]]$HolidayDates = @(),
    [string[]]$SprintOrder = @(),
    [string]$OutMarkdownPath
)

. "$PSScriptRoot\lib\cycle-time-calc.ps1"

function Get-CycleTimeTicketsFromRedmine {
    <#
        TODO (cho lan sau, khi user cung cap input that):
          - Xac dinh nguon field: Redmine issue journals (doi status) qua MCP user-drjoy-mcp,
            hoac custom field ghi san start/end date neu team khong bat "log status change".
          - Mapping StartStatuses/EndStatuses hien la tham so mac dinh o day; can doi khop
            voi ten status THAT trong /issue_statuses.json cua Redmine kit (giong cach
            estimate-report doc "chua closed" tu /issue_statuses.json thay vi doan ten status).
          - Convert journal entries (field 'status_id' thay doi) -> mang status_history theo dung
            schema o references/reference.md (status = TEN status, khong phai id) roi truyen thang
            vao Invoke-CycleTimeAnalysis, khong sua lib/cycle-time-calc.ps1.
          - Cache pattern: tham khao estimate-report (scripts/estimate-by-member-period.ps1) --
            cache theo {team}_{sprint}, cache-first, chi refresh khi doi ky hoac user yeu cau.
    #>
    param([string]$ProjectId, [string]$SprintVersion)
    throw "Chua wiring Redmine that su. Dung -TicketsJsonPath voi file JSON theo schema references/reference.md, hoac cho user cung cap input truoc."
}

if (-not $TicketsJsonPath) {
    Write-Error "Thieu -TicketsJsonPath. Nguon du lieu Redmine that chua duoc noi day (xem TODO trong Get-CycleTimeTicketsFromRedmine). Dung fixture demo: .\data\sample\sample-tickets.json"
    exit 1
}
if (-not (Test-Path $TicketsJsonPath)) {
    Write-Error "Khong tim thay file: $TicketsJsonPath"
    exit 1
}

$tickets = Get-Content -Raw -Path $TicketsJsonPath | ConvertFrom-Json
$analysis = Invoke-CycleTimeAnalysis -Tickets $tickets -Unit $Unit `
    -StartStatuses $StartStatuses -EndStatuses $EndStatuses `
    -HolidayDates $HolidayDates -SprintOrder $SprintOrder

$unitLabel = if ($Unit -eq 'BusinessDays') { 'ngay lam viec' } else { 'ngay lich' }

Write-Host "=== Cycle Time tong quan ($unitLabel) ===" -ForegroundColor Cyan
$analysis.overall | Format-List | Out-Host

Write-Host "=== Theo sprint ===" -ForegroundColor Cyan
$analysis.sprint_comparison | Format-Table sprint, count, mean, median, p85, delta_median -AutoSize | Out-Host

Write-Host "=== Theo member ===" -ForegroundColor Cyan
foreach ($k in $analysis.by_member.Keys) {
    $s = $analysis.by_member[$k]
    Write-Host ("{0,-20} count={1,-4} mean={2,-6} median={3,-6} p85={4}" -f $k, $s.count, $s.mean, $s.median, $s.p85)
}

Write-Host "=== Theo loai ticket (tracker) ===" -ForegroundColor Cyan
foreach ($k in $analysis.by_tracker.Keys) {
    $s = $analysis.by_tracker[$k]
    Write-Host ("{0,-20} count={1,-4} mean={2,-6} median={3,-6} p85={4}" -f $k, $s.count, $s.mean, $s.median, $s.p85)
}

Write-Host "=== Phan bo (histogram, $unitLabel) ===" -ForegroundColor Cyan
$analysis.histogram | Format-Table bucket, count -AutoSize | Out-Host

Write-Host ("Bo qua: {0} ticket chua tung In Progress, {1} ticket dang lam chua xong" -f $analysis.skipped.no_start_status, $analysis.skipped.not_done_yet) -ForegroundColor Yellow

if (-not $OutMarkdownPath) {
    $stamp = if ($SprintOrder.Count -gt 0) { ($SprintOrder -join '_') } else { 'all' }
    $OutMarkdownPath = Join-Path $PSScriptRoot "..\data\reports\cycle-time_${stamp}.md"
}
New-Item -ItemType Directory -Force -Path (Split-Path $OutMarkdownPath) | Out-Null

$md = @()
$md += "# Bao cao Cycle Time ($unitLabel)"
$md += ""
$md += "> *Nhan xet (tham khao):* diem so duoc tinh tu lan dau tien ticket vao trang thai '$($StartStatuses -join ', ')' den lan dau tien vao '$($EndStatuses -join ', ')'. Ticket bi reopen khong lam phinh so nay (xem chi tiet logic o lib/cycle-time-calc.ps1)."
$md += ""
$md += "## Tong quan"
$md += "| count | mean | median | p85 | min | max |"
$md += "| --- | --- | --- | --- | --- | --- |"
$o = $analysis.overall
$md += "| $($o.count) | $($o.mean) | $($o.median) | $($o.p85) | $($o.min) | $($o.max) |"
$md += ""
$md += "## Theo sprint"
$md += "| Sprint | count | mean | median | p85 | delta median |"
$md += "| --- | --- | --- | --- | --- | --- |"
foreach ($row in $analysis.sprint_comparison) {
    $md += "| $($row.sprint) | $($row.count) | $($row.mean) | $($row.median) | $($row.p85) | $($row.delta_median) |"
}
$md += ""
$md += "## Theo member"
$md += "| Member | count | mean | median | p85 |"
$md += "| --- | --- | --- | --- | --- |"
foreach ($k in $analysis.by_member.Keys) {
    $s = $analysis.by_member[$k]
    $md += "| $k | $($s.count) | $($s.mean) | $($s.median) | $($s.p85) |"
}
$md += ""
$md += "## Theo loai ticket"
$md += "| Tracker | count | mean | median | p85 |"
$md += "| --- | --- | --- | --- | --- |"
foreach ($k in $analysis.by_tracker.Keys) {
    $s = $analysis.by_tracker[$k]
    $md += "| $k | $($s.count) | $($s.mean) | $($s.median) | $($s.p85) |"
}
$md += ""
$md += "## Phan bo"
$md += "| Khoang ($unitLabel) | So ticket |"
$md += "| --- | --- |"
foreach ($b in $analysis.histogram) {
    $md += "| $($b.bucket) | $($b.count) |"
}
$md += ""
$md += "## Bo qua khoi tinh toan"
$md += "- Chua tung vao trang thai bat dau: $($analysis.skipped.no_start_status) ticket"
$md += "- Dang lam, chua hoan thanh: $($analysis.skipped.not_done_yet) ticket"

$md -join "`n" | Set-Content -Path $OutMarkdownPath -Encoding UTF8
Write-Host "Da ghi bao cao: $OutMarkdownPath" -ForegroundColor Green
