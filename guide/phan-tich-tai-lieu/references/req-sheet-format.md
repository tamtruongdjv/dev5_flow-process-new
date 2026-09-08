# Đọc Google Sheet REQ — format (màu / gạch bỏ)

BẮT BUỘC khi nguồn là Google Sheet (`1.REQ` / Q&A / cột Update, hoặc sheet tương đương). Chạy **trước** khi chốt logic / đối chiếu Viewpoint.

## Tool / MCP (placeholder — không hard-code tên server)

Đổi MCP/tool theo môi trường user; giữ **hành vi** dưới đây.

| Placeholder | Vai trò | Ví dụ tên thường gặp (tham khảo) |
|-------------|---------|----------------------------------|
| `{{sheets_values_read}}` | Đọc **chỉ values** — **không đủ** cho REQ có màu/gạch | `sheets_read_range`, `values.get` |
| `{{sheets_style_detect}}` | Phát hiện strikethrough / màu chữ / non-default format | `sheets_detect_text_style` |
| `{{sheets_format_read}}` | Fallback đọc values + format | `sheets_read_range_with_format`, `textFormatRuns` (Sheets API) |
| `{{sheets_mcp_server}}` | MCP server cung cấp tool trên | vd `google-sheets-extended` — **hỏi user / đọc config local** nếu khác |

**Tham số gợi ý** cho `{{sheets_style_detect}}`: `only_non_default: true` trên range REQ (và cột Update nếu có); có thể thêm filter strikethrough / red text khi tool hỗ trợ.

> Không commit tên server MCP hay spreadsheet ID thật vào skill. Ghi tool thực tế đã dùng trong báo cáo phiên làm việc.

## Quy trình

1. **KHÔNG chỉ gọi** `{{sheets_values_read}}` — mất màu và strikethrough → dễ coi đoạn đã hủy vẫn còn hiệu lực, hoặc bỏ sót đoạn vừa update.
2. Gọi **`{{sheets_style_detect}}`** (hoặc fallback `{{sheets_format_read}}`) trên range REQ trước khi phân tích.
3. Phân loại **trước** khi phân tích logic / đối chiếu Viewpoint (convention mặc định — đổi tại [config.md](config.md) mục 1 nếu dự án/khách dùng khác):

| Tín hiệu format | Cách hiểu | Xử lý |
|-----------------|-----------|--------|
| **Strikethrough** | Đã hủy / không còn hiệu lực | **Không** dùng làm expected, IPO, hay baseline Viewpoint |
| **Text màu ≠ đen** (thường xanh `#0000ff` hoặc đỏ) | Phần **UPDATE** / ưu tiên đối chiếu | Ưu tiên so với Viewpoint; ghi vào báo cáo |
| Chỉ đen, không gạch | Text đang sống (baseline) | Dùng bình thường |

4. Trong báo cáo study / review VP / delta: liệt kê ngắn **「Đoạn gạch bỏ」** và **「Đoạn màu (update)」** **trước** Issue list / IPO. Với mode `delta`, đoạn màu là ranh giới khoanh vùng re-check (xem SKILL.md §3.3; report-templates mục F).
5. Convention khác team/dự án khác → sửa tại **[config.md](config.md) mục 1** (một chỗ duy nhất), không sửa bảng trên.
