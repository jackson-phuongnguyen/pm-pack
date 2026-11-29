# Development · New Feature – Checklist

- **Dùng khi:** Không phải Bug hay Small Improvement; hoặc 1 initiative đã được Strategy duyệt. Thường 1–3 tháng.
- **Timeline:** 1–3 tháng
- **Xong khi:** Tính năng đã launch theo kế hoạch rollout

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
| 1 | [ ] | **Problem Definition** | Vấn đề chính xác là gì, của ai, lớn cỡ nào? | Data, CS | 1–2 ngày | [3.1](../playbook/3-problem-solution/3.1-problem-definition.md) |  |
| 2 | [ ] | **User Research** | User đang trải qua vấn đề này như thế nào trong thực tế? | Design | 1–2 tuần | [3.2](../playbook/3-problem-solution/3.2-user-research.md) |  |
| 3 | [ ] | **Solution Options** | Có những hướng giải quyết nào, và trade-off của từng hướng là gì? | Design, Eng | 2–3 ngày | [3.3](../playbook/3-problem-solution/3.3-solution-options.md) |  |
| 4 | [ ] | **Risk & Compliance Review** ⚠️ bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi | Có rủi ro pháp lý, gian lận, bảo mật hay dữ liệu cá nhân nào chưa được xử lý? | Risk, Legal, Security | 3–5 ngày (cần chừa sớm) | [4.5](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) |  |
| 5 | [ ] | **Solution Design** | Giải pháp được chọn trông như thế nào với user? | Design, Eng | 1–2 tuần | [3.4](../playbook/3-problem-solution/3.4-solution-design.md) |  |
| 6 | [ ] | **Usability Test** _(tuỳ chọn)_ | User có tự hoàn thành được việc chính mà không cần hướng dẫn không? | Design | 3–5 ngày | [4.3](../playbook/4-testing-experiment/4.3-usability-test.md) |  |
| 7 | [ ] | **Feasibility Review** | Có build được không, tốn bao nhiêu, rủi ro kỹ thuật là gì? | Eng | 2–3 ngày | [3.5](../playbook/3-problem-solution/3.5-feasibility-review.md) |  |
| 8 | [ ] | **PRD** | Chính xác build cái gì, đo thành công thế nào, và đã được ai duyệt? | Eng, Design, QA | 2–3 ngày | [3.6](../playbook/3-problem-solution/3.6-prd.md) |  |
| 9 | [ ] | **Test Plan** | Test những gì, bằng cách nào, ai làm, khi nào xong? | QA, Eng | 1–2 ngày | [4.1](../playbook/4-testing-experiment/4.1-test-plan.md) |  |
| 10 | [ ] | **Experiment Design (A/B)** _(tuỳ chọn)_ | Làm sao chứng minh feature tạo ra impact thật? | Data | 1–2 ngày | [4.4](../playbook/4-testing-experiment/4.4-experiment-design-a-b.md) |  |
| 11 | [ ] | **QA & UAT** | Chất lượng đã đạt tiêu chí pass chưa? | QA | Theo test plan | [4.2](../playbook/4-testing-experiment/4.2-qa-uat.md) |  |
| 12 | [ ] | **Positioning & Messaging** | Nói gì với user để họ hiểu ngay giá trị và muốn dùng? | Marketing | 2–3 ngày | [5.1](../playbook/5-gtm-growth/5.1-positioning-messaging.md) |  |
| 13 | [ ] | **Launch Plan** | Ra mắt khi nào, qua kênh nào, ai làm gì? | Marketing, CS | 2–3 ngày | [5.2](../playbook/5-gtm-growth/5.2-launch-plan.md) |  |
| 14 | [ ] | **Internal Enablement** | CS, Ops và các team liên quan đã đủ hiểu để hỗ trợ user chưa? | CS, Ops | 2–3 ngày | [5.6](../playbook/5-gtm-growth/5.6-internal-enablement.md) |  |
| 15 | [ ] | **Release Readiness** | Mọi thứ đã sẵn sàng để release an toàn chưa? | Eng, QA, Risk | 1 ngày | [4.6](../playbook/4-testing-experiment/4.6-release-readiness.md) |  |
| 16 | [ ] | **Rollout Strategy** | Mở cho bao nhiêu % user, theo thứ tự nào, khi nào dừng? | Eng | 1 ngày | [5.3](../playbook/5-gtm-growth/5.3-rollout-strategy.md) |  |
| 17 | [ ] | **Activation & Onboarding** _(tuỳ chọn)_ | User mới có tới được giá trị cốt lõi (aha moment) không, và mất bao lâu? | Data, Design | 1 tuần | [5.4](../playbook/5-gtm-growth/5.4-activation-onboarding.md) |  |

Output mỗi step: `<id>-<tên>.md` trong thư mục việc – dùng **Khung output** ở cuối mục A của file hướng dẫn. Tiêu chí "xong" nằm ở mục C (Eval) của từng step.

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).