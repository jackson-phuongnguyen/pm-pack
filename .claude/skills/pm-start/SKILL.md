---
name: pm-start
description: Bắt đầu một việc sản phẩm mới – phân loại vào đúng tầng / template (Strategy, Bug, Small Improvement, New Feature, hoặc Operation loop) và tạo thư mục việc kèm checklist. Dùng khi PO mô tả một yêu cầu, ý tưởng, bug hay sáng kiến mới.
---

# pm-start

Input: mô tả việc của PO (có thể kèm link, ticket, số liệu).

1. Đọc `CLAUDE.md` mục "Chọn đúng chỗ". Trả lời lần lượt 6 câu hỏi với mô tả của PO, dừng ở câu "Có" đầu tiên. Nếu chưa đủ thông tin để trả lời một câu, hỏi PO đúng câu đó (tối đa 2 câu hỏi).
2. Nếu kết quả là **Incident** hoặc **Operation loop** → không tạo thư mục việc; hướng dẫn PO dùng `/pm-loop` với loop tương ứng và dừng.
3. Hỏi (nếu chưa rõ): việc có đụng tiền / dữ liệu cá nhân / khuyến mãi không?
4. Tạo thư mục `work/YYYY-MM-DD-<slug>/` (ngày hôm nay, slug ngắn không dấu từ tên việc).
5. Copy `templates/<loại>.md` thành `work/.../README.md`. Điền bảng thông tin: Tên việc, PO, Ngày bắt đầu, Đụng tiền/dữ liệu/khuyến mãi. Nếu = Không, đánh `[-]` cho dòng ⚠️ Risk & Compliance và ghi lý do.
6. Ghi đoạn "Bối cảnh" ngắn (≤ 5 dòng) ngay dưới bảng thông tin: mô tả của PO + nguồn đi kèm.
7. Trả lời PO: loại việc + lý do phân loại (1 câu), đường dẫn thư mục, step đầu tiên cần làm và lệnh gợi ý `/pm-step <id> work/...`.

Không bắt đầu làm step nào khi PO chưa xác nhận phân loại.
