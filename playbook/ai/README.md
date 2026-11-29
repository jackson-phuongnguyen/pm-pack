# AI Companion – đọc trước khi bắt đầu

Đi kèm **mọi việc có AI / ML** (Ranking, Prediction, Generation, Agent). Owner: DS / ML lead. File sống lâu hơn feature: giữ eval set và Eval Log; nhiều feature dùng chung 1 model thì dùng chung 1 AI Companion.

## 4 câu hỏi của mọi sản phẩm AI (làm theo thứ tự)

1. **Output tốt là gì?** – định nghĩa chất lượng & metric → [AI-1](ai-1-ai-objective-quality-metric.md)
2. **Đo được trước khi ra mắt không?** – eval set & baseline → [AI-2](ai-2-eval-set-judging.md), [AI-3](ai-3-baseline-offline-eval-gate.md)
3. **Ngoài đời có tốt thật không?** – ra mắt an toàn & A/B → [AI-4](ai-4-ai-risk-safe-launch.md) + Experiment Design ở template chính
4. **Giữ được chất lượng không?** – monitoring & cập nhật eval set → Operation: Daily Pulse, Weekly Review

Thiết kế hệ thống (harness, data, memory, context, ngân sách, fallback): [AI-S](ai-s-ai-system-design.md)

## 4 loại AI (MECE – theo output cuối user nhận)

| Loại | Output | Ví dụ | Offline metric tiêu biểu |
|---|---|---|---|
| **Ranking** | Danh sách được xếp thứ tự | RecSys (không query), Search (có query), feed, gợi ý sản phẩm | Recall@K, NDCG, MRR |
| **Prediction** | Một nhãn hoặc một con số cho mỗi input | Fraud, churn, credit score, phân loại intent, forecasting, OCR / trích xuất | Precision / Recall, AUC, MAE |
| **Generation** | Nội dung mới (text, ảnh, audio) | Chatbot trả lời, tóm tắt, viết copy, câu trả lời RAG | Điểm rubric (người / LLM-judge), tỉ lệ đúng sự thật |
| **Agent** | Chuỗi hành động nhiều bước, gọi tool, thay đổi trạng thái hệ thống | Trợ lý thực hiện task, agentic workflow | Task success, pass@k, tỉ lệ chọn tool đúng |

Chọn theo output CUỐI user nhận được → mỗi sản phẩm đúng 1 loại chính. Sản phẩm ghép (vd agentic search = Ranking + Generation + Agent): loại chính = output cuối; loại của từng khâu ghi ở AI-S và đo theo metric của loại đó.

**Mức tự chủ** (trục phụ): Gợi ý – người quyết → Tự động 1 bước → Tự động nhiều bước. Tự chủ càng cao, AI-4 càng phải chặt.

## Khung 5 khâu

Mọi hệ thống AI đều đi qua 5 khâu. Ranking, Prediction (và phần lớn Generation) chạy **pipeline cố định 1 lượt**; Agent **lặp nhiều vòng** và để model tự quyết bước tiếp theo.

| Khâu | Câu hỏi | Ranking | Prediction | Generation | Agent |
|---|---|---|---|---|---|
| **1. Understand** | Hiểu input / bối cảnh thế nào? | Query / user understanding, context features | Tạo feature từ input (giao dịch, hồ sơ) | Hiểu yêu cầu, chọn hướng trả lời | Hiểu task, lập plan, ghép context |
| **2. Retrieve** | Lấy ứng viên / thông tin từ đâu? | Candidate generation / retrieval từ index | Thường không có; hoặc lấy lịch sử liên quan | RAG: lấy tài liệu liên quan | RAG, đọc memory, chọn tool |
| **3. Infer** | Model chấm / sinh ra cái gì? | Scoring / ranking | Dự đoán nhãn / số | LLM sinh nội dung | LLM suy luận, quyết định bước tiếp |
| **4. Act / Present** | Trả gì cho user / hệ thống? | Danh sách hiển thị, re-rank theo luật | Áp ngưỡng → hành động (chặn, duyệt, cảnh báo) | Hiển thị nội dung, lọc output | Gọi tool, thực hiện hành động, trả lời |
| **5. Learn** | Học lại từ đâu? | Click, convert → retrain | Nhãn thật về sau → retrain | Feedback, user sửa lại → cập nhật eval / prompt | Trace, feedback, ghi memory → cập nhật eval set |

**Phần xuyên suốt**

- **Orchestration / harness:** Pipeline cố định 1 lượt (Ranking, Prediction, phần lớn Generation) hay vòng lặp agent: số bước tối đa, điều kiện dừng, khi nào chuyển cho người
- **Data & state:** Schema input, feature, document, trạng thái task; định dạng log / trace
- **Memory / persistence:** Lưu gì về user / phiên, bao lâu, ai xoá được (lịch sử, embedding, memory của agent)
- **Context budget:** Mỗi request đưa vào những gì, giới hạn ra sao (feature, số candidate, token) và ưu tiên gì khi vượt
- **Serving: latency & cost:** Ngân sách latency / chi phí cho từng khâu; cache; scale
- **Fallback & versioning:** Model lỗi thì trả gì; phiên bản model / prompt / index / eval set đi cùng nhau

