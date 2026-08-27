# Flow Type Catalog — Chọn luồng trace theo loại ticket

> Dùng **sau bước ①**（xác định entity）trong [`impact-analysis-checklist.md`](impact-analysis-checklist.md).  
> Ticket có thể thuộc **nhiều type** → chạy **tất cả** template liên quan + gộp ma trận.

---

## 1. Cách chọn type（heuristic）

| Dấu hiệu ticket / slide | Type | Ví dụ |
| ----------------------- | ---- | ----- |
| 申請 / approve / 承認 / 却下 / 非承認 / 代理申請 | **REQ-APPROVAL** | #273663 |
| CSV / export / download / filter / sort / 出力 / cột | **EXPORT-FILTER** | #273541 |
| AT0027 / setting / checkbox / ON-OFF / 基本設定 | **SETTING-FLAG** | #273663（kèm type khác） |
| 打刻 / timesheet / tab / popup hiển thị | **DISPLAY-TIMESHEET** | AT0000/AT0001 |
| Job / batch / 夜間 / 自動 / recalc | **BATCH-JOB** | Job047 |
| Template / 勤務表 / シフト / AT0052 | **TEMPLATE-SHIFT** | #256517 item 2–4 |
| 給与 / payroll / 連携 | **PAYROLL-LINK** | payroll-req-mode |
| 残業 / OT / 事前残業 / 休日出勤 | **OT-WORK** | AT0024C/D |
| Chỉ sửa MSG / validate 1 MH | **UI-MSG-ONLY** | Hotfix nhỏ |

**Không chắc type** → ghi `meta.md` + confirm BA; chạy thêm **REQ-APPROVAL** + **EXPORT-FILTER**（hay thiếu nhất）+ grep SRS rộng.

---

## 2. Khung chung（mọi type — luôn chạy）

Dù type nào, **bắt buộc**:

1. Ma trận **MH × thao tác**（impact-analysis §5.1）
2. **Grep** `docs/specs/` theo entity + mã MH ticket
3. **Web↔Mobile** mapping
4. **terminology.md** trước khi ghi tên tab/field
5. Ghi **Không hỏi** + lý do cho ô không ảnh hưởng

→ Đây là phần **đảm bảo được** cho mọi ticket: không bỏ qua bước ma trận + SRS.

---

## 3. Template theo type

### TYPE: REQ-APPROVAL（申請 → 承認）

**Trace:**

```text
Setting → Batch → Create request → Validate MSG → Tiêu thụ/tính toán
  → Approve → Reject → 非承認 → History record → Display → Export/Report → Mobile
```

**Checklist:** impact-analysis **F, G, H, I, J**（§7）

**Grep SRS:** `申請|承認|却下|非承認|代理|備考|消化|validate|MSG`

**Hay thiếu nếu không chạy:** unapprove, bulk approve, thứ tự tiêu thụ, popup vs màn chính, record convert.

---

### TYPE: EXPORT-FILTER（CSV / download）

**Trace:**

```text
Filter mới → Mix record thiếu field → Sort order → 出力単位（1日1行 / 期間1行）
  → Xuyên ngày / xuyên tháng → Format cột ngày / 曜日 → Giữ-reset filter UI
  → 帳票: đổi 出力単位（ZIP / 1 file）→ granularity sheet（user × 所属履歴 × 休暇グループ）
```

**Checklist:** qa-coverage **B, C, E** + **§2.F**（帳票 出力単位） khi ticket thêm/chỉnh 出力単位 trên MH tạo 帳票

**Grep SRS:** `CSV|export|download|filter|sort|出力|ダウンロード|出力単位|シート|所属履歴|休暇グループ`

**Hay thiếu:** sort khi mix record; 期間で1行 vs 1日1行; cột ngày ngoài slide; **mirror Q&A ticket khác mà không đọc SRS màn 帳票**（vd. AT0073 user nhiều dòng / nhiều group → bỏ sót câu hỏi sheet granularity）.

---

### TYPE: SETTING-FLAG

**Trace:**

