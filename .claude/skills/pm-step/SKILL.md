---
name: pm-step
description: Làm một step của playbook cho một việc đang làm – đọc guide, lấy dữ liệu theo Source Config, điền template, viết kết luận, tự chấm eval có bằng chứng và cập nhật checklist. Dùng khi PO nói "làm step X", "viết problem statement", "làm PRD", "test plan"…
---

# pm-step

Input: step (id như `3.1`, `AI-2` hoặc tên như "Problem Definition") và thư mục việc `work/...` (nếu không nói, dùng thư mục việc sửa gần nhất và xác nhận với PO).

1. Tìm file hướng dẫn trong `playbook/` (xem `playbook/README.md`; step `AI-*` nằm ở `playbook/ai/` – đọc thêm `playbook/ai/README.md` và dùng **bảng tra cứu** đúng cột loại AI của việc: Ranking / Prediction / Generation / Agent). Đọc toàn bộ: Câu hỏi cần chốt, Template, Guide, Eval, Agent mode, Human gate.
2. Đọc `work/.../README.md` để hiểu bối cảnh và các output step trước đó trong cùng thư mục.
3. Lấy input theo mục "Input (đọc từ SoT)": tra vị trí trong `operation/source-config.md`. Đọc được thì đọc; chưa có link / không truy cập được → liệt kê dữ liệu còn thiếu và hỏi PO một lần, gộp các câu hỏi.
4. Làm theo từng bước mục B (Guide). Tránh các lỗi trong "Lỗi hay gặp".
5. Ghi output vào `work/.../<id>-<slug>.md` (step `AI-*` ghi vào `work/.../ai/`) theo **Khung output** trong file playbook (xem mẫu ở `work/_example/`):
   - `## Kết luận` ở đầu (1–3 câu, đúng format, có số).
   - `## Template` – mỗi trường 1 heading (trường dạng danh sách thì là bảng); mỗi giá trị kèm nguồn; thiếu thì `N/A – cần <data> từ <nguồn>`.
   - `## Eval (tự chấm)` – bảng tiêu chí, điểm 1–5, bằng chứng 1 dòng; điểm TB, điểm thấp nhất, PASS / CHƯA ĐẠT.
   - `## Việc cần PO quyết` – các điểm thuộc Human gate.
6. Nếu có tiêu chí < 3: sửa phần liên quan, chấm lại (tối đa 2 vòng). Vẫn < 3 → dừng và nói rõ thiếu gì.
7. Cập nhật dòng tương ứng trong bảng checklist `work/.../README.md`: cột Trạng thái `[~]` nếu còn chờ PO / dữ liệu, `[x]` nếu PASS và không còn human gate mở; cột Eval ghi `PASS <điểm TB> → [output](<file>)`.
8. Trả lời PO: kết luận, điểm eval, việc cần PO quyết, step tiếp theo. Nếu PO là người mới, giải thích ngắn thuật ngữ theo `playbook/GLOSSARY.md`.

Không bịa số. Không tự quyết ở human gate. Không gửi gì ra ngoài.
