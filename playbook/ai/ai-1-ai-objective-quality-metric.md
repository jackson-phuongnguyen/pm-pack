# AI-1 · AI Objective & Quality Metric

> 🤖 **AI Companion** – đọc [tổng quan](README.md) trước · **PIC:** DS / ML lead · **Timebox:** 2–3 ngày · **Làm cùng:** PO + DS

## 🎯 Câu hỏi cần chốt

**Output tốt là gì, đo online bằng gì, đo offline bằng gì, và cái gì không được xấu đi?**

## ✅ Kết luận

_Format:_ Output tốt = [định nghĩa]. Online metric: [x] (baseline [a]). Offline proxy: [y] – đã kiểm tương quan với online: [có/chưa]. Guardrail: [g].

_Ví dụ:_ Output tốt = bài đúng trình độ, chưa học, user học xong. Online: % bài gợi ý học xong trong 24h (baseline 31%). Offline: Recall@5 – 2 lần A/B trước đi cùng chiều. Guardrail: đa dạng chủ đề, latency p95 < 200ms.

## Bối cảnh

- **Why:** Không định nghĩa 'tốt' trước thì không thể eval, không biết model mới hơn hay kém, và dễ tối ưu nhầm thứ dễ đo (click) thay vì giá trị thật.
- **Khi nào dùng:** Ngay sau Problem Definition của mọi việc có AI; khi đổi mục tiêu tối ưu của model.
- **Input (đọc từ SoT):** Specs (problem statement), OKR, Dashboards – vị trí thật: [`operation/source-config.md`](../../operation/source-config.md)
- **Output (ghi vào SoT):** Specs, AI Companion

## Bảng tra cứu theo loại AI

| Khái niệm | Ranking | Prediction | Generation | Agent |
|---|---|---|---|---|
| **Online metric** | Completion / convert / giá trị dài hạn; search: success rate, reformulation | Tỉ lệ bắt đúng (vd fraud chặn được), chi phí do sai | Tỉ lệ user dùng / chấp nhận output, tỉ lệ phải sửa lại | Task hoàn thành, escalation, chi phí / task |
| **Offline proxy** | Recall@K, NDCG@K, MRR, coverage | Precision / Recall tại ngưỡng, AUC, MAE (forecast) | Điểm rubric (người / LLM-judge), tỉ lệ đúng sự thật | Task success, pass@k trên eval set |
| **Guardrail hay dùng** | Đa dạng, popularity bias, zero-result, latency | Bias giữa nhóm user, tỉ lệ chặn nhầm | Nội dung có hại, sai sự thật, độ dài, chi phí | Hành động sai, lộ dữ liệu, chi phí, latency |

<details><summary><b>Thuật ngữ trong step này</b></summary>

- **Guardrail:** Metric không được xấu đi khi tối ưu metric chính (vd tỉ lệ tắt thông báo, khiếu nại).
- **OKR:** Objectives & Key Results – mục tiêu định tính + 2–4 kết quả đo được.
- **A/B:** A/B test – chia user ngẫu nhiên thành nhóm cũ (A) và nhóm mới (B) để đo impact thật.
- **p95:** 95% request nhanh hơn mức này – đo độ chậm của nhóm user chịu ảnh hưởng nhiều.
- **Eval set:** Bộ dữ liệu cố định để chấm chất lượng AI trước khi ra mắt; có phiên bản (v1, v2…).
- **Offline proxy:** Metric offline dùng thay cho metric online; phải có bằng chứng đi cùng chiều.
- **Baseline:** Phương án đơn giản hoặc phiên bản đang chạy để so sánh.
- **Slice:** Một nhóm con của dữ liệu (user mới, trình độ, loại query) cần đo riêng.
- **Mức tự chủ:** AI chỉ gợi ý (người quyết), tự động 1 bước, hay tự động nhiều bước.
- **Recall:** Trong tất cả trường hợp thật sự 'đúng / có', AI bắt được bao nhiêu %.

</details>

## A. Template output

| # | Trường | Mô tả / format | Ví dụ |
|---|---|---|---|
| 1 | **Loại AI (chính) & loại theo khâu** | Ranking / Prediction / Generation / Agent – chọn theo output CUỐI user nhận; sản phẩm ghép thì ghi thêm loại của từng khâu. | _Ranking – gợi ý bài học tiếp theo (không có khâu Generation)_ |
| 2 | **Mức tự chủ** | Gợi ý – người quyết / Tự động 1 bước / Tự động nhiều bước. | _Gợi ý – user tự chọn bài_ |
| 3 | **Output tốt là gì** | Mô tả bằng lời từ góc nhìn user, có 2–3 ví dụ tốt và xấu. | _Bài gợi ý đúng trình độ, chưa học, user học xong ≥ 80%. Xấu: bài quá dễ, bài đã học_ |
| 4 | **Online metric (chính)** | Metric đo trên user thật, gắn với giá trị (không chỉ click). | _% bài gợi ý được học xong trong 24h (baseline 31%)_ |
| 5 | **Offline proxy** | Metric đo được trên eval set trước khi ra mắt. | _Recall@5 trên lịch sử học tuần gần nhất_ |
| 6 | **Liên hệ offline ↔ online** | Bằng chứng proxy đi cùng chiều với online (lần thử trước, nghiên cứu). | _2 lần A/B trước: Recall@5 +3% ↔ completion +1.2%_ |
| 7 | **Guardrail** | Metric không được xấu đi. | _Độ đa dạng chủ đề, tỉ lệ bài quá khó, latency p95 < 200ms_ |
| 8 | **Ngưỡng 'đủ tốt'** | Mức tối thiểu để được A/B / ra mắt. | _Recall@5 ≥ baseline +5% và không slice nào giảm > 2%_ |

