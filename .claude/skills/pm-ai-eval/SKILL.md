---
name: pm-ai-eval
description: Chạy cổng offline AI-3 cho một việc có AI – so phiên bản mới với baseline trên cùng eval set, đọc theo slice và theo khâu, kiểm ca khó, kết luận ĐẠT / CHƯA ĐẠT theo ngưỡng AI-1 và ghi Eval Log. Dùng khi PO / DS nói "chạy eval", "check model mới", "cổng offline", "so prompt mới với bản cũ", hoặc trước A/B / release có đổi model, prompt, tool, dữ liệu.
---

# pm-ai-eval

Input: thư mục việc `work/...` (có `ai/`), phiên bản cần thử (model / prompt / tool / index), và kết quả chạy eval (file, link notebook, hoặc số do DS cung cấp).

1. Đọc `playbook/ai/README.md` và `playbook/ai/ai-3-baseline-offline-eval-gate.md`.
2. Đọc trong `work/.../ai/`: ngưỡng "đủ tốt" ở output AI-1, eval set version và slice ở AI-2, metric theo khâu ở AI-S. Thiếu AI-1 hoặc AI-2 → dừng, nói rõ cần làm trước (không có ngưỡng thì không có cổng).
3. Lấy kết quả eval:
   - Nếu PO / DS đưa file kết quả hoặc script chạy được trong repo → đọc / chạy, ghi rõ lệnh đã chạy.
   - Nếu chỉ có số → dùng đúng số được cung cấp, ghi nguồn (người, ngày, link). **Không tự tạo số.**
4. Kiểm so sánh công bằng: baseline và bản mới phải cùng eval set version; khác version → báo, không kết luận.
5. Điền output `work/.../ai/ai-3-<phiên-bản>.md` theo Khung output của AI-3: metric chính vs baseline, metric theo khâu, slice tệ nhất, ca khó pass / tổng, latency / chi phí so ngân sách AI-S, kết luận cổng.
6. Kết luận theo ngưỡng AI-1: **ĐẠT** chỉ khi đạt ngưỡng chính, không slice nào xấu đi quá ngưỡng, ca khó đều pass. Chưa đạt → chỉ ra khâu nghi gây lỗi (theo AI-S) và đề xuất bước tiếp.
7. Thêm 1 dòng vào Eval Log: bảng trong `work/.../ai/README.md` (và `templates`-style xlsx nếu team dùng sheet: tab `Eval Log` của AI Companion – dùng Python + openpyxl, thêm vào cuối).
8. Cập nhật dòng AI-3 trong checklist `work/.../ai/README.md` và dòng 🤖 AI-3 trong `work/.../README.md`.
9. Trả lời: ĐẠT / CHƯA ĐẠT, 3 số quan trọng nhất, slice / khâu cần chú ý, việc cần PO / DS quyết (cho A/B hay không là **human gate**).
