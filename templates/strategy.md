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
| Có dùng AI / ML không? (Ranking, Prediction, Generation, Agent) | Có / Không |
| AI Companion (nếu có AI) | `ai/README.md` trong thư mục việc |

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do). Mới làm lần đầu? Xem việc mẫu đã điền đầy đủ: [`work/_example/`](../work/_example/README.md).

## Checklist

| # | Trạng thái | Step | Việc cần làm | Làm cùng | Timebox | Hướng dẫn | Eval |
|---|---|---|---|---|---|---|---|
| 1 | [ ] | **Audit Product-Market Fit** | Sản phẩm đã fit với user và thị trường chưa – ở segment nào? | Data | 3–5 ngày | [1.1](../playbook/1-assessment-discovery/1.1-audit-product-market-fit.md) |  |
| 2 | [ ] | **Audit Product-Channel Fit** | Kênh phân phối nào đang thật sự hiệu quả với sản phẩm này? | Data, Marketing | 3 ngày | [1.2](../playbook/1-assessment-discovery/1.2-audit-product-channel-fit.md) |  |
| 3 | [ ] | **Audit Feature Adoption** | Feature nào đang được dùng, feature nào bị bỏ – và nên làm gì với từng cái? | Data | 2–3 ngày | [1.3](../playbook/1-assessment-discovery/1.3-audit-feature-adoption.md) |  |
| 4 | [ ] | **Audit Product Quality** | Chất lượng sản phẩm đang có vấn đề gì ảnh hưởng tới user nhiều nhất? | QA, CS, Eng | 2–3 ngày | [1.4](../playbook/1-assessment-discovery/1.4-audit-product-quality.md) |  |
| 5 | [ ] | **Benchmark Competitors** | Mình đang hơn / kém đối thủ và giải pháp thay thế ở đâu? | Design | 3–5 ngày | [1.5](../playbook/1-assessment-discovery/1.5-benchmark-competitors.md) |  |
| 6 | [ ] | **Opportunity Sizing** | Trong các cơ hội đã thấy, cơ hội nào đáng theo đuổi nhất? | Data, lead | 2–3 ngày | [1.6](../playbook/1-assessment-discovery/1.6-opportunity-sizing.md) |  |
| 7 | [ ] | **AI-1 · AI Objective & Quality Metric** 🤖 nếu dùng AI _(tuỳ chọn)_ → `ai-companion` | Sơ bộ: output tốt là gì & metric giả định cho cơ hội dùng AI | PO + DS | 2–3 ngày | [AI-1](../playbook/ai/ai-1-ai-objective-quality-metric.md) |  |
| 8 | [ ] | **AI-2 · Eval Set & Judging** 🤖 nếu dùng AI _(tuỳ chọn)_ → `ai-companion` | Có dữ liệu để làm eval set không? Thiếu gì? | DS, Data Eng | 1–2 tuần | [AI-2](../playbook/ai/ai-2-eval-set-judging.md) |  |
| 9 | [ ] | **AI-S · AI System Design** 🤖 nếu dùng AI _(tuỳ chọn)_ → `ai-companion` | Ước chi phí / độ khó hệ thống AI | ML / AI Eng, DS | 1 tuần | [AI-S](../playbook/ai/ai-s-ai-system-design.md) |  |
| 10 | [ ] | **Product Vision & Strategy** | Sản phẩm đi về đâu, kỳ này đánh vào đâu, và chủ động bỏ cái gì? | Head of Product, Growth | 1–2 tuần | [2.1](../playbook/2-strategy-priority/2.1-product-vision-strategy.md) |  |
| 11 | [ ] | **North Star & Metric Tree** | Đo thành công của sản phẩm bằng metric nào, và đòn bẩy nào tác động lên nó? | Data | 3–5 ngày | [2.2](../playbook/2-strategy-priority/2.2-north-star-metric-tree.md) |  |
| 12 | [ ] | **OKR** | Mục tiêu kỳ này là gì và đo kết quả bằng gì? | Head of Product | 3–5 ngày | [2.3](../playbook/2-strategy-priority/2.3-okr.md) |  |
| 13 | [ ] | **Prioritization** | Trong backlog, làm gì trước, làm gì sau, bỏ gì? | Eng lead, Design | 2–3 ngày | [2.4](../playbook/2-strategy-priority/2.4-prioritization.md) |  |
| 14 | [ ] | **Roadmap** | Khi nào làm gì, và roadmap nói gì với từng nhóm stakeholder? | Eng lead | 2–3 ngày | [2.5](../playbook/2-strategy-priority/2.5-roadmap.md) |  |
| 15 | [ ] | **Resource & Dependency** | Có đủ người để làm roadmap không, và đang phụ thuộc vào ai? | Eng lead | 1–2 ngày | [2.6](../playbook/2-strategy-priority/2.6-resource-dependency.md) |  |

Output mỗi step: `<id>-<tên>.md` trong thư mục việc – dùng **Khung output** ở cuối mục A của file hướng dẫn. Tiêu chí "xong" nằm ở mục C (Eval) của từng step.

Dòng 🤖 là **cổng AI**: làm trong AI Companion (`templates/ai-companion.md`, output lưu ở `ai/` của thư mục việc). Không dùng AI → đánh `[-]` các dòng 🤖.

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).