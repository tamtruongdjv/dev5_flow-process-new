# Ví dụ rút gọn — Q&A JP（tab `2b` / bảng trong `qa-proposed.md`）

> **Chỉ tham khảo format.** Câu JP desu/masu; mỗi câu một dòng; không chèn tiếng Anh mô tả khái niệm vào câu JP; mã MH (`AT`/`AP`) được phép.

## Câu hỏi VN + JP（2 câu mẫu）

| # | 画面ID | 優先度 | 質問_VN | 質問_JP |
| - | ------ | ------ | ------- | ------- |
| 1 | AT0073 | **High** | Khi chọn gộp 1 file, 1 user có nhiều sheet theo lịch sử/group thì tách sheet theo hướng nào? | 「1ファイルにまとめる」選択時、1ユーザーが所属履歴・休暇グループにより複数シートに分かれる場合の分割方針を教えてください。<br>案A：履歴・グループごとにシートを分ける。<br>案B：ユーザーごとに1シートにまとめる。 |
| 2 | AT0073 | Normal | Format tên file khi gộp 1 file: giữ cùng dạng 休暇簿 đang dùng khi mỗi user 1 file có đúng không? | 「1ファイルにまとめる」選択時のファイル名は、現在1ユーザー1ファイルで出力している休暇簿と同じ形式（西暦年_事業所名_休暇簿_作成時刻）でよいですか。 |

**Nhắc nhanh:** Priority High → sau khi ghi Sheet chạy `color_qa_priority.py`; validate trước: `validate_qa.py`.
