# Cấu hình nhanh (Tuỳ biến)

Đổi giá trị ở **file này**, áp dụng cho toàn bộ skill — không cần dò và sửa rải rác trong SKILL.md hay các reference khác. Dùng khi đổi project/khách hàng, hoặc khi convention của team thay đổi.

## 1. Convention màu / gạch bỏ khi REQ là Google Sheet

Mặc định (đang dùng cho team hiện tại):

| Format phát hiện được | Ý nghĩa mặc định | Ghi chú khi đổi |
|---|---|---|
| Strikethrough | Đã hủy / không còn hiệu lực — không dùng làm baseline | — |
| Chữ màu xanh (`#0000ff`) hoặc đỏ, không gạch | Đoạn **UPDATE** — ưu tiên đối chiếu so với đoạn đen | Nếu dự án/khách dùng màu khác (vd cam, tím) → sửa dòng này và nêu rõ trong báo cáo |
| Chữ đen, không gạch | Baseline — dùng bình thường | — |

Nếu một dự án cụ thể dùng convention khác hẳn (vd không dùng màu mà dùng cột "Status: New/Deleted/Unchanged") → ghi đè toàn bộ bảng trên bằng convention thật của dự án đó, và nêu rõ trong báo cáo mục "Format REQ" là đang theo convention nào.

## 2. Ngưỡng áp dụng Decision Table (mục 1.2)

Mặc định: áp dụng khi có **≥ 2 điều kiện độc lập** kết hợp (vd jobtype × tháng × loại request).

Muốn chặt hơn (chỉ dùng khi ≥3 điều kiện, feature nhỏ bỏ qua) hoặc lỏng hơn (luôn áp dụng bất kể số điều kiện, cho domain rủi ro cao như payroll) → đổi số ở đây, không cần sửa mục 1.2 trong SKILL.md.

## 3. Report depth — `full` / `quick`

| Depth | Khi dùng | Khác biệt so với `full` |
|---|---|---|
| `full` (mặc định) | REQ mới, feature cỡ vừa/lớn, hoặc không rõ độ phức tạp | Đầy đủ mục theo report-templates.md (A–D, E, hoặc F) |
| `quick` | REQ rất nhỏ (1 field, 1 config đơn giản, không có combo điều kiện), hoặc user xin bản rút gọn | Bỏ Decision Table / State Transition khi rõ ràng N/A; **giữ nguyên đầy đủ** Q&A và Regression (đây là 2 phần hay bị bỏ sót nhất, không được cắt) |

**Auto-pick `quick` (không cần hỏi user)** khi **đủ cả 3**:
1. Chỉ 1 màn / 1 field / 1 config flag; và
2. Không có ≥2 điều kiện độc lập kết hợp (dưới ngưỡng mục 2); và
3. Không có state transition / migration / đổi format CSV.

Không đủ 3 điều kiện → giữ `full`. User xin "full" thì luôn `full`. Ghi `depth: quick|full` ở đầu báo cáo.

## 4. Ngôn ngữ output

Mặc định: theo ngôn ngữ user đang dùng trong hội thoại (thường là tiếng Việt). Có thể xuất song ngữ VN/JP hoặc thuần JP nếu BA/khách cần — giữ nguyên cấu trúc mục của report-templates.md, chỉ đổi ngôn ngữ nội dung diễn giải.

## 5. MCP / tool đọc Google Sheet

Xem bảng placeholder (`{{sheets_values_read}}`, `{{sheets_style_detect}}`, ...) tại [req-sheet-format.md](req-sheet-format.md) — đó là nơi map sang tool/MCP thật của môi trường đang chạy.

## 6. Baseline ước lượng thời gian (phút)

Dùng khi điền mục **Ước lượng thời gian** trong báo cáo ([report-templates.md](report-templates.md)). Đổi số cho đúng team nếu khác.

| Mode | Depth | Tay (ước) | Skill (ước) | Tiết kiệm |
|---|---|---|---|---|
| `study` | full | 60 | 20 | ~40 |
| `study` | quick | 30 | 12 | ~18 |
| `review-vp` | full | 45 | 15 | ~30 |
| `delta` | — | 40 (study lại full) | 10 | ~30 |

Ghi rõ trong báo cáo: `Phút (tay) / Phút (skill) / Tiết kiệm` — không bịa số ngoài bảng trừ khi user/team đã đo thực tế.
