# Quy tắc format Google Sheet (áp dụng cho cả 3 sheet dịch)

Đây là quy tắc format, không phải nội dung dịch — áp dụng khi tạo/chỉnh sửa file spec VN
(`Điều kiện chung`, `Hạng mục tính lương`, `Bảng pattern`).

> **Toàn bộ giá trị cụ thể (mã màu hex, font, wrap, độ rộng cột, don_vi options) nằm ở
> [`rules/colors.json`](rules/colors.json) và [`rules/format_rules.json`](rules/format_rules.json)** —
> file này chỉ giải thích KHI NÀO dùng giá trị nào và TẠI SAO. Muốn đổi 1 mã màu hoặc 1 hằng số format
> thì sửa ở JSON, không sửa số ở đây (để tránh 2 nơi lệch nhau).

1. **Vertical align: giữa (middle)** cho toàn bộ cell có nội dung — không để align trên (top) hay dưới
   (bottom), bất kể cell 1 dòng hay nhiều dòng.
2. **Horizontal align:**
   - Mặc định: **căn trái** cho hầu hết cell (nội dung text, mô tả logic, tên hạng mục...).
   - Riêng 2 cột sau **căn giữa theo chiều ngang** vì đây là dạng pull-down/checkbox, không phải câu
     văn dài: cột "Vượt quá 60h" / "Đối tượng count 60h" (60時間超えの累計対象), và cột "Đơn vị" (単位).
3. **Font: Arial** — font mặc định của Google Sheets, áp dụng cho toàn bộ nội dung (không đổi font
   family khác, dù spec JP gốc có thể dùng font khác như "Comic Sans MS" cho header — không copy font
   đó, vẫn dùng Arial).
4. **Wrap strategy: WRAP — BẮT BUỘC cho toàn bộ cell đã ghi nội dung**, ở cả 3/5 sheet (`Điều kiện
   chung`, mỗi sheet `Hạng mục tính lương`, `Bảng pattern`). Nếu không set `wrap_strategy: WRAP` (qua
   `format_cells`), Google Sheet giữ mặc định `OVERFLOW_CELL`/1 dòng — nội dung nhiều dòng hoặc câu dài
   bị ẩn/tràn ra ngoài, nhìn như bảng lỗi dù dữ liệu đã đúng. Set WRAP **cùng lúc** với bước áp font/
   align (bước 6 trong `SKILL.md`), không tách thành bước riêng dễ quên. Sau khi WRAP, chạy
   `auto_resize_dimensions` (dimension ROWS) để hàng tự giãn theo nội dung đã wrap.

## Màu header — lấy đúng màu từ spec JP gốc, không tự chọn màu khác

Header 2 dòng đầu của sheet `Hạng mục tính lương` trong spec JP gốc luôn có background màu theo nhóm
cột (đã xác nhận qua `get_cell_formats` trên nhiều file mẫu) — copy đúng các màu này khi build sheet VN,
áp cho cả 2 dòng header:

| Nhóm cột | Màu hex | Style |
|---|---|---|
| `#`, `Tên hạng mục`, `Code` (cột admin bên trái, tương ứng A-D) | `#D0E0E3` | bold, underline, horizontal CENTER, vertical MIDDLE |
| Từ `Hạng mục Dr.JOY` đến `Export PDF`/ghi chú (cột nghiệp vụ chính, tương ứng E-P) | `#F6B26B` | bold, underline, horizontal CENTER, vertical MIDDLE |
| `Estimate`, `Dev`, `Tester` (cột nội bộ dev, tương ứng Q-S) | `#F4CCCC` | bold, underline, horizontal CENTER, vertical MIDDLE |

Header sheet `Điều kiện chung` (dòng "#/Category/nội dung"): màu `#FDE9D9`, bold, horizontal LEFT,
vertical MIDDLE (khác nhóm màu trên — đây là bảng checklist, không phải bảng hạng mục).

**Bold tiêu đề — BẮT BUỘC**: dòng 1 và dòng 2 (2 dòng header) của MỌI sheet đều phải **bold**, không chỉ
tô màu. Áp dụng cho cả `Điều kiện chung` (dòng "#"/"Category"/"Đối tượng...") và mỗi sheet `Hạng mục
tính lương` (dòng 1 + dòng 2 header). Dòng tiêu đề lớn phía trên bảng (ví dụ chữ "Điều kiện chung" ở B1)
cũng bold, và set `wrap_strategy: OVERFLOW_CELL` (không WRAP) vì đây là tiêu đề 1 dòng, không phải nội
dung bảng — WRAP làm chữ bị bóp xuống nhiều dòng trong cột hẹp, nhìn sai.

Nếu số cột thực tế của 1 bệnh viện lệch với layout A-S chuẩn (thiếu/dư cột), luôn **kiểm tra màu thật
bằng `get_cell_formats` trên chính spec JP gốc đang dịch** trước khi tô màu theo bảng trên — không suy
diễn máy móc khi cấu trúc cột khác chuẩn.

## Viền bảng (border) — BẮT BUỘC cho CẢ 3 SHEET (Điều kiện chung, Hạng mục tính lương, Bảng pattern)

