# AI-S · AI System Design

> 🤖 **AI Companion** – đọc [tổng quan](README.md) trước · **PIC:** DS / ML lead · **Timebox:** 1 tuần · **Làm cùng:** ML / AI Eng, DS

## 🎯 Câu hỏi cần chốt

**Hệ thống AI gồm những khâu nào, mỗi khâu làm gì, đo gì, tốn bao nhiêu và lỗi thì xử lý ra sao?**

## ✅ Kết luận

_Format:_ Pipeline [cố định / agent loop] gồm [các khâu]. Khâu rủi ro nhất: [x]. Ngân sách: latency p95 [a]ms, chi phí [b]/request. Fallback: [c].

_Ví dụ:_ Pipeline cố định 5 khâu: lấy 200 bài cùng trình độ → model ranking → top 5 có luật đa dạng. Khâu rủi ro nhất: Retrieve với user mới. Ngân sách p95 200ms. Fallback: bài tiếp theo theo giáo trình.

## Bối cảnh

- **Why:** Chia hệ thống thành khâu giúp biết đo ở đâu và debug ở đâu: chất lượng giảm là do lấy sai ứng viên, chấm sai hay hành động sai. Với agent, đây là nơi quyết định harness, memory và context.
- **Khi nào dùng:** Sau AI-2, trước Feasibility Review; mỗi khi thêm / đổi một khâu (model, tool, nguồn dữ liệu, memory).
- **Input (đọc từ SoT):** Specs, AI Companion (AI-1, AI-2) – vị trí thật: [`operation/source-config.md`](../../operation/source-config.md)
- **Output (ghi vào SoT):** Specs, AI Companion

## Bảng tra cứu theo loại AI

| Khái niệm | Ranking | Prediction | Generation | Agent |
|---|---|---|---|---|
| **Orchestration** | Pipeline 1 lượt: candidate → ranking → re-rank | Pipeline 1 lượt: feature → model → ngưỡng → hành động | 1 lần gọi hoặc chuỗi cố định (RAG → sinh → kiểm) | Vòng lặp agent: plan → tool → quan sát |
| **Memory** | Lịch sử tương tác, embedding | Lịch sử feature của user / giao dịch | Lịch sử hội thoại trong phiên | Ngắn hạn (phiên) + dài hạn (qua phiên) |
| **Context** | Context features, số candidate | Feature tại thời điểm dự đoán | System prompt, tài liệu retrieval – theo ngân sách token | System prompt, retrieval, memory, tool result – theo ngân sách token |
| **Metric theo khâu** | Recall (Retrieve), NDCG (Infer) | AUC / precision (Infer), độ trễ feature | Recall tài liệu (Retrieve), rubric (Infer) | Chọn tool đúng (Act), task success (tổng) |

<details><summary><b>Thuật ngữ trong step này</b></summary>

- **p95:** 95% request nhanh hơn mức này – đo độ chậm của nhóm user chịu ảnh hưởng nhiều.
- **Eval set:** Bộ dữ liệu cố định để chấm chất lượng AI trước khi ra mắt; có phiên bản (v1, v2…).
- **NDCG:** Điểm chất lượng thứ tự: kết quả đúng nằm càng cao càng tốt (0–1).
- **Feature store:** Nơi lưu & phục vụ feature dùng chung cho train và chạy thật.
- **Harness:** Phần code điều phối quanh model: vòng lặp agent, gọi tool, điều kiện dừng, xử lý lỗi.
- **Agent loop:** Vòng lặp model tự quyết bước tiếp theo: lập plan → gọi tool → quan sát → lặp.
- **Trace:** Bản ghi từng bước agent / pipeline đã làm, dùng để debug và chấm.
- **Fallback:** Phương án trả về khi model / tool lỗi (luật đơn giản, bản cũ).
- **Recall:** Trong tất cả trường hợp thật sự 'đúng / có', AI bắt được bao nhiêu %.

</details>

## A. Template output

| # | Trường | Mô tả / format | Ví dụ |
|---|---|---|---|
| 1 | **1. Understand** | Hiểu input / bối cảnh (feature, intent, plan). | _Trình độ, bài vừa học, giờ học thường ngày_ |
| 2 | **2. Retrieve** | Lấy ứng viên từ đâu, bao nhiêu. | _200 bài cùng trình độ chưa học (vector + luật)_ |
| 3 | **3. Infer** | Model chấm / sinh gì. | _Model ranking dự đoán xác suất học xong_ |
| 4 | **4. Act / Present** | Trả gì, luật kinh doanh nào áp sau model. | _Top 5, không quá 2 bài cùng chủ đề_ |
| 5 | **5. Learn** | Feedback nào quay về, retrain / cập nhật khi nào. | _Log học xong → retrain hằng tuần_ |
| 6 | **Orchestration / harness** | Pipeline 1 lượt hay agent loop (số bước tối đa, điều kiện dừng, chuyển người). | _Pipeline 1 lượt_ |
| 7 | **Data & state** | Schema input / feature / trạng thái; định dạng log / trace. | _Feature store: user_level, last_lessons; log recommend_served_ |
| 8 | **Memory / persistence** | Lưu gì, bao lâu, ai xoá được. | _Lịch sử học 90 ngày; user xoá được trong Cài đặt_ |
| 9 | **Context budget** | Đưa gì vào mỗi request, giới hạn bao nhiêu. | _Tối đa 50 bài gần nhất làm feature_ |
| 10 | **Latency & cost** | Ngân sách theo khâu. | _p95 < 200ms tổng; retrieve 50ms, rank 100ms_ |
| 11 | **Fallback & versioning** | Lỗi thì trả gì; version model / prompt / index / eval set. | _Lỗi → bài tiếp theo theo giáo trình; model v3 + eval set v1_ |

