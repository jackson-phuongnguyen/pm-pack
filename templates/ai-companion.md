# AI Companion – Checklist

> Copy vào thư mục việc thành `ai/README.md`. Owner: DS / ML lead. Đọc [`playbook/ai/README.md`](../playbook/ai/README.md) trước.

| Thông tin | |
|---|---|
| Feature / thư mục việc | |
| Loại AI (chính) | Ranking / Prediction / Generation / Agent – theo output cuối |
| Mức tự chủ | Gợi ý – người quyết / Tự động 1 bước / Tự động nhiều bước |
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

## Checklist chi tiết

Giữ lại dòng khớp **Loại AI** và **Loại việc** của bạn (`/pm-start` tự lọc). "TỰ ĐỘNG" = áp khi mức tự chủ khác "Gợi ý".

| # | Trạng thái | Cổng | Việc | Loại AI | Loại việc |
|---|---|---|---|---|---|
| 1 | [ ] | AI-1 | Viết định nghĩa 'output tốt' kèm ví dụ tốt / xấu | Tất cả | New Feature, Small Improvement, Strategy |
| 2 | [ ] | AI-1 | Chọn online metric gắn giá trị (không chỉ click) | Tất cả | New Feature, Strategy |
| 3 | [ ] | AI-1 | Chọn offline proxy + bằng chứng đi cùng chiều online | Tất cả | New Feature, Small Improvement |
| 4 | [ ] | AI-1 | Đặt guardrail & ngưỡng 'đủ tốt' bằng số | Tất cả | New Feature, Small Improvement |
| 5 | [ ] | AI-1 | Định nghĩa 'liên quan' cho từng vị trí trong danh sách | Ranking | New Feature |
| 6 | [ ] | AI-1 | Chọn ngưỡng quyết định & chi phí khi sai (chặn nhầm vs bỏ sót) | Prediction | New Feature, Small Improvement |
| 7 | [ ] | AI-1 | Viết rubric chất lượng: đúng sự thật, đúng giọng, đủ ý | Generation | New Feature, Small Improvement |
| 8 | [ ] | AI-1 | Định nghĩa task thành công & khi nào phải chuyển cho người | Agent | New Feature, Small Improvement |
| 9 | [ ] | AI-2 | Chọn nguồn dữ liệu, tách khỏi dữ liệu train (chống leakage) | Tất cả | New Feature, Strategy |
| 10 | [ ] | AI-2 | Liệt kê slice quan trọng, đủ mẫu cho từng slice | Tất cả | New Feature, Small Improvement |
| 11 | [ ] | AI-2 | Thêm nhóm ca khó / ca lỗi đã biết (Bug, Incident: thêm ca vừa gặp) | Tất cả | New Feature, Small Improvement, Bug, Incident |
| 12 | [ ] | AI-2 | Đặt version eval set & quy trình cập nhật | Tất cả | New Feature, Small Improvement, Bug, Incident |
| 13 | [ ] | AI-2 | Nhãn relevance: từ hành vi hoặc rater theo guideline | Ranking | New Feature |
| 14 | [ ] | AI-2 | Nhãn thật (ground truth) & xử lý lớp hiếm (class imbalance) | Prediction | New Feature |
| 15 | [ ] | AI-2 | Rubric + LLM-judge đã so với người chấm (≥ 50 mẫu) | Generation, Agent | New Feature, Small Improvement |
| 16 | [ ] | AI-2 | 30–100 golden task nhiều bước, có ca tool lỗi & prompt injection | Agent | New Feature |
| 17 | [ ] | AI-S | Điền 5 khâu, mỗi khâu 1 metric (Bug: chỉ ra khâu gây lỗi) | Tất cả | New Feature, Small Improvement, Bug, Strategy |
| 18 | [ ] | AI-S | Ngân sách latency / chi phí theo khâu | Tất cả | New Feature, Small Improvement, Strategy |
| 19 | [ ] | AI-S | Fallback khi model lỗi + version model / prompt / index / eval set | Tất cả | New Feature, Small Improvement |
| 20 | [ ] | AI-S | Memory: lưu gì, bao lâu, user xoá thế nào | Tất cả | New Feature, Small Improvement |
| 21 | [ ] | AI-S | Candidate generation + re-rank & luật kinh doanh | Ranking | New Feature, Small Improvement |
| 22 | [ ] | AI-S | Feature pipeline, chống training-serving skew | Prediction | New Feature, Small Improvement |
| 23 | [ ] | AI-S | Context / RAG: nguồn, giới hạn token, trích dẫn | Generation, Agent | New Feature, Small Improvement |
| 24 | [ ] | AI-S | Harness: số bước tối đa, điều kiện dừng; danh sách tool & quyền | Agent | New Feature, Small Improvement |
| 25 | [ ] | AI-3 | Chạy baseline đơn giản trên cùng eval set version | Tất cả | New Feature, Small Improvement, Bug, Incident |
| 26 | [ ] | AI-3 | So metric chính với ngưỡng AI-1; đọc theo slice & theo khâu | Tất cả | New Feature, Small Improvement, Bug, Incident |
| 27 | [ ] | AI-3 | Ca khó / ca lỗi đều pass, không regression | Tất cả | New Feature, Small Improvement, Bug, Incident |
| 28 | [ ] | AI-3 | Ghi 1 dòng Eval Log | Tất cả | New Feature, Small Improvement, Bug, Incident |
| 29 | [ ] | AI-3 | Precision / Recall tại ngưỡng & calibration | Prediction | New Feature, Small Improvement, Bug |
| 30 | [ ] | AI-3 | Tỉ lệ sai sự thật / hallucination | Generation, Agent | New Feature, Small Improvement, Bug |
| 31 | [ ] | AI-3 | Tỉ lệ chọn tool đúng, số bước trung bình, chi phí / task | Agent | New Feature, Small Improvement, Bug |
| 32 | [ ] | AI-4 | Liệt kê rủi ro theo khâu AI-S, biện pháp vào RAID (Bug: chỉ khi output có hại / lộ dữ liệu) | Tất cả | New Feature, Small Improvement, Bug, Strategy |
| 33 | [ ] | AI-4 | Shadow → canary → A/B, điều kiện dừng bằng số | Tất cả | New Feature, Small Improvement |
| 34 | [ ] | AI-4 | Kill switch đã thử + fallback (Incident: dùng ngay) | Tất cả | New Feature, Small Improvement, Incident |
| 35 | [ ] | AI-4 | Sign-off Risk / Legal / Security | Tất cả | New Feature, Small Improvement |
| 36 | [ ] | AI-4 | Popularity bias / filter bubble, nội dung nhạy cảm | Ranking | New Feature |
| 37 | [ ] | AI-4 | Bias giữa nhóm user; giải thích được quyết định | Prediction | New Feature, Small Improvement |
| 38 | [ ] | AI-4 | Nội dung có hại, sai sự thật, bản quyền; lọc output | Generation | New Feature, Small Improvement |
| 39 | [ ] | AI-4 | Prompt injection, quyền tool tối thiểu, người duyệt hành động không đảo ngược | Agent | New Feature, Small Improvement |
| 40 | [ ] | AI-4 | Mức tự chủ ≠ 'Gợi ý': giám sát tự động, giới hạn hành động, rollback | TỰ ĐỘNG | New Feature, Small Improvement |

## Eval Log

Mỗi lần chạy cổng AI-3 (hoặc `/pm-ai-eval`) thêm 1 dòng. Chỉ so các dòng cùng *Eval set version*.

| Ngày | Chạy bởi | Loại việc (NF / SI / Bug / Incident) | Phiên bản model / prompt / tool | Eval set version | Baseline | Metric chính (mới vs baseline) | Slice tệ nhất | Ca khó pass / tổng | Latency / chi phí | Kết quả cổng | Người duyệt | Link chi tiết |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| _2026-12-10_ | _DS – Lan_ | _NF_ | _Ranking v3_ | _v1_ | _Luật giáo trình_ | _Recall@5 0.42 vs 0.36 (+17%)_ | _User mới −1%_ | _29/30_ | _p95 170ms_ | _ĐẠT_ | _PO Minh_ | _https://…_ |