<details><summary><b>Khung output – copy vào file của bạn để điền</b></summary>

```markdown
# AI-1 · AI Objective & Quality Metric – <tên việc>

## Kết luận

<1–3 câu, có số liệu>

## Template

### Loại AI (chính) & loại theo khâu
<điền> — nguồn: <link / người / ngày>

### Mức tự chủ
<điền> — nguồn: <link / người / ngày>

### Output tốt là gì
<điền> — nguồn: <link / người / ngày>

### Online metric (chính)
<điền> — nguồn: <link / người / ngày>

### Offline proxy
<điền> — nguồn: <link / người / ngày>

### Liên hệ offline ↔ online
<điền> — nguồn: <link / người / ngày>

### Guardrail
<điền> — nguồn: <link / người / ngày>

### Ngưỡng 'đủ tốt'
<điền> — nguồn: <link / người / ngày>

## Eval (tự chấm)

| Tiêu chí | Điểm 1–5 | Bằng chứng |
|---|---|---|
| Định nghĩa 'tốt' rõ |  |  |
| Online metric gắn giá trị |  |  |
| Offline ↔ online |  |  |
| Guardrail & ngưỡng |  |  |

Điểm TB: __ · Thấp nhất: __ · PASS / CHƯA ĐẠT

## Việc cần PO quyết

- 
```

</details>

## B. Guide – làm từng bước

1. **Chọn loại AI.** Xác định loại AI để dùng đúng cột trong bảng tra cứu (AI-0).
2. **Viết 'output tốt' bằng lời.** Ngồi cùng DS xem 20–30 output thật hoặc giả định, ghi lại vì sao tốt / xấu. Đây là gốc của mọi metric.
3. **Chọn online metric.** Gắn với giá trị user / kinh doanh. Tránh metric dễ bị đẩy ảo (click thuần).
4. **Chọn offline proxy.** Metric đo được trên eval set; ghi bằng chứng nó đi cùng chiều online metric. Chưa có bằng chứng → ghi rõ là giả định.
5. **Đặt guardrail & ngưỡng.** Guardrail về chất lượng (đa dạng, an toàn), trải nghiệm (latency) và chi phí. Ngưỡng 'đủ tốt' quyết định cổng AI-3.

**⚠️ Lỗi hay gặp**

- Chỉ tối ưu click → gợi ý mồi câu, giá trị dài hạn giảm.
- Offline metric tăng nhưng online không đổi vì proxy không liên quan.
- Không có ngưỡng → tranh cãi 'thế này đã đủ chưa' lúc sắp ra mắt.

## C. Eval – chấm 1–5 (5 = Great)

2 và 4 là mức giữa. **PASS** khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Bằng chứng phải nằm ngay trong output (link, ảnh chụp, hoặc ghi người + ngày).

| # | Tiêu chí (cách kiểm) | 1 – Yếu | 3 – Đạt | 5 – Great |
|---|---|---|---|---|
| 1 | **Định nghĩa 'tốt' rõ** – kiểm: Trường 3 | Chung chung ('chính xác hơn') | Có mô tả | Mô tả + ví dụ tốt/xấu từ output thật |
| 2 | **Online metric gắn giá trị** – kiểm: Trường 4 | Không có / click thuần | Có metric | Gắn giá trị user, có baseline + nguồn |
| 3 | **Offline ↔ online** – kiểm: Trường 5, 6 | Không có proxy | Có proxy, chưa có bằng chứng | Có bằng chứng tương quan |
| 4 | **Guardrail & ngưỡng** – kiểm: Trường 7, 8 | Không có | Có guardrail | Guardrail chất lượng + latency + chi phí, ngưỡng bằng số |

## D. Resources

- [Rules of Machine Learning (Google, Martin Zinkevich)](https://developers.google.com/machine-learning/guides/rules-of-ml/) · _Guide_ – Bắt đầu bằng heuristic & pipeline vững; objective đo được; training-serving skew
- [People + AI Guidebook (Google PAIR)](https://pair.withgoogle.com/guidebook/) · _Guide_ – Thiết kế trải nghiệm AI: kỳ vọng user, lỗi, feedback, niềm tin
- [Your AI Product Needs Evals (Hamel Husain)](https://hamel.dev/blog/posts/evals/) · _Article_ – Xây eval theo tầng: unit test, chấm bằng người/LLM, A/B; đọc trace

<details><summary><b>E. Agent mode</b> (dành cho AI agent)</summary>

1. Đọc input từ SoT: Specs (problem statement), OKR, Dashboards (vị trí thật xem `operation/source-config.md`). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>`, không ước đoán.
2. Làm lần lượt các bước mục B; điền mục A theo khung output, mỗi trường ghi nguồn.
3. Viết Kết luận theo format: Output tốt = [định nghĩa]. Online metric: [x] (baseline [a]). Offline proxy: [y] – đã kiểm tương quan với online: [có/chưa]. Guardrail: [g].
4. Tự chấm mục C, mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.
5. Tiêu chí < 3 → làm lại bước liên quan, tối đa 2 vòng; vẫn < 3 → dừng, ghi lý do, chuyển DS / ML lead.
6. **Human gate:** PO và DS lead cùng chốt định nghĩa 'tốt' và ngưỡng; agent chỉ đề xuất.
7. Hoàn tất: ghi output vào SoT (Specs, AI Companion) và cập nhật trạng thái trong checklist của việc.

</details>
