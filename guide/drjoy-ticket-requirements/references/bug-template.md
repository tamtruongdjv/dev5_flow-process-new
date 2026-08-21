# Template Bug — tracker = Bug

> Mẫu: Redmine [#258633](https://redmine.famishare.jp/issues/258633)  
> File Report bug: custom field「バグ報告リンク」→ sheet **`1.VN_Report`** (bỏ qua sheet khác trừ khi BA chỉ định).

---

## Phân nhánh tracker

| Tracker Redmine | Output Mode A |
| --------------- | ------------- |
| **Dev** | `requirements.md` — template Dev |
| **Bug** | Ghi thẳng Sheet **`1.VN_Report`** theo cấu trúc dưới — **không** ép bảng REQ Hiện tại/Update kiểu Dev |

Custom field「Ticket Type」= Bug cũng coi là nhánh Bug nếu tracker không rõ.

---

## Output (chốt)

**Ghi thẳng vào Google Sheet `1.VN_Report`** của file Report bug gắn ticket（link custom field / Description）.

- **Không** lấy `bug-report.md` làm output chính production.
- Trước khi **ghi đè** ô đã có nội dung: nếu **không chắc** nội dung mới đúng hơn bản cũ → **confirm BA**（tránh ghi đè nhầm）.
- Ô trống hoặc rõ ràng là draft Mode A lần đầu → được điền 1.1 / 1.2（và 2 khi đủ căn cứ — xem dưới）.

---

## Cấu trúc `1.VN_Report`

```
1. 障害発生の概要 | Tổng quan
   1.1. 発生事象 | Sự kiện xảy ra
   1.2. 影響範囲 | Phạm vi tác động
2. 暫定対処 | Biện pháp tạm thời
3. 調査結果 | Kết quả điều tra
   3.1～3.7 …
4. 再発防止 | Biện pháp phòng ngừa
```

---

## Ai điền gì / Skill làm gì

### Mode A — Skill **tự động ghi Sheet**

| Mục | Skill |
| --- | ----- |
| **1.1 発生事象** | ✅ Tự điền từ Description（+ attachment nếu cần） |
| **1.2 影響範囲** | ✅ Tự điền từ Description |

### Mục **2. 暫定対処** — ý nghĩa（bắt buộc nắm đúng）

**暫定対処** = cách **tạm thời** để user **vẫn thao tác được** và/hoặc **hiển thị đúng data** trong lúc **chưa fix triệt để**（chưa release bản sửa nguyên nhân）.

Ví dụ đúng nghĩa:

- User có điều kiện đặc biệt → lỗi file / lỗi thao tác → tạm thời: **bỏ / tránh điều kiện đặc biệt đó**（đổi cách nhập, tách data, không dùng option gây lỗi…）để vẫn làm việc được.
- Tạm thời chia nhỏ file / dùng encoding khác / thao tác thủ công theo bước B thay vì A.

**Không** nhầm với: giải pháp coding lâu dài（3.5 ソリューション）, nguyên nhân（3.4）, hay “đã fix xong”.

### Mục **2** — Skill điền thế nào

Skill **có thể** đề xuất / điền khi có căn cứ **đúng nghĩa trên**:

1. Description / comment **đã nêu** cách tạm thời cho user → điền đúng ý đó（non-tech, rõ “tạm thời làm gì để vẫn dùng được”）.
2. Điều tra hành vi / code cho thấy **workaround vận hành rõ**（vd. tránh ký tự đặc biệt; import từng nhóm; tắt điều kiện X tạm…）→ đề xuất trong chat; ghi Sheet chỉ khi **chắc**.
3. **Không** bịa workaround; **không** ghi hướng dẫn kỹ thuật Dev thay cho thao tác user.
4. **Không điền được** hoặc **không chắc** → **confirm BA** hoặc **báo rõ trong chat: không tự điền được mục 2** — để trống / không ghi đè Sheet. **Không** bịa「Không」nếu chưa rõ là không có workaround.

Ghi đè ô 2 đã có sẵn → confirm BA nếu không chắc.

### Sau điều tra — Dev / TE

Mục **3**（3.1～3.7）và phòng ngừa Dev/TE theo quy trình bug. Skill **không** Mode A tự điền các mục này.

### Khi kết luận lỗi do BA（sai / thiếu spec）

BA điền thêm（thủ công hoặc lệnh skill rõ）: **3.4 / 3.5 / 4**（phần BA）. Skill **không** tự nhảy sang các mục này.

---

## Quy tắc viết 1.1 / 1.2（Mode A — bắt buộc）

| Rule | Chi tiết |
| ---- | -------- |
| **Không dùng `**` / markdown bold** | Sheet hiển thị thẳng text; không bọc sao |
| **Một ý = một hàng Sheet** | Mỗi thông tin **một row riêng** — **không** gộp nhiều ý bằng `\n` trong cùng một ô |
| **Dòng trắng giữa tiêu đề các phần** | **Một hàng trống** giữa 1.1 ↔ 1.2 ↔ 1.3 ↔ mục 2… — **không** thêm hàng trống giữa tiêu đề và nội dung ngay bên dưới |
| **1.1 — sự kiện** | Chỉ mô tả hiện tượng + MH/chức năng; **không** ghi tên bệnh viện / officeId / môi trường |
| **1.2 — phạm vi** | Ghi bệnh viện / officeId; dùng **bệnh viện**（không 「cơ sở」）; **không** nhắc SRS / spec |
| **Web vs Mobile** | Chỉ ghi khi ticket **có** màn Mobile liên quan. MH chỉ Web（không cặp Mobile, vd. AT0049）→ **không** nhắc web/mobile |
| **Chỉ nội dung user đọc được** | **Không** đưa thuật ngữ / ký hiệu nội bộ skill lên Sheet（vd. 「Không hỏi」, Profile, flow type, Mode A, Dev/TE nội bộ, "workaround" tiếng Anh…） |
| **Thuật ngữ** | Bám `terminology.md` — vd. 職員コード → **Employee code**; trong prose Bug Report dùng **user**（không 「nhân viên」/「người」） |

### Thêm mục mới (1.3, ...) trên `1.VN_Report` — bắt buộc giữ đúng layout template

MCP Sheets `update_sheet_values` chỉ **ghi đè giá trị** trong range có sẵn — **không** chèn/xoá được dòng thật. Viết nội dung mới đè trực tiếp lên các dòng trống của template (kiểu nhồi nhiều ý vào 1 dòng, hoặc để dư dòng trống cũ của mục trước) **vi phạm rule「Dòng trắng giữa tiêu đề các phần」và「Một ý = một hàng Sheet」** ở trên — lỗi thật đã xảy ra khi thêm mục 1.3 cho #250743 (dòn thừa không xoá + thiếu dòng trống trước mục 2).

Quy trình đúng khi cần thêm dòng / mục mới vào `1.VN_Report`:

1. **Chèn dòng thật** bằng `scripts/insert_sheet_rows.py`（dùng chung credentials với `sync_req_to_sheet.py`, gọi `insertDimension` — giữ format/merge như bấm "Insert row above" trên UI）:
   ```bash
   python scripts/insert_sheet_rows.py {spreadsheet_id} "1.VN_Report" --before-row {N} --count {n}
   ```
2. Xoá dòng thừa (nếu có do đợt sửa trước để lại) bằng cùng script:
   ```bash
   python scripts/insert_sheet_rows.py {spreadsheet_id} "1.VN_Report" --delete-from-row {N} --count {n}
   ```
3. Sau khi chèn/xoá, **đọc lại toàn bộ block đang sửa** (`get_sheet_values`) để lấy đúng số dòng hiện tại — không suy đoán số dòng bằng nhẩm tay, dễ lệch off-by-one.
4. Ghi nội dung: **header 1 dòng riêng, mỗi ý nội dung 1 dòng riêng**, và đảm bảo **đúng 1 dòng trống** trước tiêu đề mục kế tiếp (1.1↔1.2↔1.3↔mục 2…).
5. **Kiểm tra màu chữ** bằng `get_cell_formats` trước khi báo xong — các ô placeholder gốc của template (`ví dụ:`, `{...}`) dùng `textColor #666666` (chữ mờ); ô mới ghi đè lên placeholder đó **giữ nguyên format cũ** nếu chỉ dùng `update_sheet_values`. Ô nào hiển thị nội dung thật mà còn `#666666` → reset về đen bằng `format_cells` (`text_color: "#000000"`).

---

## Q&A với Bug

- `2b` khi cần hỏi khách JP.
- Mode B: cập nhật Sheet liên quan từ Resolved（không ép format Dev REQ）; ghi đè không chắc → confirm BA.
