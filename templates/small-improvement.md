# Development · Small Improvement – Checklist

- **Dùng khi:** Thay đổi làm khác hành vi user, mất ≤ 1 sprint.
- **Timeline:** 1–2 sprint
- **Xong khi:** Cải tiến đã release, có cách đo impact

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
| 1 | [ ] | **Problem Definition** | Problem statement rút gọn (2–3 dòng) + metric baseline | Data, CS | 1–2 ngày | [3.1](../playbook/3-problem-solution/3.1-problem-definition.md) |  |
| 2 | [ ] | **Solution Design** | Design thay đổi: flow, trạng thái lỗi, tracking | Design, Eng | 1–2 tuần | [3.4](../playbook/3-problem-solution/3.4-solution-design.md) |  |
| 3 | [ ] | **Risk & Compliance Review** ⚠️ bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi | Đụng tiền / dữ liệu / khuyến mãi: báo Risk ngay khi có design | Risk, Legal, Security | 3–5 ngày (cần chừa sớm) | [4.5](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) |  |
| 4 | [ ] | **PRD** | PRD rút gọn: AC + metric + non-goals | Eng, Design, QA | 2–3 ngày | [3.6](../playbook/3-problem-solution/3.6-prd.md) |  |
| 5 | [ ] | **Experiment Design (A/B)** _(tuỳ chọn)_ | Nếu cần chứng minh impact: thiết kế A/B | Data | 1–2 ngày | [4.4](../playbook/4-testing-experiment/4.4-experiment-design-a-b.md) |  |
| 6 | [ ] | **QA & UAT** | QA & nghiệm thu | QA | Theo test plan | [4.2](../playbook/4-testing-experiment/4.2-qa-uat.md) |  |
| 7 | [ ] | **Rollout Strategy** _(tuỳ chọn)_ | Nếu ảnh hưởng nhiều user: rollout theo % | Eng | 1 ngày | [5.3](../playbook/5-gtm-growth/5.3-rollout-strategy.md) |  |

Output mỗi step: `<id>-<tên>.md` trong thư mục việc – dùng **Khung output** ở cuối mục A của file hướng dẫn. Tiêu chí "xong" nằm ở mục C (Eval) của từng step.

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).