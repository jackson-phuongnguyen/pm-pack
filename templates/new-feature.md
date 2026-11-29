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

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do).

## Checklist

1. [ ] **Problem Definition** — Vấn đề chính xác là gì, của ai, lớn cỡ nào?
   - Done khi: [Segment] gặp vấn đề [X] khi [tình huống], dẫn tới [hậu quả]; ảnh hưởng [n] user/tháng, đo bằng [metric = baseline].
   - Hướng dẫn: [`playbook/3-problem-solution/3.1-problem-definition.md`](../playbook/3-problem-solution/3.1-problem-definition.md) · Output: `3.1-problem-definition.md` · Eval: ___

2. [ ] **User Research** — User đang trải qua vấn đề này như thế nào trong thực tế?
   - Done khi: Từ [n] interview: [insight 1], [insight 2], [insight 3]. Job chính: 'Khi [..], tôi muốn [..], để [..]'.
   - Hướng dẫn: [`playbook/3-problem-solution/3.2-user-research.md`](../playbook/3-problem-solution/3.2-user-research.md) · Output: `3.2-user-research.md` · Eval: ___

3. [ ] **Solution Options** — Có những hướng giải quyết nào, và trade-off của từng hướng là gì?
   - Done khi: Chọn phương án [B] vì [lý do] (impact [x], effort [y], rủi ro [z]). Loại [A] vì [..], [C] vì [..].
   - Hướng dẫn: [`playbook/3-problem-solution/3.3-solution-options.md`](../playbook/3-problem-solution/3.3-solution-options.md) · Output: `3.3-solution-options.md` · Eval: ___

4. [ ] **Solution Design** — Giải pháp được chọn trông như thế nào với user?
   - Done khi: Flow chính gồm [n] bước, từ [điểm bắt đầu] tới [aha]. Edge case quan trọng: [..]. Design đã qua review với [Eng, Risk].
   - Hướng dẫn: [`playbook/3-problem-solution/3.4-solution-design.md`](../playbook/3-problem-solution/3.4-solution-design.md) · Output: `3.4-solution-design.md` · Eval: ___

5. [ ] **Feasibility Review** — Có build được không, tốn bao nhiêu, rủi ro kỹ thuật là gì?
   - Done khi: Khả thi [có / có điều kiện / không]. Effort [x tuần-người]. Rủi ro kỹ thuật chính: [..], phương án: [..].
   - Hướng dẫn: [`playbook/3-problem-solution/3.5-feasibility-review.md`](../playbook/3-problem-solution/3.5-feasibility-review.md) · Output: `3.5-feasibility-review.md` · Eval: ___

6. [ ] **PRD** — Chính xác build cái gì, đo thành công thế nào, và đã được ai duyệt?
   - Done khi: PRD [tên] đã sign-off bởi [Eng, Design, Risk, PO lead]; scope [n] user story; thành công khi [metric] từ [a] → [b].
   - Hướng dẫn: [`playbook/3-problem-solution/3.6-prd.md`](../playbook/3-problem-solution/3.6-prd.md) · Output: `3.6-prd.md` · Eval: ___

7. [ ] **Test Plan** — Test những gì, bằng cách nào, ai làm, khi nào xong?
   - Done khi: Test plan phủ [n] story / [m] test case, gồm [loại test]. Ưu tiên test [flow tiền / rủi ro cao]. Xong trước [ngày].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.1-test-plan.md`](../playbook/4-testing-experiment/4.1-test-plan.md) · Output: `4.1-test-plan.md` · Eval: ___

8. [ ] **Experiment Design (A/B)** _(tuỳ chọn)_ — Làm sao chứng minh feature tạo ra impact thật?
   - Done khi: Test [A vs B] trên [đối tượng], metric chính [x], MDE [y%], cần [n] user/nhóm, chạy [d] ngày. Thắng khi [điều kiện].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.4-experiment-design-a-b.md`](../playbook/4-testing-experiment/4.4-experiment-design-a-b.md) · Output: `4.4-experiment-design-a-b.md` · Eval: ___

