# Development · Bug – Checklist

- **Dùng khi:** Có thứ đang chạy sai so với spec (không ở mức sự cố).
- **Timeline:** Vài giờ – vài ngày
- **Xong khi:** Bản sửa đã release, QA xác nhận

| Thông tin | |
|---|---|
| Tên việc | |
| PO | |
| Ngày bắt đầu | |
| Đụng tiền / dữ liệu cá nhân / khuyến mãi? | Có / Không |

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do).

## Checklist

1. [ ] **Problem Definition** — Viết bug report: bước tái hiện, kỳ vọng vs thực tế, severity, số user bị ảnh hưởng
   - Done khi: Eng tái hiện được, severity đã chốt
   - Hướng dẫn: [`playbook/3-problem-solution/3.1-problem-definition.md`](../playbook/3-problem-solution/3.1-problem-definition.md) · Output: `3.1-problem-definition.md` · Eval: ___

2. [ ] **QA & UAT** — QA xác nhận đã sửa + regression phần liên quan
   - Done khi: Test pass, không phát sinh lỗi mới
   - Hướng dẫn: [`playbook/4-testing-experiment/4.2-qa-uat.md`](../playbook/4-testing-experiment/4.2-qa-uat.md) · Output: `4.2-qa-uat.md` · Eval: ___

3. [ ] **Risk & Compliance Review** ⚠️ _bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi_ — Bug liên quan tiền / dữ liệu: báo Risk
   - Done khi: Risk xác nhận
   - Hướng dẫn: [`playbook/4-testing-experiment/4.5-risk-compliance-review.md`](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) · Output: `4.5-risk-compliance-review.md` · Eval: ___

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).