<details><summary><b>Khung output – copy vào file của bạn để điền</b></summary>

```markdown
# AI-S · AI System Design – <tên việc>

## Kết luận

<1–3 câu, có số liệu>

## Template

### 1. Understand
<điền> — nguồn: <link / người / ngày>

### 2. Retrieve
<điền> — nguồn: <link / người / ngày>

### 3. Infer
<điền> — nguồn: <link / người / ngày>

### 4. Act / Present
<điền> — nguồn: <link / người / ngày>

### 5. Learn
<điền> — nguồn: <link / người / ngày>

### Orchestration / harness
<điền> — nguồn: <link / người / ngày>

### Data & state
<điền> — nguồn: <link / người / ngày>

### Memory / persistence
<điền> — nguồn: <link / người / ngày>

### Context budget
<điền> — nguồn: <link / người / ngày>

### Latency & cost
<điền> — nguồn: <link / người / ngày>

### Fallback & versioning
<điền> — nguồn: <link / người / ngày>

## Eval (tự chấm)

| Tiêu chí | Điểm 1–5 | Bằng chứng |
|---|---|---|
| Đủ khâu |  |  |
| Orchestration hợp lý |  |  |
| Data, memory, context an toàn |  |  |
| Ngân sách & fallback |  |  |

Điểm TB: __ · Thấp nhất: __ · PASS / CHƯA ĐẠT

## Việc cần PO quyết

- 
```

</details>

## B. Guide – làm từng bước

1. **Vẽ 5 khâu.** Điền 5 khâu Understand → Learn; khâu nào không có thì ghi '–'. Dùng bảng tra cứu để biết khâu tương ứng với gì.
2. **Chọn kiểu orchestration.** Ưu tiên pipeline / workflow cố định; chỉ dùng agent loop khi các bước thật sự không đoán trước được. Agent: ghi số bước tối đa, điều kiện dừng, khi nào chuyển người.
3. **Thiết kế data, memory, context.** Schema, cái gì được lưu và xoá thế nào, cái gì được đưa vào mỗi request. Memory và context là chỗ dễ lộ dữ liệu – đánh dấu để AI-4 xem.
4. **Đặt ngân sách & fallback.** Latency / chi phí cho từng khâu; mỗi khâu lỗi thì trả gì. Không có fallback = không được ra mắt.
5. **Gắn metric cho từng khâu.** Mỗi khâu 1 metric để AI-3 đo riêng (vd recall của Retrieve, NDCG của Infer, tỉ lệ gọi tool đúng của Act).

**⚠️ Lỗi hay gặp**

- Dùng agent loop cho việc mà workflow cố định làm được → khó đo, đắt, khó debug.
- Không có fallback khi model / tool lỗi.
- Memory lưu mọi thứ, không có cách xoá.

## C. Eval – chấm 1–5 (5 = Great)

2 và 4 là mức giữa. **PASS** khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Bằng chứng phải nằm ngay trong output (link, ảnh chụp, hoặc ghi người + ngày).

| # | Tiêu chí (cách kiểm) | 1 – Yếu | 3 – Đạt | 5 – Great |
|---|---|---|---|---|
| 1 | **Đủ khâu** – kiểm: Trường 1–5 | Chỉ mô tả model | Có các khâu chính | Đủ 5 khâu, mỗi khâu có metric riêng |
| 2 | **Orchestration hợp lý** – kiểm: Trường 6 | Không nói | Có chọn | Có lý do chọn; agent có giới hạn bước & điều kiện dừng |
| 3 | **Data, memory, context an toàn** – kiểm: Trường 7–9 | Không nói | Có mô tả | Có thời hạn lưu, cách xoá, giới hạn context |
| 4 | **Ngân sách & fallback** – kiểm: Trường 10, 11 | Không có | Có tổng | Theo khâu + fallback + version đi cùng nhau |

## D. Resources

- [System Design for Recommendations and Search (Eugene Yan)](https://eugeneyan.com/writing/system-design-for-discovery/) · _Article_ – Offline vs online, retrieval vs ranking – khung chung cho RecSys & Search
- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) · _Article_ – Workflow vs agent; chọn mức phức tạp tối thiểu; thiết kế tool
- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) · _Article_ – Context là tài nguyên hữu hạn: chọn gì đưa vào, memory, ghi chú ngoài context
- [Patterns for Building LLM-based Systems (Eugene Yan)](https://eugeneyan.com/writing/llm-patterns/) · _Article_ – Evals, RAG, guardrails, caching, defensive UX

<details><summary><b>E. Agent mode</b> (dành cho AI agent)</summary>

1. Đọc input từ SoT: Specs, AI Companion (AI-1, AI-2) (vị trí thật xem `operation/source-config.md`). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>`, không ước đoán.
2. Làm lần lượt các bước mục B; điền mục A theo khung output, mỗi trường ghi nguồn.
3. Viết Kết luận theo format: Pipeline [cố định / agent loop] gồm [các khâu]. Khâu rủi ro nhất: [x]. Ngân sách: latency p95 [a]ms, chi phí [b]/request. Fallback: [c].
4. Tự chấm mục C, mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.
5. Tiêu chí < 3 → làm lại bước liên quan, tối đa 2 vòng; vẫn < 3 → dừng, ghi lý do, chuyển DS / ML lead.
6. **Human gate:** ML / AI Eng lead duyệt thiết kế; PO duyệt phần memory (user được nhớ gì, xoá thế nào).
7. Hoàn tất: ghi output vào SoT (Specs, AI Companion) và cập nhật trạng thái trong checklist của việc.

</details>
