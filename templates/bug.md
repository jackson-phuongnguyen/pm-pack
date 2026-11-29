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
| Có dùng AI / ML không? (Ranking, Prediction, Generation, Agent) | Có / Không |
| AI Companion (nếu có AI) | `ai/README.md` trong thư mục việc |

Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do). Mới làm lần đầu? Xem việc mẫu đã điền đầy đủ: [`work/_example/`](../work/_example/README.md).

## Checklist

| # | Trạng thái | Step | Việc cần làm | Làm cùng | Timebox | Hướng dẫn | Eval |
|---|---|---|---|---|---|---|---|
| 1 | [ ] | **Problem Definition** | Viết bug report: bước tái hiện, kỳ vọng vs thực tế, severity, số user bị ảnh hưởng. Bug AI: chất lượng tụt so với lần đã ĐẠT cổng | Data, CS | 1–2 ngày | [3.1](../playbook/3-problem-solution/3.1-problem-definition.md) |  |
| 2 | [ ] | **AI-2 · Eval Set & Judging** 🤖 bắt buộc nếu dùng AI → `ai-companion` | Bug AI: thêm ca lỗi vào eval set (tăng version) | DS, Data Eng | 1–2 tuần | [AI-2](../playbook/ai/ai-2-eval-set-judging.md) |  |
| 3 | [ ] | **AI-S · AI System Design** 🤖 bắt buộc nếu dùng AI → `ai-companion` | Bug AI: chẩn đoán lỗi nằm ở khâu nào (Understand / Retrieve / Infer / Act / Learn) | ML / AI Eng, DS | 1 tuần | [AI-S](../playbook/ai/ai-s-ai-system-design.md) |  |
| 4 | [ ] | **AI-3 · Baseline & Offline Eval Gate** 🤖 bắt buộc nếu dùng AI → `ai-companion` | Bug AI: chạy lại cổng offline – ca lỗi pass, không regression ca cũ | DS, ML Eng | 2–5 ngày / lần | [AI-3](../playbook/ai/ai-3-baseline-offline-eval-gate.md) |  |
| 5 | [ ] | **QA & UAT** | QA xác nhận đã sửa + regression phần liên quan | QA | Theo test plan | [4.2](../playbook/4-testing-experiment/4.2-qa-uat.md) |  |
| 6 | [ ] | **Risk & Compliance Review** ⚠️ bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi | Bug liên quan tiền / dữ liệu: báo Risk | Risk, Legal, Security | 3–5 ngày (cần chừa sớm) | [4.5](../playbook/4-testing-experiment/4.5-risk-compliance-review.md) |  |

Output mỗi step: `<id>-<tên>.md` trong thư mục việc – dùng **Khung output** ở cuối mục A của file hướng dẫn. Tiêu chí "xong" nằm ở mục C (Eval) của từng step.

Dòng 🤖 là **cổng AI**: làm trong AI Companion (`templates/ai-companion.md`, output lưu ở `ai/` của thư mục việc). Không dùng AI → đánh `[-]` các dòng 🤖.

---

Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`).