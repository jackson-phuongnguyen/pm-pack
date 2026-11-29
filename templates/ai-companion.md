# AI Companion – Checklist

> Copy vào thư mục việc thành `ai/README.md`. Owner: DS / ML lead. Đọc [`playbook/ai/README.md`](../playbook/ai/README.md) trước.

| Thông tin | |
|---|---|
| Feature / thư mục việc | |
| Loại AI | RecSys / Search / LLM Agent / Khác |
| Loại việc hiện tại | New Feature / Small Improvement / Bug / Strategy / Incident |
| Model / component | |
| DS / ML owner | |
| PO | |

## Các cổng

Mức áp dụng xem cột theo loại việc hiện tại. Output lưu cùng thư mục `ai/`: `<id>-<tên>.md`.

| # | Trạng thái | Tab | Câu hỏi cần chốt | New Feature | Small Improvement | Bug | Strategy | Incident | Hướng dẫn | Eval |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [ ] | **AI-1 AI Objective & Quality Metric** | Output tốt là gì, đo online bằng gì, đo offline bằng gì, và cái gì không được xấu đi? | Bắt buộc | Xác nhận metric không đổi | – | Sơ bộ | – | [AI-1](../playbook/ai/ai-1-ai-objective-quality-metric.md) |  |
| 2 | [ ] | **AI-2 Eval Set & Judging** | Lấy dữ liệu đánh giá ở đâu, ai/cái gì chấm, bao nhiêu là đủ, và cập nhật thế nào? | Bắt buộc | Bổ sung ca cho phần thay đổi | Thêm ca lỗi vào eval set | Có data để làm eval set không? | Sau sự cố: thêm ca vào eval set | [AI-2](../playbook/ai/ai-2-eval-set-judging.md) |  |
| 3 | [ ] | **AI-S AI System Design** | Hệ thống AI gồm những khâu nào, mỗi khâu làm gì, đo gì, tốn bao nhiêu và lỗi thì xử lý ra sao? | Bắt buộc | Cập nhật khâu bị đổi | Chẩn đoán lỗi ở khâu nào | Ước chi phí / độ khó | – | [AI-S](../playbook/ai/ai-s-ai-system-design.md) |  |
| 4 | [ ] | **AI-3 Baseline & Offline Eval Gate** | Trên eval set, phiên bản mới có thắng baseline và không làm slice nào tệ đi không? | Bắt buộc | Bắt buộc – không regression | Bắt buộc – ca lỗi pass, không regression | – | Phải pass trước khi bật lại | [AI-3](../playbook/ai/ai-3-baseline-offline-eval-gate.md) |  |
| 5 | [ ] | **AI-4 AI Risk & Safe Launch** | AI có thể gây hại, sai lệch hay lộ dữ liệu ở đâu, và ra mắt thế nào để tắt được ngay khi có vấn đề? | Bắt buộc | Bắt buộc nếu đụng memory, context nguồn ngoài, tool có quyền ghi | Chỉ khi output có hại / lộ dữ liệu | Rủi ro lớn ở mức chiến lược | Dùng kill switch / fallback đã thiết kế | [AI-4](../playbook/ai/ai-4-ai-risk-safe-launch.md) |  |

## Eval Log

Mỗi lần chạy cổng AI-3 (hoặc `/pm-ai-eval`) thêm 1 dòng. Chỉ so các dòng cùng *Eval set version*.

| Ngày | Chạy bởi | Loại việc (NF / SI / Bug / Incident) | Phiên bản model / prompt / tool | Eval set version | Baseline | Metric chính (mới vs baseline) | Slice tệ nhất | Ca khó pass / tổng | Latency / chi phí | Kết quả cổng | Người duyệt | Link chi tiết |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| _2026-12-10_ | _DS – Lan_ | _NF_ | _Ranking v3_ | _v1_ | _Luật giáo trình_ | _Recall@5 0.42 vs 0.36 (+17%)_ | _User mới −1%_ | _29/30_ | _p95 170ms_ | _ĐẠT_ | _PO Minh_ | _https://…_ |