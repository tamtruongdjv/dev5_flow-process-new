# Ví dụ rút gọn — 1 REQ Dev（self-contained trong skill）

> **Chỉ tham khảo format.** Không copy nội dung vào ticket thật. Rút từ pattern đã chốt (header MH bold riêng; Hiện tại / Update; phạm vi bệnh viện; không chấm cuối cụm).

## 1. Requirements（1 hàng mẫu）

<table style="width:100%; border-collapse:collapse">
<thead>
<tr>
<th>ID</th><th>内容/Description</th><th>優先度</th><th>Status</th><th>備考</th><th>記入日</th>
</tr>
</thead>
<tbody>
<tr>
<td style="vertical-align:middle">1</td>
<td style="vertical-align:middle"><strong>AT0073 帳票作成 (tạo report)</strong><br><br><strong>Hiện tại:</strong><br>• MH chưa có option <code>出力単位</code> (đơn vị export) khi chọn loại report 休暇簿 (Dayoff Report)<br>• Export nhiều user: mỗi user 1 file Excel, gộp ZIP nếu chọn nhiều user<br><br><strong>Update:</strong><br>• Hiển thị <code>出力単位</code> khi chọn 休暇簿 — vị trí/style tương tự Work Report（Excel）đã release<br>• 2 option:<br>&nbsp;&nbsp;• <code>ユーザーごとに1ファイル</code>: mặc định, mỗi user 1 Excel, gộp ZIP như hiện tại<br>&nbsp;&nbsp;• <code>1ファイルにまとめる</code>: 1 Excel, mỗi sheet = 1 user<br>• [Tên file = Năm_tên bệnh viện_休暇簿_thời điểm tạo]<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td style="vertical-align:middle">High</td>
<td style="vertical-align:middle">In Progress</td>
<td style="vertical-align:middle">Chờ Q chia sheet</td>
<td style="vertical-align:middle">2026-08-21</td>
</tr>
</tbody>
</table>

**Nhắc nhanh:** tiêu đề MH **in đậm** ở đầu ô; phần bullet bên dưới **không** in đậm toàn bộ; `Hiện tại:` / `Update:` in đậm nhãn.
