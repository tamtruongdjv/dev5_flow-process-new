# Requirements parsing — quick reference

Contract đầy đủ: [requirements-output-spec.md](requirements-output-spec.md).

## Locate inputs

| User gives | Resolve to |
|------------|------------|
| Ticket `#123456` | `docs/tickets/123456/requirements.md` |
| Path trực tiếp | Read file + **list cùng thư mục** `*.md` |
| Chỉ paste nội dung | Parse inline; warn nếu thiếu file phụ/spec linked |

**Luôn chạy:** liệt kê `docs/tickets/{id}/*.md` — bắt file `1a-*.md`, `1b-*.md`.

## Pre-flight (bắt buộc trước khi lập plan)

```
1. Có `## BA-ONLY`?           → Draft — cảnh báo user
2. Có `chờ chốt Q&A #`?       → liệt kê blocker trong plan §0
3. Tiêu đề / REQ payroll?     → §7 H1 vs H2 (không đoán biên)
4. `màn hình mới, chưa có`?    → §8 — đọc docs/specs/at00xx.md
5. Link Reference / spec MD?    → Read trước khi map tasks
6. Sau grep — điểm chưa rõ / nghi ngờ? → Step 3.5 Clarification gate (hỏi user trước khi Write plan)
```

## Parse bảng REQ (HTML table)

Mỗi `<tr>` trong `<tbody>` sau `## 1. Requirements`:

| Cột | Extract |
|-----|---------|
| 1 | `reqId` (integer) |
| 2 | Description HTML → parse § below |
| 3 | Priority: High \| Normal \| Low |
| 4 | Status: In Progress \| Approved \| Rejected \| Deferred |
| 5 | Notes |
| 6 | Date `yyyy-mm-dd` |

Bỏ `<thead>`. Nếu file dùng markdown table thay HTML — parse tương đương theo thứ tự cột.

## Parse Description cell

1. **Screen:** regex đầu ô `<strong>(AT\d{4})` hoặc plain `AT\d{4}` ở dòng title.
2. **Hiện tại block:** từ `<strong>Hiện tại:</strong>` (hoặc `**Hiện tại:**`) đến trước Update.
3. **Update block:** từ `<strong>Update:</strong>` đến hết ô — **nguồn chính cho tasks/tests**.
4. **Bullets:**
   - Cấp 1: `•` hoặc `- ` ở đầu dòng (sau `<br>`)
   - Cấp 2: `&nbsp;&nbsp;•` hoặc indent 2+ spaces
5. **`<code>…</code>`:** extract text → grep list.
6. **Skip for implementation:**
   - `(Tham khảo — đã Release, ticket này không sửa)`
   - Bullets chỉ baseline trong Hiện tại (không duplicate sang tasks trừ khi cần context)
7. **Verify-only signals:**
   - Notes: `Không cần sửa code`, `xác nhận hành vi`
   - Update bullet: `Không cần sửa xử lý phía màn hình`

## Screen → code paths (Attendance)

| Layer | Pattern |
|-------|---------|
| FE Angular | `service-web-front/.../pages/at/at{NNNN}/` hoặc repo FE riêng `web-drjoy/.../at{NNNN}/` |
| REST gateway | `service-web-front/.../controller/`, `.../service/` |
| gRPC domain | `service-attendance/.../rpc/server/`, `.../service/` |
| Proto | `protobuf/proto/attendance.proto` |
| Payroll | `*DayWorkingTimeCalculator`, `*MonthPayrollStrategy`, `DataExport*Prepare` |
| Batch/Job | `service-batch/.../Job*Runner` |
| New screen spec | `docs/specs/at{NNNN}.md` |

## Phase grouping heuristics

| Signal | Gợi ý phase |
|--------|-------------|
| Proto/message mới | Phase 1 — proto trước domain |
| Mongo entity/field | Phase 1–2 — model + repository |
| Chỉ UI label/validation | Phase FE — có thể song song |
| Job047/Job106/… | Phase batch — sau domain |
| Payroll field mới | 8-layer pipeline → dùng `@attendance-payroll-add-field` |
| REQ verify-only | Phase cuối — test matrix only |

## Risk floor

| Signal | Floor |
|--------|-------|
| payroll, 給与連携, DayWorkingTime* | **Critical** |
| Proto breaking, grant leave, AT0022 settle | **High** |
| Chỉ thêm filter UI + query | Medium |
| Verify-only REQ | Low |

## Output

Write full plan → `cursor-docs/#{ticket}-{slug}-implementation-plan.md` using [plan-template.md](plan-template.md).

Chat: **Risk** + ≤5 bullets + path — không dump full MD.