9. [ ] **Risk & Compliance Review** ⚠️ _bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi_ — Có rủi ro pháp lý, gian lận, bảo mật hay dữ liệu cá nhân nào chưa được xử lý?
   - Done khi: Đã review với [Risk, Legal, Security]: [n] rủi ro, [m] đã xử lý, [k] chấp nhận có điều kiện. Sign-off: [có/chưa].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.5-risk-compliance-review.md`](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) · Output: `4.5-risk-compliance-review.md` · Eval: ___

10. [ ] **Usability Test** _(tuỳ chọn)_ — User có tự hoàn thành được việc chính mà không cần hướng dẫn không?
   - Done khi: [x/5] user hoàn thành task chính; vấn đề nghiêm trọng: [A] ([n/5] user gặp). Cần sửa trước release: [..].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.3-usability-test.md`](../playbook/4-testing-experiment/4.3-usability-test.md) · Output: `4.3-usability-test.md` · Eval: ___

11. [ ] **QA & UAT** — Chất lượng đã đạt tiêu chí pass chưa?
   - Done khi: [x/y] test case pass; P0 [100%]; bug mở: Sev1 [0], Sev2 [n]. UAT [pass/fail] bởi [ai]. → [Đạt / Chưa đạt].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.2-qa-uat.md`](../playbook/4-testing-experiment/4.2-qa-uat.md) · Output: `4.2-qa-uat.md` · Eval: ___

12. [ ] **Positioning & Messaging** — Nói gì với user để họ hiểu ngay giá trị và muốn dùng?
   - Done khi: Với [segment], [tính năng] là cách [giá trị chính] tốt hơn [giải pháp thay thế] nhờ [điểm khác biệt]. Message chính: '[..]'.
   - Hướng dẫn: [`playbook/5-gtm-growth/5.1-positioning-messaging.md`](../playbook/5-gtm-growth/5.1-positioning-messaging.md) · Output: `5.1-positioning-messaging.md` · Eval: ___

13. [ ] **Launch Plan** — Ra mắt khi nào, qua kênh nào, ai làm gì?
   - Done khi: Launch [ngày], kênh [A, B, C], mục tiêu [x user bật trong 30 ngày]. Owner từng hạng mục đã xác nhận.
   - Hướng dẫn: [`playbook/5-gtm-growth/5.2-launch-plan.md`](../playbook/5-gtm-growth/5.2-launch-plan.md) · Output: `5.2-launch-plan.md` · Eval: ___

14. [ ] **Internal Enablement** — CS, Ops và các team liên quan đã đủ hiểu để hỗ trợ user chưa?
   - Done khi: Đã training [n] người ([CS, Ops, Sales]); FAQ [x câu]; kênh escalate: [..]. Sẵn sàng: [có/chưa].
   - Hướng dẫn: [`playbook/5-gtm-growth/5.6-internal-enablement.md`](../playbook/5-gtm-growth/5.6-internal-enablement.md) · Output: `5.6-internal-enablement.md` · Eval: ___

15. [ ] **Release Readiness** — Mọi thứ đã sẵn sàng để release an toàn chưa?
   - Done khi: Checklist [x/y] pass. Rollout: [kế hoạch %]. Rollback: [cách]. Quyết định: [Go / Go có điều kiện / No-go].
   - Hướng dẫn: [`playbook/4-testing-experiment/4.6-release-readiness.md`](../playbook/4-testing-experiment/4.6-release-readiness.md) · Output: `4.6-release-readiness.md` · Eval: ___

16. [ ] **Rollout Strategy** — Mở cho bao nhiêu % user, theo thứ tự nào, khi nào dừng?
   - Done khi: Rollout [1% → 10% → 50% → 100%], mỗi bước tối thiểu [x ngày]. Dừng nếu [điều kiện]. Hiện ở [bước].
   - Hướng dẫn: [`playbook/5-gtm-growth/5.3-rollout-strategy.md`](../playbook/5-gtm-growth/5.3-rollout-strategy.md) · Output: `5.3-rollout-strategy.md` · Eval: ___

17. [ ] **Activation & Onboarding** _(tuỳ chọn)_ — User mới có tới được giá trị cốt lõi (aha moment) không, và mất bao lâu?
   - Done khi: Aha = [hành động] trong [thời gian]. Activation hiện [x%]; drop lớn nhất ở [bước] ([y%]). Thử [thay đổi] để tăng lên [z%].
   - Hướng dẫn: [`playbook/5-gtm-growth/5.4-activation-onboarding.md`](../playbook/5-gtm-growth/5.4-activation-onboarding.md) · Output: `5.4-activation-onboarding.md` · Eval: ___

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).