**Không chỉ riêng `Điều kiện chung`** — lỗi thật đã xảy ra (xem `references/changelog.md` Ticket #3):
viền chỉ được áp cho `Điều kiện chung`, 2 sheet `Hạng mục tính lương` bị bỏ sót hoàn toàn (không có viền
nào) đến khi BA phải chỉ ra. Mọi
sheet dịch phải có viền kẻ đen (border) dạng lưới đầy đủ cho **toàn bộ vùng đang có dữ liệu, tính cả dòng/
cột header** — không chỉ từ dòng/cột nội dung chính trở đi:

- `Điều kiện chung`: tính cả cột spacer bên trái (cột A) và dòng tiêu đề "Điều kiện chung" ở trên cùng
  (riêng dòng tiêu đề B1 KHÔNG kẻ viền dọc — bảng thật chỉ bắt đầu từ dòng 2, xem mục border dòng 1 dưới).
- `Hạng mục tính lương` (mỗi sheet): viền từ A1 đến cột cuối có dữ liệu (thường đến P), tính cả 2 dòng
  header.
- `Bảng pattern`: viền cho bảng ma trận chính (từ dòng có header daytype/khung giờ trở xuống) — dòng 6-7
  (nhãn nhóm WTT/Workform) không cần viền dọc riêng nếu đã tô màu theo cụm.

Thiếu viền ở cột/dòng ngoài cùng làm bảng nhìn "hở" 1 cạnh, không giống bảng thật.

**QUAN TRỌNG (phát hiện 2026-08-18): gọi `format_cells` với borders trên 1 range nhiều dòng nhiều cột
(ví dụ `A1:D33`) trong 1 lần chỉ vẽ được viền NGOÀI của cả khối** (giống vẽ khung quanh toàn bảng) —
KHÔNG tự vẽ lưới ô bên trong (giữa dòng với dòng, giữa cột với cột). Kết quả thực tế: chỉ thấy 1 cạnh
viền (thường là cạnh phải cột cuối) chứ không phải lưới đầy đủ. Vì vậy phải áp theo đúng 2 bước sau,
KHÔNG áp 1 lần cho cả khối:

1. **Viền ngang (giữa các dòng)**: gọi riêng từng dòng `A{r}:D{r}` (r = 1..{dòng cuối}) với
   `top+bottom+left+right` đều `SOLID` — mỗi dòng 1 lệnh `format_cells` riêng.
2. **Viền dọc (giữa các cột)**: gọi riêng theo CỘT cho cả cụm dòng cùng lúc — cột đầu (`A1:A{cuối}`)
   set `right: SOLID`; các cột giữa (`B1:B{cuối}`, `C1:C{cuối}`...) set cả `left` và `right: SOLID`; cột
   cuối (`D1:D{cuối}`) set `left: SOLID`.

Làm đủ cả 2 bước mới ra lưới ô đầy đủ. Sau khi áp, luôn nhắc BA xác nhận lại bằng mắt (không có cách đọc
lại border qua `get_cell_formats` để tự kiểm chứng — tool này không trả về thông tin border).

## Cột trạng thái (A) ở sheet Hạng mục tính lương — không wrap, đủ rộng

Cột A (ghi trạng thái `Xóa`/`Thêm mới` cho item bị xoá/thêm mới so với bản cũ) phải **đủ rộng để hiện
trọn chữ trên 1 dòng** (tối thiểu ~70px) và set `wrap_strategy: OVERFLOW_CELL` (không WRAP) — cột hẹp +
WRAP làm chữ cuối bị đẩy xuống dòng dưới (ví dụ "Thêm mới" bị tách chữ "m" xuống dòng 2), nhìn xấu.

## Sheet `Bảng pattern` — màu nhóm header dòng 6-7 (theo file mẫu)

Dòng 6-7 (nhãn nhóm WTT/Workform phía trên bảng ma trận) phải tô màu theo **4 cụm riêng biệt**, mỗi cụm
1 màu khác nhau để phân tách rõ:

| Cụm | Nội dung | Màu hex gợi ý |
|---|---|---|
| `WTT trên Dr.JOY` (cột A, có thể gộp B-C nếu đang dùng làm spacer) | `#D0E0E3` |
| `[Workform] 常勤(Fulltime)` — gloss theo `rules/vocabulary.json` (category `workform`), không phải "(Full-time)" cũ | `#F6B26B` |
| `[Workform] 非常勤 (Parttime General)`/`その他 (Other)` | `#B6D7A8` |
| `[Workform] 常勤（派遣）(Fulltime Dispatch)` | `#D9D2E9` |

**Từ dòng 8 trở xuống (header "daytype/Plan-OT/Khung giờ", "≤60h/60h+", và toàn bộ bảng ma trận) KHÔNG
tô màu** — chỉ có border lưới (xem mục border ở trên áp riêng cho bảng ma trận, KHÔNG áp cho dòng 6-7).

## Độ rộng cột — không để tất cả cột bằng nhau

Google Sheet mới tạo mặc định mọi cột rộng bằng nhau (~100px) — với bảng nhiều cột dài/ngắn khác nhau
(ví dụ "Nội dung export ①" cần rất rộng, "Code"/"Format"/"単位" chỉ cần hẹp), giữ độ rộng mặc định làm
nội dung bị wrap dày đặc, nhìn giống như các cột bị lệch nhau. Luôn set độ rộng riêng theo mục đích cột
sau khi ghi nội dung (dùng `update_dimension_properties`), ước lượng theo độ dài nội dung thực tế mỗi
cột — không để nguyên default.
