# AI-3 · Baseline & Offline Eval Gate

> 🤖 **AI Companion** – đọc [tổng quan](README.md) trước · **PIC:** DS / ML lead · **Timebox:** 2–5 ngày / lần · **Làm cùng:** DS, ML Eng

## 🎯 Câu hỏi cần chốt

**Trên eval set, phiên bản mới có thắng baseline và không làm slice nào tệ đi không?**

## ✅ Kết luận

_Format:_ Model/prompt [vX] trên eval set [vN]: [metric] = [a] vs baseline [b] ([+/-x%]). Slice tệ nhất: [s] ([y%]). Ca khó: [k/n] pass. → [ĐẠT / CHƯA ĐẠT] ngưỡng AI-1.

_Ví dụ:_ Ranking v3 trên eval set v1: Recall@5 0.42 vs 0.36 (+17%). Slice tệ nhất: user mới −1% (trong ngưỡng). Ca khó 29/30 pass. → ĐẠT, cho phép A/B.

## Bối cảnh

- **Why:** Cổng này chặn phiên bản kém trước khi tới user. Không so với baseline đơn giản thì không biết AI có đáng chi phí không.
- **Khi nào dùng:** Trước mọi A/B hoặc release có thay đổi model / prompt / tool / dữ liệu; sau khi sửa bug AI.
- **Input (đọc từ SoT):** AI Companion (eval set, ngưỡng AI-1) – vị trí thật: [`operation/source-config.md`](../../operation/source-config.md)
- **Output (ghi vào SoT):** AI Companion (Eval Log), Decision Log

## Bảng tra cứu theo loại AI

| Khái niệm | Ranking | Prediction | Generation | Agent |
|---|---|---|---|---|
| **Baseline đơn giản** | Popularity / luật / BM25 / ranking hiện tại | Luật nghiệp vụ / model hiện tại | Prompt đơn giản / mẫu cố định / bản hiện tại | Workflow cố định / quy trình thủ công |
| **Metric offline** | Recall@K, NDCG, MRR, coverage | Precision / Recall, AUC, MAE, calibration | Điểm rubric, tỉ lệ sai sự thật | Task success, pass@k, tỉ lệ chọn tool đúng |

<details><summary><b>Thuật ngữ trong step này</b></summary>

- **A/B:** A/B test – chia user ngẫu nhiên thành nhóm cũ (A) và nhóm mới (B) để đo impact thật.
- **p95:** 95% request nhanh hơn mức này – đo độ chậm của nhóm user chịu ảnh hưởng nhiều.
- **Decision Log:** SoT ghi quyết định: nội dung, người quyết, lý do, phương án bị loại.
- **Eval set:** Bộ dữ liệu cố định để chấm chất lượng AI trước khi ra mắt; có phiên bản (v1, v2…).
- **Offline eval:** Đánh giá trên eval set, chưa đưa cho user thật.
- **Baseline:** Phương án đơn giản hoặc phiên bản đang chạy để so sánh.
- **Slice:** Một nhóm con của dữ liệu (user mới, trình độ, loại query) cần đo riêng.
- **NDCG:** Điểm chất lượng thứ tự: kết quả đúng nằm càng cao càng tốt (0–1).
- **BM25:** Thuật toán tìm theo từ khoá cổ điển, hay dùng làm baseline cho search.
- **Recall:** Trong tất cả trường hợp thật sự 'đúng / có', AI bắt được bao nhiêu %.

</details>

## A. Template output

| # | Trường | Mô tả / format | Ví dụ |
|---|---|---|---|
| 1 | **Baseline** | Phương án đơn giản / phiên bản đang chạy. | _Bài tiếp theo theo giáo trình (luật)_ |
| 2 | **Phiên bản thử** | Model / prompt / index / tool version. | _Ranking v3_ |
| 3 | **Eval set version** | Phải giống nhau khi so. | _v1_ |
| 4 | **Metric chính** | Kết quả mới vs baseline. | _Recall@5 0.42 vs 0.36 (+17%)_ |
| 5 | **Metric theo khâu** | Từ AI-S. | _Retrieve recall@200 0.91 · Rank NDCG@5 0.38_ |
| 6 | **Theo slice** | Slice tệ nhất và mức thay đổi. | _User mới −1% (trong ngưỡng 2%)_ |
| 7 | **Ca khó** | Số ca pass / tổng. | _29/30_ |
| 8 | **Chi phí & latency** | So với ngân sách AI-S. | _p95 170ms, OK_ |
| 9 | **Kết luận cổng** | Đạt / chưa đạt + lý do. | _Đạt – cho phép A/B_ |

<details><summary><b>Khung output – copy vào file của bạn để điền</b></summary>

