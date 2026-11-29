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
| Có dùng AI / ML không? (Ranking, Prediction, Generation, Agent) | Có / Không |
| AI Companion (nếu có AI) | `ai/README.md` trong thư mục việc |

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do). Mới làm lần đầu? Xem việc mẫu đã điền đầy đủ: [`work/_example/`](../work/_example/README.md).

## Checklist

| # | Trạng thái | Step | Việc cần làm | Làm cùng | Timebox | Hướng dẫn | Eval |
|---|---|---|---|---|---|---|---|
| 1 | [ ] | **Problem Definition** | Problem statement rút gọn (2–3 dòng) + metric baseline | Data, CS | 1–2 ngày | [3.1](../playbook/3-problem-solution/3.1-problem-definition.md) |  |
| 2 | [ ] | **AI-1 · AI Objective & Quality Metric** 🤖 nếu dùng AI _(tuỳ chọn)_ → `ai-companion` | Xác nhận định nghĩa 'tốt', metric & ngưỡng không đổi (đổi thì làm lại AI-1) | PO + DS | 2–3 ngày | [AI-1](../playbook/ai/ai-1-ai-objective-quality-metric.md) |  |
| 3 | [ ] | **Solution Design** | Design thay đổi: flow, trạng thái lỗi, tracking | Design, Eng | 1–2 tuần | [3.4](../playbook/3-problem-solution/3.4-solution-design.md) |  |
| 4 | [ ] | **AI-S · AI System Design** 🤖 nếu dùng AI _(tuỳ chọn)_ → `ai-companion` | Cập nhật khâu bị đổi trong thiết kế hệ thống AI | ML / AI Eng, DS | 1 tuần | [AI-S](../playbook/ai/ai-s-ai-system-design.md) |  |
| 5 | [ ] | **Risk & Compliance Review** ⚠️ bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi | Đụng tiền / dữ liệu / khuyến mãi: báo Risk ngay khi có design | Risk, Legal, Security | 3–5 ngày (cần chừa sớm) | [4.5](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) |  |
| 6 | [ ] | **PRD** | PRD rút gọn: AC + metric + non-goals | Eng, Design, QA | 2–3 ngày | [3.6](../playbook/3-problem-solution/3.6-prd.md) |  |
| 7 | [ ] | **AI-2 · Eval Set & Judging** 🤖 bắt buộc nếu dùng AI → `ai-companion` | Bổ sung ca vào eval set cho phần thay đổi | DS, Data Eng | 1–2 tuần | [AI-2](../playbook/ai/ai-2-eval-set-judging.md) |  |
| 8 | [ ] | **AI-3 · Baseline & Offline Eval Gate** 🤖 bắt buộc nếu dùng AI → `ai-companion` | Cổng offline: không regression so với bản đang chạy – phải ĐẠT trước A/B / release | DS, ML Eng | 2–5 ngày / lần | [AI-3](../playbook/ai/ai-3-baseline-offline-eval-gate.md) |  |
| 9 | [ ] | **Experiment Design (A/B)** _(tuỳ chọn)_ | Nếu cần chứng minh impact: thiết kế A/B | Data | 1–2 ngày | [4.4](../playbook/4-testing-experiment/4.4-experiment-design-a-b.md) |  |
| 10 | [ ] | **QA & UAT** | QA & nghiệm thu | QA | Theo test plan | [4.2](../playbook/4-testing-experiment/4.2-qa-uat.md) |  |
| 11 | [ ] | **AI-4 · AI Risk & Safe Launch** 🤖 nếu dùng AI _(tuỳ chọn)_ → `ai-companion` | Nếu đụng memory, context lấy từ nguồn ngoài, hoặc tool có quyền ghi: rủi ro AI + kill switch | ML Eng, Risk, Security | 3–5 ngày | [AI-4](../playbook/ai/ai-4-ai-risk-safe-launch.md) |  |
| 12 | [ ] | **Rollout Strategy** _(tuỳ chọn)_ | Nếu ảnh hưởng nhiều user: rollout theo % | Eng | 1 ngày | [5.3](../playbook/5-gtm-growth/5.3-rollout-strategy.md) |  |

Output mỗi step: `<id>-<tên>.md` trong thư mục việc – dùng **Khung output** ở cuối mục A của file hướng dẫn. Tiêu chí "xong" nằm ở mục C (Eval) của từng step.

Dòng 🤖 là **cổng AI**: làm trong AI Companion (`templates/ai-companion.md`, output lưu ở `ai/` của thư mục việc). Không dùng AI → đánh `[-]` các dòng 🤖.

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).