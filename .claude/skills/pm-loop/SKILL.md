---
name: pm-loop
description: Chạy một loop vận hành của tầng Operation (Incident, Daily Pulse, Weekly Review, Release Follow-up, Business Review) theo prompt có sẵn, ghi 1 dòng vào Operation Log và soạn tin informed. Dùng khi PO nói "chạy daily pulse", "weekly review tuần này", "follow-up release X", có incident…
---

# pm-loop

Input: tên loop (và với Release Follow-up: tên release + mốc T0 / T+2w / T+6w).

1. Mở `operation/README.md`, tìm loop; đọc prompt trong `operation/prompts/<n>-<loop>.md` và làm đúng theo prompt đó.
2. Lấy dữ liệu theo `operation/source-config.md`. Source chưa cấu hình (thiếu Link / Cách kết nối) → liệt kê và hỏi PO, hoặc ghi `N/A – thiếu <source>` nếu PO đồng ý chạy với dữ liệu hiện có.
3. Ghi 1 dòng mới vào cuối tab của loop trong `operation/operation-log.xlsx` (dùng Python + openpyxl, giữ nguyên định dạng; cột "Ngày cập nhật" = hôm nay, "Chạy bởi" = Agent; để trống cột "Owner xử lý / quyết định"). Nếu dòng 2 vẫn là dòng ví dụ in nghiêng, xoá nó trước khi ghi.
4. Soạn bản tóm tắt ≤ 8 dòng cho Informed people / channel của loop. **Không tự gửi** – đưa bản nháp cho PO, trừ khi PO đã cấu hình và cho phép gửi tự động.
5. Escalate: nếu chạm điều kiện escalate, nói rõ ở dòng đầu câu trả lời và đánh "Escalate? = Có".
6. Dừng ở Human gate của loop; liệt kê quyết định owner cần đưa ra.

Muốn chạy định kỳ: dùng prompt trong `operation/prompts/` để tạo scheduled task (Claude) hoặc cron; mỗi lần chạy vẫn tuân thủ các bước trên.