```markdown
# AI-3 · Baseline & Offline Eval Gate – <tên việc>

## Kết luận

<1–3 câu, có số liệu>

## Template

### Baseline
<điền> — nguồn: <link / người / ngày>

### Phiên bản thử
<điền> — nguồn: <link / người / ngày>

### Eval set version
<điền> — nguồn: <link / người / ngày>

### Metric chính
<điền> — nguồn: <link / người / ngày>

### Metric theo khâu
<điền> — nguồn: <link / người / ngày>

### Theo slice
<điền> — nguồn: <link / người / ngày>

### Ca khó
<điền> — nguồn: <link / người / ngày>

### Chi phí & latency
<điền> — nguồn: <link / người / ngày>

### Kết luận cổng
<điền> — nguồn: <link / người / ngày>

## Eval (tự chấm)

| Tiêu chí | Điểm 1–5 | Bằng chứng |
|---|---|---|
| Có baseline |  |  |
| So sánh công bằng |  |  |
| Đọc slice & khâu |  |  |
| Quyết định theo ngưỡng |  |  |

Điểm TB: __ · Thấp nhất: __ · PASS / CHƯA ĐẠT

## Việc cần PO quyết

- 
```

</details>

## B. Guide – làm từng bước

1. **Chạy baseline.** Luôn có baseline đơn giản (luật, popularity, BM25, prompt đơn giản) chạy trên cùng eval set.
2. **Chạy phiên bản mới.** Cùng eval set version; ghi version model / prompt / tool.
3. **Đọc theo slice & theo khâu.** Không dừng ở số tổng; tìm slice tệ nhất; nếu kém, chỉ ra khâu gây ra (AI-S).
4. **Kiểm ca khó.** Nhóm ca khó / ca lỗi đã biết phải pass; ca fail ghi lý do.
5. **Quyết định & ghi Eval Log.** So với ngưỡng AI-1 → Đạt / Chưa đạt; ghi 1 dòng vào Eval Log.

**⚠️ Lỗi hay gặp**

- So hai phiên bản trên hai eval set khác nhau.
- Không có baseline đơn giản → không biết AI có đáng không.
- Bỏ qua slice nhỏ quan trọng (user mới).

## C. Eval – chấm 1–5 (5 = Great)

2 và 4 là mức giữa. **PASS** khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Bằng chứng phải nằm ngay trong output (link, ảnh chụp, hoặc ghi người + ngày).

| # | Tiêu chí (cách kiểm) | 1 – Yếu | 3 – Đạt | 5 – Great |
|---|---|---|---|---|
| 1 | **Có baseline** – kiểm: Trường 1 | Không có | Có baseline | Baseline đơn giản + phiên bản đang chạy |
| 2 | **So sánh công bằng** – kiểm: Trường 3 | Khác eval set | Cùng eval set | Cùng version, ghi đủ version các thành phần |
| 3 | **Đọc slice & khâu** – kiểm: Trường 5, 6 | Chỉ số tổng | Có slice | Có slice + khâu gây lỗi khi kém |
| 4 | **Quyết định theo ngưỡng** – kiểm: Trường 9 + Eval Log | Cảm tính | Có so ngưỡng | So ngưỡng AI-1 + đã ghi Eval Log |

## D. Resources

- [Your AI Product Needs Evals (Hamel Husain)](https://hamel.dev/blog/posts/evals/) · _Article_ – Xây eval theo tầng: unit test, chấm bằng người/LLM, A/B; đọc trace
- [Rules of Machine Learning (Google, Martin Zinkevich)](https://developers.google.com/machine-learning/guides/rules-of-ml/) · _Guide_ – Bắt đầu bằng heuristic & pipeline vững; objective đo được; training-serving skew
- [System Design for Recommendations and Search (Eugene Yan)](https://eugeneyan.com/writing/system-design-for-discovery/) · _Article_ – Offline vs online, retrieval vs ranking – khung chung cho RecSys & Search

<details><summary><b>E. Agent mode</b> (dành cho AI agent)</summary>

1. Đọc input từ SoT: AI Companion (eval set, ngưỡng AI-1) (vị trí thật xem `operation/source-config.md`). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>`, không ước đoán.
2. Làm lần lượt các bước mục B; điền mục A theo khung output, mỗi trường ghi nguồn.
3. Viết Kết luận theo format: Model/prompt [vX] trên eval set [vN]: [metric] = [a] vs baseline [b] ([+/-x%]). Slice tệ nhất: [s] ([y%]). Ca khó: [k/n] pass. → [ĐẠT / CHƯA ĐẠT] ngưỡng AI-1.
4. Tự chấm mục C, mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.
5. Tiêu chí < 3 → làm lại bước liên quan, tối đa 2 vòng; vẫn < 3 → dừng, ghi lý do, chuyển DS / ML lead.
6. **Human gate:** DS lead xác nhận kết quả; PO quyết cho A/B / release.
7. Hoàn tất: ghi output vào SoT (AI Companion (Eval Log), Decision Log) và cập nhật trạng thái trong checklist của việc.

</details>
