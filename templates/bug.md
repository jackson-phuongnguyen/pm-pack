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

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do). Mới làm lần đầu? Xem việc mẫu đã điền đầy đủ: [`work/_example/`](../work/_example/README.md).

## Checklist

| # | Trạng thái | Step | Việc cần làm | Làm cùng | Timebox | Hướng dẫn | Eval |
|---|---|---|---|---|---|---|---|
| 1 | [ ] | **Problem Definition** | Viết bug report: bước tái hiện, kỳ vọng vs thực tế, severity, số user bị ảnh hưởng | Data, CS | 1–2 ngày | [3.1](../playbook/3-problem-solution/3.1-problem-definition.md) |  |
| 2 | [ ] | **QA & UAT** | QA xác nhận đã sửa + regression phần liên quan | QA | Theo test plan | [4.2](../playbook/4-testing-experiment/4.2-qa-uat.md) |  |
| 3 | [ ] | **Risk & Compliance Review** ⚠️ bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi | Bug liên quan tiền / dữ liệu: báo Risk | Risk, Legal, Security | 3–5 ngày (cần chừa sớm) | [4.5](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) |  |

Output mỗi step: `<id>-<tên>.md` trong thư mục việc – dùng **Khung output** ở cuối mục A của file hướng dẫn. Tiêu chí "xong" nằm ở mục C (Eval) của từng step.

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).