## Áp dụng theo loại việc

| Tab | New Feature | Small Improvement | Bug | Strategy | Incident |
|---|---|---|---|---|---|
| [AI-1 AI Objective & Quality Metric](ai-1-ai-objective-quality-metric.md) | Bắt buộc | Xác nhận metric không đổi | – | Sơ bộ | – |
| [AI-2 Eval Set & Judging](ai-2-eval-set-judging.md) | Bắt buộc | Bổ sung ca cho phần thay đổi | Thêm ca lỗi vào eval set | Có data để làm eval set không? | Sau sự cố: thêm ca vào eval set |
| [AI-S AI System Design](ai-s-ai-system-design.md) | Bắt buộc | Cập nhật khâu bị đổi | Chẩn đoán lỗi ở khâu nào | Ước chi phí / độ khó | – |
| [AI-3 Baseline & Offline Eval Gate](ai-3-baseline-offline-eval-gate.md) | Bắt buộc | Bắt buộc – không regression | Bắt buộc – ca lỗi pass, không regression | – | Phải pass trước khi bật lại |
| [AI-4 AI Risk & Safe Launch](ai-4-ai-risk-safe-launch.md) | Bắt buộc | Bắt buộc nếu đụng memory, context nguồn ngoài, tool có quyền ghi | Chỉ khi output có hại / lộ dữ liệu | Rủi ro lớn ở mức chiến lược | Dùng kill switch / fallback đã thiết kế |

**Phân loại lỗi AI:** chất lượng tụt so với lần đã ĐẠT cổng → **Bug** · chưa bao giờ đạt kỳ vọng → **Small Improvement / New Feature** · có hại, lộ dữ liệu, tụt diện rộng ngay lúc này → **Incident**.

## RACI

| Vai trò | Phụ trách | RACI |
|---|---|---|
| PO | Định nghĩa 'tốt' (AI-1), chọn slice, quyết A/B / ra mắt | A |
| DS lead | Eval set, cách chấm, chạy & đọc offline gate | R |
| ML / AI Eng | System design, serving, fallback, kill switch | R |
| Data Eng | Pipeline dữ liệu, logging, feature store | C |
| Risk / Legal / Security | Sign-off AI-4 | C (sign-off bắt buộc) |
| Design | Trải nghiệm khi AI sai, cách hiển thị độ tin cậy | C |

## Vòng lặp eval set

Weekly Review lấy mẫu output / trace → tìm ca lỗi → thêm vào eval set (AI-2) → mở Bug AI hoặc Small Improvement → qua cổng AI-3 → release → Daily Pulse theo dõi. Mỗi vòng eval set lớn thêm – tài sản quan trọng nhất của sản phẩm AI.

## Thư viện tài liệu

- [Rules of Machine Learning (Google, Martin Zinkevich)](https://developers.google.com/machine-learning/guides/rules-of-ml/) · _Guide_ – Bắt đầu bằng heuristic & pipeline vững; objective đo được; training-serving skew
- [People + AI Guidebook (Google PAIR)](https://pair.withgoogle.com/guidebook/) · _Guide_ – Thiết kế trải nghiệm AI: kỳ vọng user, lỗi, feedback, niềm tin
- [Your AI Product Needs Evals (Hamel Husain)](https://hamel.dev/blog/posts/evals/) · _Article_ – Xây eval theo tầng: unit test, chấm bằng người/LLM, A/B; đọc trace
- [Creating a LLM-as-a-Judge (Hamel Husain)](https://hamel.dev/blog/posts/llm-judge/) · _Article_ – Cách dùng LLM chấm điểm và hiệu chỉnh với người chấm
- [System Design for Recommendations and Search (Eugene Yan)](https://eugeneyan.com/writing/system-design-for-discovery/) · _Article_ – Offline vs online, retrieval vs ranking – khung chung cho RecSys & Search
- [Patterns for Building LLM-based Systems (Eugene Yan)](https://eugeneyan.com/writing/llm-patterns/) · _Article_ – Evals, RAG, guardrails, caching, defensive UX
- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) · _Article_ – Workflow vs agent; chọn mức phức tạp tối thiểu; thiết kế tool
- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) · _Article_ – Context là tài nguyên hữu hạn: chọn gì đưa vào, memory, ghi chú ngoài context
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) · _Reference_ – Prompt injection, lộ dữ liệu, quyền quá rộng của agent…
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) · _Framework_ – Khung quản trị rủi ro AI: map, measure, manage
- [Introduction to Information Retrieval (Stanford)](https://nlp.stanford.edu/IR-book/) · _Book (free)_ – Đánh giá search: precision, recall, NDCG, relevance judgement
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) · _Paper_ – Ghi lại model dùng cho gì, đo thế nào, giới hạn ở đâu

Checklist & Eval Log để điền: [`templates/ai-companion.md`](../../templates/ai-companion.md) · bản sheet: `templates/ai-companion.xlsx`