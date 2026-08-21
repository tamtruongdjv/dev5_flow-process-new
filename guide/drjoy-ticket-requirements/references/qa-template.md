# Template — Q&A (Google Sheet Investigation)

## 1. Nơi ghi

| | |
| - | - |
| **Production** | Investigation **`2b`** / **`2.Q&A`** — **Mode A tự ghi Sheet**（[`investigation-qa-sync.md`](investigation-qa-sync.md)） |
| **Backup** | `docs/tickets/{id}/qa-proposed.md` — mirror để review / diff |
| **Pilot** | Ghi Sheet **và** `qa-proposed.md` trừ khi BA nói bỏ qua Sheet |

## 2. Ai đọc

| Ai | |
| -- | - |
| Khách JP | Chỉ **`2b`** |
| Team VN (Dev/TE) | REQ đã chốt — **không** cần đọc Q&A JP |
| `2a` | VN hỏi sau → BA trả; bí → `2b` |

## 3. Mode A — chỉ `2b` tiếng Nhật

1. Chỉ gen **`2b`**. Không gen `2a`.
2. **Không** tách `（質問）`/`（提案）`; **không** đầu câu 「（質問）」; **không** `→ REQ#`.
3. **desu/masu** thường; ngắn; non-tech.
4. **Trước khi ghi Sheet:** rà [`qa-coverage-checklist.md`](qa-coverage-checklist.md) — ticket mới **không** có Q&A cũ để tham chiếu; mục tiêu gen **đủ, chi tiết**.

### Ba kiểu câu hỏi

| Kiểu | Khi | Cách |
| ---- | --- | ---- |
| **1. Đề xuất sẵn** | Có hướng dễ làm / hợp lý / ít ảnh hưởng | Một câu đã mang đề xuất（「…でよいですか。」） |
| **2. Nhiều hướng** | Phân vân | Liệt kê đủ ①②…; **nên** ghi điểm cộng / trừ ngắn từng hướng |
| **3. Hỏi trực tiếp** | Không chốt, không đề xuất được | Hỏi thẳng cho khách trả lời được — **không** bịa hướng |

### Mẫu

**Kiểu 1:**  
`スライドではAT0029です。直す画面はAT0029でよいですか。`

**Kiểu 2:**  
`AとBのどちらがよいですか。①…（＋…／−…）②…（＋…／−…）`

**Kiểu 3:**  
`有効期間の日付も同じ形式にしますか。該当日・申請日・増減日だけにしますか。`

## 4. Cột

Giữ format team; toàn bộ nội dung hỏi nằm ở cột `質問_JP` (một khối văn).

## 5. Mode B / vòng đời

```text
Mode A → draft 2b → ghi Investigation（Status **New**）+ qa-proposed.md
JP回答 → Status **Resolved** / **Done** → Mode B → update requirements.md
Status **Rejected** → Mode B → bỏ phần xử lý tương ứng trong REQ
Status **New** / **Doing** → không update REQ
VN（Dev/TE）はREQのみ
VN後問 → 2a（thủ công / tab 2a nếu file tách）→ BA → 必要なら2b
```

**Requirements:** Mode A/B Dev — ghi `requirements.md` **và sync tab `1.REQ`** — [`investigation-req-sync.md`](investigation-req-sync.md).
