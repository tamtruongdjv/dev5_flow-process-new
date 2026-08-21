# Mục 2 — Reference Documents（Dev ticket）

> **Chốt:** Khi phân tích ticket Dev, nếu BA đính kèm **Figma**, **slide**, **spec sheet/doc**, **file payroll**, hoặc link liên quan khác → skill **tự thêm** vào **mục 2. Reference Documents** trong `requirements.md` **và** sync lên tab Investigation **`1.REQ`**（cuối sheet）.
> Master = repo; Sheet = view đồng bộ.

---

## Khi nào chạy

| Mode | Hành động |
| ---- | --------- |
| **Mode A Dev** | Sau khi đọc Redmine + slide/Figma BA gắn → gen / cập nhật bảng mục 2 |
| **Mode B Dev** | Nếu BA bổ sung link mới trong ticket / Q&A → thêm hàng; **không xóa** hàng đã chốt trừ khi BA lệnh |
| **Bug** | ❌ — không dùng mục 2 trên `1.REQ` |

---

## Nguồn link（thứ tự ưu tiên — chốt BA 2026-08-07）

1. **Design Figma / mockup / slide** BA ghi trong subject hoặc khối BA-ONLY（`Spec` row）
2. **Ticket Redmine đã Released, liên quan trực tiếp** — cùng pattern / có khả năng đối ứng tương tự（vd. #262274 tham chiếu UI đã release）
3. **Payroll:** link spec tính lương chi tiết（[`payroll-req-mode.md`](payroll-req-mode.md)）
4. **SRS repo**（chỉ khi BA gắn link Doc/Sheet chính thức — không thay bằng path nội bộ trừ khi ticket trỏ rõ）

**Không** thêm link trùng URL. **Không** thêm link Investigation / Redmine ticket của chính ticket đang phân tích vào mục 2.

**Không** thêm link **Group Thread trao đổi CS / nội bộ** (vd. link `app.drjoy.jp/gr/...` dẫn tới thread yêu cầu) — đây là nguồn phát sinh ticket, không phải tài liệu tham chiếu kỹ thuật cho Dev/TE. Nếu BA cần lưu vết nguồn yêu cầu, ghi trong khối `BA-ONLY`, không đưa vào mục 2 handoff.

---

## Cấu trúc

### Trong `requirements.md`

Sau bảng **## 1. Requirements**, thêm **## 2. Reference Documents** — bảng HTML **4 cột**:

| Cột | Header | Nội dung |
| --- | ------ | -------- |
| # | `#` | Số thứ tự 1, 2, 3… |
| URL | `URL` | `<a href="…">Label ngắn</a>` — **anchor text là label ngắn**（vd. `Ticket #262274`, `Design Figma AT0029`）, **không** để URL dài làm anchor text |
| Notes | `備考/Notes` | Mô tả ngắn **nội dung file**（xem heuristic bên dưới） |
| Date | `記入日` | `YYYY-MM-DD` — ngày BA đính kèm / ngày skill thêm lần đầu |

**Vì sao anchor text phải ngắn（chốt BA 2026-08-07）:** `sync_req_to_sheet.py` lấy chính anchor text này làm label hiển thị cho công thức `=HYPERLINK(url, label)` trên Sheet — anchor text dài (URL nguyên văn) sẽ hiện nguyên URL dài trên Sheet thay vì link ngắn dạng "button". Không đặt label → script tự fallback dùng URL làm label.

```html
## 2. Reference Documents

<table style="width:100%; table-layout:fixed; border-collapse:collapse">
<colgroup>
<col style="width:4%" />
<col style="width:54%" />
<col style="width:26%" />
<col style="width:16%" />
</colgroup>
<thead>
<tr>
<th width="4%" style="width:4%; white-space:nowrap">#</th>
<th width="54%" style="width:54%">URL</th>
<th width="26%" style="width:26%">備考/Notes</th>
<th width="16%" style="width:16%; white-space:nowrap">記入日</th>
</tr>
</thead>
<tbody>
<tr>
<td style="white-space:nowrap; vertical-align:middle">1</td>
<td style="vertical-align:middle"><a href="https://www.figma.com/design/…">Design Figma AT0029</a></td>
<td style="vertical-align:middle">Design Figma AT0029（Web）</td>
<td style="white-space:nowrap; vertical-align:middle">2026-07-29</td>
</tr>
</tbody>
</table>
```