```text
Ai sửa setting → Default → ON/OFF → Data cũ → Data pending
  → Batch/job liên quan → MH nào đọc setting → Mobile
```

**Checklist:** impact-analysis **F** + ma trận「MH đọc setting」

**Grep SRS:** `AT0027|基本設定|setting|ON|OFF|checkbox`

**Hay thiếu:** toggle OFF sau khi đã có data; quyền edit; job batch.

---

### TYPE: DISPLAY-TIMESHEET

**Trace:**

```text
Màn chính vs popup vs tab → Cùng entity khác rule → 対象日 / 基準日
  → Quyền xem（self / admin / 所属管理者）→ Mobile AP900x
```

**Checklist:** impact-analysis **I** — **từng tab**, không gom

**Grep SRS:** `AT0000|AT0001|tab|タブ|popup|表示`

**Hay thiếu:** nhầm tên tab; popup khác màn chính.

---

### TYPE: BATCH-JOB

**Trace:**

```text
Trigger job → Input data → Output / side effect → MH hiển thị sau job
  → Setting có stop job không → Retry / manual run
```

**Checklist:** F（batch）+ ma trận MH hiển thị hậu quả

**Grep SRS + code:** `Job|batch|夜間|失効|recalc`

---

### TYPE: TEMPLATE-SHIFT

**Trace:**

```text
Template item mới → 日単位 vs 月単位 → Màn áp dụng（AT0052, 勤務表）
  → Export/import → 複数所属 / filter → Hiển thị lịch
```

**Checklist:** B + I + ma trận template × MH

**Grep SRS:** `template|テンプレ|シフト|AT0052|4週`

---

### TYPE: PAYROLL-LINK

**Checklist:** [`payroll-req-mode.md`](payroll-req-mode.md) + trace field → payroll export

**Không chắc** → confirm BA trước chi tiết.

---

### TYPE: OT-WORK（残業 / 休日出勤 / 当直）

**Trace:**

```text
Setting AT0026/AT0027 → Request type → Calculation → Timesheet reflect
  → Approve → Report → 給与（nếu có）
```

**Checklist:** G + H + I（bỏ F 休暇残 nếu không liên quan）

**Grep SRS:** `残業|OT|休日出勤|当直|事前`

---

### TYPE: UI-MSG-ONLY

Chỉ khi ticket **xác nhận** phạm vi 1 MSG / 1 validate — vẫn grep SRS xem MSG dùng chung chỗ khác không.

---

## 4. Ticket nhiều type（vd. #256517 estimate）

| Item estimate | Types cần chạy |
| ------------- | -------------- |
| 1 CSV 休暇履歴 | EXPORT-FILTER |
| 2–4 Template / shift | TEMPLATE-SHIFT |
| 5 失効後取得 | REQ-APPROVAL + SETTING-FLAG + BATCH-JOB |

Ticket con #273663 = item 5 → **3 type**, không chỉ REQ-APPROVAL.

---

## 5. Mức đảm bảo（trung thực）

| Mức | Nội dung |
| --- | -------- |
| **Luôn có** | Ma trận MH×thao tác; grep SRS; ghi Không hỏi; Mobile mapping |
| **Theo type** | Trace + checklist domain đúng loại（file này） |
| **Chưa cam kết 100%** | Domain mới chưa có trong catalog; SRS/code thiếu; edge case hiếm |
| **Sau Mode A** | BA review `qa-proposed.md` — impact matrix + type đã chọn |

**Kết luận:** Không có một luồng cố định cho mọi ticket — có **router chọn type** + **khung ma trận chung**. Đủ phạm vi khi agent chọn **đúng type**（có thể nhiều type）; thiếu khi chỉ áp luồng #273663 cho ticket CSV/template.

---

## 6. Output bổ sung trong `qa-proposed.md`

```markdown
## Flow types
| Type | Áp dụng? | Lý do |
| REQ-APPROVAL | ✅ | slide: 申請… |
| EXPORT-FILTER | ❌ | không có CSV |
```
