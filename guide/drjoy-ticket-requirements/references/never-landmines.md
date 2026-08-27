# NEVER / landmine đầy đủ (Ticket REQ + Q&A)

> **SKILL.md** chỉ giữ NEVER **nóng**. Tra đủ tại đây khi Mode A/B / review.

| NEVER | WHY / Đúng là |
| ----- | ------------- |
| Gen khối `## BA-ONLY` trong `requirements.md` | Chốt BA 2026-08-21 — ghi chú BA → `meta.md` / `qa-proposed.md`; file REQ chỉ bảng §1 + Reference §2 |
| Tách cùng nội dung thành nhiều REQ theo layer UI / output / NFR | FC-01 — 1 tính năng = 1 REQ/màn (trừ ≥2 cụm độc lập) |
| Mirror blind Q&A/REQ ticket Released | FC-03 — gen từ DELTA + impact matrix, không copy số REQ |
| Find & replace hàng loạt trên `requirements.md` (Mode B) | FC-07 #273663 — guard `--allow-req` chặn; chỉ sửa REQ trong phạm vi Q |
| Sửa REQ ngoài `--allow-req` khi `--update-col` | Script exit 4, không ghi Sheet — xem `investigation-req-sync.md` §3.6 |
| Ghi file / sync trước Preview Gate OK | BA phải OK preview chat trước Write/sync |
| Sửa `requirements.md` mà không sync `1.REQ` cùng lượt | Dual-file master; `check_md_sheet_sync.py` so nội dung thật |
| Ghi thẳng Sheet bằng MCP `update_sheet_values` (Description) | Mất bold/format — dùng `sync_req_to_sheet.py` |
| Gen Q&A từ checklist cố định, không Decision audit DELTA | Thiếu câu High thật (FC-02); mỗi ticket DELTA → bộ Q khác |
| Hỏi format đã ngừng (PDF khi ticket chỉ Excel) | FC-05 — grep code xác nhận phạm vi ticket |
| Thiếu Q **tên file / tên sheet** khi export artifact mới | FC-05 — Dev kẹt nếu không chốt |
| Ghi「theo SRS」「§…」trong Description REQ / câu `2b` | Reader không cần meta — trace trong `qa-proposed.md` |
| Dùng "nhãn" (VN) | **text label** — `validate_qa.py` chặn |
| Dùng "sổ nghỉ" cho 休暇簿 | **Dayoff Report** — `terminology.md` |
| Kết luận "không Mobile" chỉ vì không thấy code native | Đọc `web-mobile-mapping.md` **trước** code-search (#269855) |
| Sửa `docs/specs/` ở Mode A/B không có lệnh BA | Case B cần lệnh rõ Merge/Update spec |
| Update REQ khi Q còn New / Doing / answer mơ hồ | Giữ nguyên — chỉ áp Resolved/Done rõ |
| Đụng mục「Hiện tại」khi Mode B | Chỉ sửa bullet Update / Notes liên quan Q |
| Thuật ngữ nội bộ skill trên Sheet (`Không hỏi`, `FC-…`) | BA Reader — chỉ nghiệp vụ |
| DoD / bước Test / chỉ dẫn Dev kỹ thuật trong Description | Out of scope skill |
