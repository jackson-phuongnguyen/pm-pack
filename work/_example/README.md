# Development · Small Improvement – Checklist

> **VIỆC MẪU** – điền đầy đủ để người mới xem "output đạt" trông như thế nào. Số liệu là giả định trong ví dụ app học ngoại ngữ.

- **Dùng khi:** Thay đổi làm khác hành vi user, mất ≤ 1 sprint.
- **Timeline:** 1–2 sprint
- **Xong khi:** Cải tiến đã release, có cách đo impact

| Thông tin | |
|---|---|
| Tên việc | Nút đổi giờ nhắc học ở màn Lộ trình |
| PO | Minh (PO Learning) |
| Ngày bắt đầu | 2026-12-01 |
| Đụng tiền / dữ liệu cá nhân / khuyến mãi? | Không – chỉ đổi giờ của lịch nhắc đã có, không thu thêm dữ liệu |

**Bối cảnh:** Weekly Review tuần 2026-W48: chủ đề feedback "không đổi được giờ nhắc" 230 lượt (+40% WoW). Usability test lộ trình trước đó: 3/5 user không tìm thấy nút đổi giờ (nằm trong Cài đặt > Thông báo).

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do).

| # | Trạng thái | Step | Việc cần làm | Làm cùng | Timebox | Hướng dẫn | Eval |
|---|---|---|---|---|---|---|---|
| 1 | [x] | **Problem Definition** | Problem statement rút gọn (2–3 dòng) + metric baseline | Data, CS | 1–2 ngày | [3.1](../../playbook/3-problem-solution/3.1-problem-definition.md) | PASS 4.0 → [output](3.1-problem-definition.md) |
| 2 | [x] | **Solution Design** | Design thay đổi: flow, trạng thái lỗi, tracking | Design, Eng | 1–2 tuần | [3.4](../../playbook/3-problem-solution/3.4-solution-design.md) | PASS 4.0 → [output](3.4-solution-design.md) |
| 3 | [-] | **Risk & Compliance Review** ⚠️ | Đụng tiền / dữ liệu / khuyến mãi: báo Risk | Risk, Legal, Security | 3–5 ngày | [4.5](../../playbook/4-testing-experiment/4.5-risk-compliance-review.md) | Bỏ qua: không đụng tiền / dữ liệu mới / khuyến mãi (copy thông báo giữ nguyên bản Legal đã duyệt) |
| 4 | [x] | **PRD** | PRD rút gọn: AC + metric + non-goals | Eng, Design, QA | 2–3 ngày | [3.6](../../playbook/3-problem-solution/3.6-prd.md) | PASS 4.25 → [output](3.6-prd.md) |
| 5 | [-] | **Experiment Design (A/B)** _(tuỳ chọn)_ | Nếu cần chứng minh impact: thiết kế A/B | Data | 1–2 ngày | [4.4](../../playbook/4-testing-experiment/4.4-experiment-design-a-b.md) | Bỏ qua: thay đổi nhỏ, đo trước/sau bằng số ticket + tỉ lệ đổi giờ (ghi trong PRD) |
| 6 | [x] | **QA & UAT** | QA & nghiệm thu | QA | Theo test plan | [4.2](../../playbook/4-testing-experiment/4.2-qa-uat.md) | PASS 4.0 → [output](4.2-qa-uat.md) |
| 7 | [-] | **Rollout Strategy** _(tuỳ chọn)_ | Nếu ảnh hưởng nhiều user: rollout theo % | Eng | 1 ngày | [5.3](../../playbook/5-gtm-growth/5.3-rollout-strategy.md) | Bỏ qua: chỉ thêm lối tắt tới tính năng đã có, release cùng bản 5.13 |

Sau release: loop **Release Follow-up** (tầng Operation) tự đo lại ticket "đổi giờ nhắc" ở T+2 tuần.
