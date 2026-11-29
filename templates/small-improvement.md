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

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do).

## Checklist

1. [ ] **Problem Definition** — Problem statement rút gọn (2–3 dòng) + metric baseline
   - Done khi: [Segment] gặp vấn đề [X] khi [tình huống], dẫn tới [hậu quả]; ảnh hưởng [n] user/tháng, đo bằng [metric = baseline].
   - Hướng dẫn: [`playbook/3-problem-solution/3.1-problem-definition.md`](../playbook/3-problem-solution/3.1-problem-definition.md) · Output: `3.1-problem-definition.md` · Eval: ___

2. [ ] **Solution Design** — Design thay đổi: flow, trạng thái lỗi, tracking
   - Done khi: Design đã review với Eng
   - Hướng dẫn: [`playbook/3-problem-solution/3.4-solution-design.md`](../playbook/3-problem-solution/3.4-solution-design.md) · Output: `3.4-solution-design.md` · Eval: ___

3. [ ] **PRD** — PRD rút gọn: AC + metric + non-goals
   - Done khi: AC kiểm được, Eng đồng ý
   - Hướng dẫn: [`playbook/3-problem-solution/3.6-prd.md`](../playbook/3-problem-solution/3.6-prd.md) · Output: `3.6-prd.md` · Eval: ___

4. [ ] **Experiment Design (A/B)** _(tuỳ chọn)_ — Nếu cần chứng minh impact: thiết kế A/B
   - Done khi: Test [A vs B] trên [đối tượng], metric chính [x], MDE [y%], cần [n] user/nhóm, chạy [d] ngày. Thắng khi [điều kiện].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.4-experiment-design-a-b.md`](../playbook/4-testing-experiment/4.4-experiment-design-a-b.md) · Output: `4.4-experiment-design-a-b.md` · Eval: ___

5. [ ] **Risk & Compliance Review** ⚠️ _bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi_ — Đụng tiền / dữ liệu / khuyến mãi: review Risk
   - Done khi: Đã review với [Risk, Legal, Security]: [n] rủi ro, [m] đã xử lý, [k] chấp nhận có điều kiện. Sign-off: [có/chưa].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.5-risk-compliance-review.md`](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) · Output: `4.5-risk-compliance-review.md` · Eval: ___

6. [ ] **QA & UAT** — QA & nghiệm thu
   - Done khi: [x/y] test case pass; P0 [100%]; bug mở: Sev1 [0], Sev2 [n]. UAT [pass/fail] bởi [ai]. → [Đạt / Chưa đạt].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.2-qa-uat.md`](../playbook/4-testing-experiment/4.2-qa-uat.md) · Output: `4.2-qa-uat.md` · Eval: ___

7. [ ] **Rollout Strategy** _(tuỳ chọn)_ — Nếu ảnh hưởng nhiều user: rollout theo %
   - Done khi: Rollout [1% → 10% → 50% → 100%], mỗi bước tối thiểu [x ngày]. Dừng nếu [điều kiện]. Hiện ở [bước].
   - Hướng dẫn: [`playbook/5-gtm-growth/5.3-rollout-strategy.md`](../playbook/5-gtm-growth/5.3-rollout-strategy.md) · Output: `5.3-rollout-strategy.md` · Eval: ___

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).