**Trên Sheet:** cột URL hiển thị dạng hyperlink thật（xanh, gạch chân, click được）qua công thức `HYPERLINK()` — không phải chuỗi text trần.

**Không** blank line trong `<tbody>`. Căn dọc `vertical-align:middle`（giống bảng REQ）.

### Trên Sheet `1.REQ`

| Hàng | Cột | Nội dung |
| ---- | --- | -------- |
| … | B | `2. Reference Documents`（template có sẵn） |
| header | C / D / H / I | `#` / `URL` / `備考/Notes` / `記入日` |
| data | C | # |
| | D | URL |
| | H | Notes |
| | I | 記入日 |

Cột E～G **để trống**. Sync bằng `scripts/sync_req_to_sheet.py`（cùng lệnh với bảng REQ）.

---

## Heuristic cột Notes（備考）

Ghi **ngắn, tiếng Việt hoặc JP+VN**, mô tả **nội dung file** — không copy tên file dài.

| Dấu hiệu URL / ngữ cảnh ticket | Notes gợi ý |
| ------------------------------ | ----------- |
| `figma.com/design` + `AT_` / `_PC` / Web | `Design Figma AT00xx（Web）` — lấy mã MH từ ticket / node |
| `figma.com/design` + `AP_` / Mobile | `Design Figma Mobile（AP90xx）` hoặc `Design Figma Mobile（勤怠 AP）` |
| `figma.com/design`（không rõ MH） | `Design Figma` + màn/chức năng từ ticket |
| `docs.google.com/presentation` | `Slide spec` + chủ đề（vd. `Slide spec 失効後の休暇取得（slide 11）`） |
| `docs.google.com/spreadsheets` | `Spec sheet` + tên ngắn |
| `docs.google.com/document` | `Spec doc SRS AT00xx` hoặc tên doc |
| Payroll / 給与連携 / spec lương BA gắn | `File spec tính lương` |
| Template Excel / CSV mẫu | `Template` + loại（vd. `Template import 申請種類`） |
| Không chắc | Ghi mô tả ngắn nhất có thể + **confirm BA** nếu cần |

---

## 記入日

| Trường hợp | Giá trị |
| ---------- | ------- |
| Link có sẵn trên Redmine kèm ngày upload / comment BA | Ngày đó（`YYYY-MM-DD`） |
| Link mới trích từ ticket lần đầu phân tích | **Ngày phân tích**（Mode A） |
| Link BA bổ sung sau（Mode B） | **Ngày cập nhật** Mode B |

---

## Quy trình Mode A（tóm tắt）

1. Đọc Redmine + mô tả ticket → liệt kê URL / file đính kèm.
2. Với mỗi link: sinh **Notes** theo heuristic; gán **記入日**.
3. Ghi bảng **## 2. Reference Documents** vào `requirements.md`（**luôn có** sau bảng REQ — có thể 0 hàng nếu ticket không có link; vẫn giữ header section + tbody trống **không** khuyến khích — nếu không có link thì bỏ qua section hoặc để tbody trống và báo BA）.
4. Chạy `python scripts/sync_req_to_sheet.py {id}` → sync **cả REQ + Reference**.

---

## Handoff team VN（Mode B）

Mục 2 **giữ lại** trong file handoff（không thuộc BA-ONLY）— team Dev/TE cần link design/spec.

Khối **BA-ONLY**（intro, mapping slide chi tiết）vẫn gỡ khi handoff; **mục 2 không gỡ**.

---

## Cổng chất lượng（ERROR）

- [ ] Mọi link Figma/slide/spec BA gắn trên ticket đã có hàng tương ứng mục 2（MD + Sheet）
- [ ] Cột Notes **không để trống**（trừ BA xác nhận không mô tả được）
- [ ] Sheet mục 2 khớp MD（# / URL / Notes / 記入日）

Chi tiết sync: [`investigation-req-sync.md`](investigation-req-sync.md) § Reference Documents.
