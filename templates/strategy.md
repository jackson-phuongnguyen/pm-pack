# Strategy · Strategy – Checklist

- **Dùng khi:** Đầu quý, hoặc khi thay đổi chiến lược / mở segment, mô hình kinh doanh, sản phẩm mới.
- **Timeline:** 2–4 tuần
- **Xong khi:** Strategy, OKR, roadmap được duyệt; mỗi initiative được giao cho 1 template New Feature

| Thông tin | |
|---|---|
| Tên việc | |
| PO | |
| Ngày bắt đầu | |
| Đụng tiền / dữ liệu cá nhân / khuyến mãi? | Có / Không |

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do).

## Checklist

1. [ ] **Audit Product-Market Fit** — Sản phẩm đã fit với user và thị trường chưa – ở segment nào?
   - Done khi: PMF [Mạnh / Có tín hiệu / Chưa] ở segment [X]: retention M3 = [a%] (curve [đi ngang/giảm]), Sean Ellis = [b%], NPS = [c]. Segment yếu nhất: [Y].
   - Hướng dẫn: [`playbook/1-assessment-discovery/1.1-audit-product-market-fit.md`](../playbook/1-assessment-discovery/1.1-audit-product-market-fit.md) · Output: `1.1-audit-product-market-fit.md` · Eval: ___

2. [ ] **Audit Product-Channel Fit** — Kênh phân phối nào đang thật sự hiệu quả với sản phẩm này?
   - Done khi: Kênh hiệu quả nhất: [A] (CAC [x], retention M1 [y%]). Kênh kém: [B] vì [lý do]. Nên [tăng/giảm/dừng] [kênh].
   - Hướng dẫn: [`playbook/1-assessment-discovery/1.2-audit-product-channel-fit.md`](../playbook/1-assessment-discovery/1.2-audit-product-channel-fit.md) · Output: `1.2-audit-product-channel-fit.md` · Eval: ___

3. [ ] **Audit Feature Adoption** — Feature nào đang được dùng, feature nào bị bỏ – và nên làm gì với từng cái?
   - Done khi: [n] feature lõi có adoption > [x%]; [m] feature dưới [y%] → đề xuất [cải thiện / gộp / gỡ]. Ưu tiên xử lý: [feature].
   - Hướng dẫn: [`playbook/1-assessment-discovery/1.3-audit-feature-adoption.md`](../playbook/1-assessment-discovery/1.3-audit-feature-adoption.md) · Output: `1.3-audit-feature-adoption.md` · Eval: ___

4. [ ] **Audit Product Quality** — Chất lượng sản phẩm đang có vấn đề gì ảnh hưởng tới user nhiều nhất?
   - Done khi: Top 3 vấn đề chất lượng: [A] ([x] user/tháng), [B], [C]. Tỉ lệ giao dịch lỗi [y%], CSAT [z]. Cần ưu tiên sửa [A].
   - Hướng dẫn: [`playbook/1-assessment-discovery/1.4-audit-product-quality.md`](../playbook/1-assessment-discovery/1.4-audit-product-quality.md) · Output: `1.4-audit-product-quality.md` · Eval: ___

5. [ ] **Benchmark Competitors** — Mình đang hơn / kém đối thủ và giải pháp thay thế ở đâu?
   - Done khi: So với [đối thủ chính], mình hơn ở [A], kém ở [B]. Khoảng trống chưa ai làm tốt: [C].
   - Hướng dẫn: [`playbook/1-assessment-discovery/1.5-benchmark-competitors.md`](../playbook/1-assessment-discovery/1.5-benchmark-competitors.md) · Output: `1.5-benchmark-competitors.md` · Eval: ___

6. [ ] **Opportunity Sizing** — Trong các cơ hội đã thấy, cơ hội nào đáng theo đuổi nhất?
   - Done khi: Top 3 cơ hội: [A] (impact ước tính [x] trên [metric]), [B], [C]. Đề xuất đưa [A] vào Strategy vì [lý do].
   - Hướng dẫn: [`playbook/1-assessment-discovery/1.6-opportunity-sizing.md`](../playbook/1-assessment-discovery/1.6-opportunity-sizing.md) · Output: `1.6-opportunity-sizing.md` · Eval: ___

7. [ ] **Product Vision & Strategy** — Sản phẩm đi về đâu, kỳ này đánh vào đâu, và chủ động bỏ cái gì?
   - Done khi: Vision: [1 câu]. Kỳ này đặt cược vào [2–3 bet] vì [insight]. Không làm: [danh sách].
   - Hướng dẫn: [`playbook/2-strategy-priority/2.1-product-vision-strategy.md`](../playbook/2-strategy-priority/2.1-product-vision-strategy.md) · Output: `2.1-product-vision-strategy.md` · Eval: ___

8. [ ] **North Star & Metric Tree** — Đo thành công của sản phẩm bằng metric nào, và đòn bẩy nào tác động lên nó?
   - Done khi: North Star: [metric] (hiện tại [x]). 3–5 input metric: [A, B, C]. Team tập trung kéo [A] kỳ này.
   - Hướng dẫn: [`playbook/2-strategy-priority/2.2-north-star-metric-tree.md`](../playbook/2-strategy-priority/2.2-north-star-metric-tree.md) · Output: `2.2-north-star-metric-tree.md` · Eval: ___

9. [ ] **OKR** — Mục tiêu kỳ này là gì và đo kết quả bằng gì?
   - Done khi: [1–3] Objective, mỗi cái 2–4 KR đo được; KR quan trọng nhất: [KR] từ [baseline] → [target].
   - Hướng dẫn: [`playbook/2-strategy-priority/2.3-okr.md`](../playbook/2-strategy-priority/2.3-okr.md) · Output: `2.3-okr.md` · Eval: ___

10. [ ] **Prioritization** — Trong backlog, làm gì trước, làm gì sau, bỏ gì?
   - Done khi: Top [n] item ưu tiên kỳ này: [A, B, C] (RICE cao nhất, phục vụ KR [x]). Loại bỏ / để sau: [D, E] vì [lý do].
   - Hướng dẫn: [`playbook/2-strategy-priority/2.4-prioritization.md`](../playbook/2-strategy-priority/2.4-prioritization.md) · Output: `2.4-prioritization.md` · Eval: ___

11. [ ] **Roadmap** — Khi nào làm gì, và roadmap nói gì với từng nhóm stakeholder?
   - Done khi: Roadmap Now: [A, B] · Next: [C, D] · Later: [E]. Mốc quan trọng: [ngày – sự kiện]. Rủi ro lịch: [x].
   - Hướng dẫn: [`playbook/2-strategy-priority/2.5-roadmap.md`](../playbook/2-strategy-priority/2.5-roadmap.md) · Output: `2.5-roadmap.md` · Eval: ___

12. [ ] **Resource & Dependency** — Có đủ người để làm roadmap không, và đang phụ thuộc vào ai?
   - Done khi: Capacity [x] sprint-points / person-week, nhu cầu [y] → [đủ / thiếu z]. Phụ thuộc rủi ro nhất: [team – việc – hạn].
   - Hướng dẫn: [`playbook/2-strategy-priority/2.6-resource-dependency.md`](../playbook/2-strategy-priority/2.6-resource-dependency.md) · Output: `2.6-resource-dependency.md` · Eval: ___

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).