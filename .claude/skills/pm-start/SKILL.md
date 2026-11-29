---
name: pm-start
description: Bắt đầu một việc sản phẩm mới – phân loại vào đúng tầng / template (Strategy, Bug, Small Improvement, New Feature, hoặc Operation loop) và tạo thư mục việc kèm checklist. Dùng khi PO mô tả một yêu cầu, ý tưởng, bug hay sáng kiến mới.
---

# pm-start

Input: mô tả việc của PO (có thể kèm link, ticket, số liệu).

1. Đọc `CLAUDE.md` mục "Chọn đúng chỗ". Trả lời lần lượt 6 câu hỏi với mô tả của PO, dừng ở câu "Có" đầu tiên. Nếu chưa đủ thông tin để trả lời một câu, hỏi PO đúng câu đó (tối đa 2 câu hỏi).
2. Nếu kết quả là **Incident** hoặc **Operation loop** → không tạo thư mục việc; hướng dẫn PO dùng `/pm-loop` với loop tương ứng và dừng.
3. Hỏi (nếu chưa rõ), gộp trong 1 lượt:
   - Việc có đụng tiền / dữ liệu cá nhân / khuyến mãi không?
   - Có dùng AI / ML không? Nếu có: loại chính theo output cuối user nhận (Ranking / Prediction / Generation / Agent – xem `playbook/ai/README.md`) và mức tự chủ (Gợi ý – người quyết / Tự động 1 bước / Tự động nhiều bước). Nếu là lỗi AI: chất lượng **tụt so với lần đã ĐẠT cổng** (→ Bug) hay **chưa bao giờ đạt kỳ vọng** (→ Small Improvement / New Feature)?
4. Tạo thư mục `work/YYYY-MM-DD-<slug>/` (ngày hôm nay, slug ngắn không dấu từ tên việc).
5. Copy `templates/<loại>.md` thành `work/.../README.md`. Điền bảng thông tin: Tên việc, PO, Ngày bắt đầu, Đụng tiền/dữ liệu/khuyến mãi. Nếu = Không, đánh `[-]` cho dòng ⚠️ Risk & Compliance và ghi lý do.
6. Nếu có AI: tạo `work/.../ai/`, copy `templates/ai-companion.md` thành `work/.../ai/README.md`, điền Loại AI, Loại việc hiện tại, Mức tự chủ; ở mục **Checklist chi tiết** chỉ giữ dòng khớp Loại AI (hoặc "Tất cả"; "TỰ ĐỘNG" chỉ khi mức tự chủ khác "Gợi ý") và khớp Loại việc, xoá các dòng còn lại; ghi link `ai/README.md` vào dòng "AI Companion" của checklist chính. Nếu model đã có AI Companion ở việc khác → hỏi PO có dùng chung không (dùng chung thì ghi link, không tạo mới). Không có AI → đánh `[-]` các dòng 🤖.
7. Ghi đoạn "Bối cảnh" ngắn (≤ 5 dòng) ngay dưới bảng thông tin: mô tả của PO + nguồn đi kèm.
8. Trả lời PO: loại việc + lý do phân loại (1 câu), đường dẫn thư mục, step đầu tiên cần làm và lệnh gợi ý `/pm-step <id> work/...`.

Không bắt đầu làm step nào khi PO chưa xác nhận phân loại.
