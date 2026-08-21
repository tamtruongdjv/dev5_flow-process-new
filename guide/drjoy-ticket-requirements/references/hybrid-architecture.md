# Phase 0 — Kiến trúc hybrid: REQ `.md` + Q&A Google Sheet

Cập nhật: 2026-07-27 (chốt theo phản hồi BA)

## 1. Vì sao tách

| Artifact | Người đọc | Nơi lưu |
| -------- | --------- | ------- |
| REQ | Dev / TE / BA VN | **`docs/tickets/{id}/*.md`** |
| Q&A | BA + JP | **Investigation trên Redmine** |

## 2. Hai mode (trigger thủ công)

| Mode | Lệnh | Output |
| ---- | ---- | ------ |
| **A** | Phân tích ticket #… | `requirements.md`（repo）+ **sync tab `1.REQ`** + **Q&A ghi Investigation Sheet** + `qa-proposed.md` backup |
| **B** | Áp dụng Q&A #… | Update `requirements.md` + **sync `1.REQ`**; xử lý **Rejected** |

## 3. Profile + flags

Cursor tự chọn S/M/L + flags — **không** hỏi BA.  
Sheet/file phụ `1a. Short English Name` tự thêm khi design cần.

## 4. Investigation & blank template

- **Có link Investigation:** làm việc trên file đó.
  - `1.REQ`: **sync bảng REQ** Mode A/B Dev — master = `requirements.md` trong repo（`investigation-req-sync.md`）.
  - Q&A: Mode A **bắt buộc ghi `2b`** lên Sheet（`investigation-qa-sync.md`）.
  - Tab: `2b.Q&A (JP⇄VN)` hoặc `2.Q&A`; chưa có → tạo tab `2b`.
  - Sheet phụ `1a…`: tự thêm khi cần.
- Lâu dài team đổi template sẵn 2 Q&A — skill vẫn hỗ trợ file cũ (nhánh tự tạo).
- **Chưa có Investigation:** vẫn gen `requirements.md`; **báo** thiếu Sheet Q&A.

## 5. Q&A

- Đề xuất trong **cột câu hỏi**.
- Mode B: **Resolved/Done** → update REQ; **Rejected** → bỏ xử lý; answer mơ hồ → cảnh báo, không update REQ.

## 6. REQ `.md` vs cột Sheet Update

### Trong `requirements.md`（ô Description）

- **Luôn** có nhãn **`Hiện tại:`** + **`Update:`**（bullet thay đổi cho Dev）— kể cả Mode A lần đầu.
- Status: In Progress / **Approved (tự khi đủ)** / Rejected / Deferred (không Draft).
- Bullet: `•` + lùi cấp.

### Trên Sheet tab `1.REQ`（cột riêng — khác nhãn trong Description）

| Giai đoạn | Cột Sheet `Update yyyy/mm/dd` |
| --------- | ------------------------------ |
| **Mode A** lần đầu chốt | **Không có** — chỉ ID / Description / Priority / Status / Notes / 記入日 |
| **Mode B** sau Q&A đổi REQ | **Thêm** cột `Update yyyy/mm/dd`; REQ không đổi → `Giữ nguyên`; REQ đổi → gạch cũ + mới **màu xanh** |

Chi tiết: [`investigation-req-sync.md`](investigation-req-sync.md) §「Vòng đời cột Update」.

## 7. Scope

Chỉ REQ + Q&A. Không DoD / DEV / Test.

## 8. Nguồn sự thật

| Nội dung | SoT |
| -------- | --- |
| REQ | `.md` |
| Hỏi–đáp | Sheet `2a`/`2b` |
| Sau Mode B | `.md` phản ánh answer |

Chi tiết: `SUMMARY.md`, `requirements-template.md`, `qa-template.md`, `writing-rules.md`.
