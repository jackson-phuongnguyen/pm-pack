---
name: pm-review
description: Chấm output của một step như reviewer độc lập theo rubric 1–5 trong playbook, chỉ ra bằng chứng và việc cần sửa để PASS. Dùng khi PO hoặc lead nói "review", "chấm", "check giúp" một file output trong work/.
---

# pm-review

Input: đường dẫn file output (vd `work/2026-12-01-lo-trinh-hoc/3.6-prd.md`).

1. Xác định step từ tên file; đọc file playbook tương ứng (mục C – Eval và "Lỗi hay gặp").
2. Đọc output **như người chưa từng thấy nó**: bỏ qua phần tự chấm, tự kiểm từng tiêu chí theo cột "kiểm".
3. Kiểm tra nguồn: con số nào không có nguồn hoặc nguồn không khớp → trừ điểm tiêu chí liên quan.
4. Chấm từng tiêu chí 1–5 + 1 dòng bằng chứng (trích chỗ cụ thể trong output). So với điểm tự chấm, nêu chỗ chênh ≥ 2 điểm.
5. Kết quả: điểm TB, điểm thấp nhất, PASS / CHƯA ĐẠT (PASS = TB ≥ 3.5 và không tiêu chí nào < 3).
6. Liệt kê tối đa 5 việc cần sửa, xếp theo tác động lên điểm; mỗi việc nói rõ sửa gì, ở đâu.
7. Ghi kết quả vào cuối file output dưới mục `## Review (reviewer)` (ngày, người yêu cầu, bảng điểm, việc cần sửa) và điền cột Eval trong checklist của việc.

Chấm thẳng thắn: không cho 5 khi thiếu bằng chứng định lượng, không nâng điểm vì output dài.
