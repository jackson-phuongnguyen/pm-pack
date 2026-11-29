# AI-2 · Eval Set & Judging

> 🤖 **AI Companion** – đọc [tổng quan](README.md) trước · **PIC:** DS / ML lead · **Timebox:** 1–2 tuần · **Làm cùng:** DS, Data Eng

## 🎯 Câu hỏi cần chốt

**Lấy dữ liệu đánh giá ở đâu, ai/cái gì chấm, bao nhiêu là đủ, và cập nhật thế nào?**

## ✅ Kết luận

_Format:_ Eval set v[n]: [số] mẫu từ [nguồn], phủ [các slice]. Chấm bằng [label / rater / LLM-judge – độ khớp với người: x%]. Cập nhật [nhịp].

_Ví dụ:_ Eval set v1: 25.000 lượt gợi ý của 5.000 user (2 tuần gần nhất, tách khỏi train), phủ user mới / 3 trình độ / học tối. Chấm bằng hành vi học xong. 30 ca khó từ ticket. Cập nhật hằng tháng qua Weekly Review.

## Bối cảnh

- **Why:** Eval set là thước đo duy nhất để biết thay đổi làm AI tốt lên hay tệ đi trước khi user thấy. Đây là tài sản sống lâu nhất của sản phẩm AI.
- **Khi nào dùng:** Sau khi chốt AI-1; mỗi khi có bug / sự cố AI (thêm ca lỗi); khi xuất hiện slice mới.
- **Input (đọc từ SoT):** Dashboards, Feedback, Traces / logs, Customer Interviews – vị trí thật: [`operation/source-config.md`](../../operation/source-config.md)
- **Output (ghi vào SoT):** AI Companion (Eval Log), Insights

## Bảng tra cứu theo loại AI

| Khái niệm | Ranking | Prediction | Generation | Agent |
|---|---|---|---|---|
| **Eval set** | Interaction lịch sử tách theo thời gian; query–kết quả có nhãn relevance | Mẫu có nhãn thật (ground truth), tách theo thời gian | Bộ input thật + output tham chiếu hoặc rubric | Bộ golden task nhiều bước + rubric |
| **Ai / cái gì chấm** | Hành vi user hoặc rater theo guideline | Nhãn thật (kết quả xảy ra sau đó) | Người chấm theo rubric + LLM-judge đã hiệu chỉnh | Người chấm theo rubric + kiểm tự động trạng thái cuối |
| **Ca khó điển hình** | User / item mới (cold start), query hiếm, zero-result | Lớp hiếm (class imbalance), ca sát ngưỡng | Câu hỏi ngoài phạm vi, cần trích nguồn, dễ hallucination | Task nhiều bước, tool lỗi, input có prompt injection |

<details><summary><b>Thuật ngữ trong step này</b></summary>

- **Edge case:** Tình huống bất thường / hiếm (mất mạng, tắt quyền, dữ liệu lạ…).
- **Eval set:** Bộ dữ liệu cố định để chấm chất lượng AI trước khi ra mắt; có phiên bản (v1, v2…).
- **Slice:** Một nhóm con của dữ liệu (user mới, trình độ, loại query) cần đo riêng.
- **Data leakage:** Dữ liệu đánh giá lọt vào dữ liệu train → điểm đẹp giả.

</details>

## A. Template output

| # | Trường | Mô tả / format | Ví dụ |
|---|---|---|---|
| 1 | **Nguồn dữ liệu** | Lấy mẫu từ đâu, giai đoạn nào; có tách khỏi dữ liệu train không. | _Lịch sử học 2 tuần gần nhất, tách theo thời gian (không trùng tập train)_ |
| 2 | **Kích thước & phiên bản** | Số mẫu; đặt tên phiên bản (v1, v2…). | _v1: 5.000 user, 25.000 lượt gợi ý_ |
| 3 | **Slice cần phủ** | Nhóm quan trọng phải đo riêng. | _User mới < 7 ngày · trình độ A1/B1/C1 · học buổi tối_ |
| 4 | **Cách chấm** | Label từ hành vi / rater theo guideline / LLM-judge; nếu LLM-judge: đã so với người bao nhiêu mẫu, khớp bao nhiêu %. | _Label = có học xong bài trong 24h_ |
| 5 | **Ca khó / ca lỗi đã biết** | Ca từng sai, edge case, ca nhạy cảm. | _30 ca 'gợi ý bài đã học' từ ticket tháng 11_ |
| 6 | **Quy trình cập nhật** | Khi nào thêm ca, ai duyệt, tăng phiên bản thế nào. | _Weekly Review thêm ca lỗi; DS duyệt; tăng version mỗi tháng_ |

<details><summary><b>Khung output – copy vào file của bạn để điền</b></summary>

```markdown
# AI-2 · Eval Set & Judging – <tên việc>

## Kết luận

<1–3 câu, có số liệu>

## Template

### Nguồn dữ liệu
<điền> — nguồn: <link / người / ngày>

### Kích thước & phiên bản
<điền> — nguồn: <link / người / ngày>

### Slice cần phủ
<điền> — nguồn: <link / người / ngày>

### Cách chấm
<điền> — nguồn: <link / người / ngày>

### Ca khó / ca lỗi đã biết
<điền> — nguồn: <link / người / ngày>

### Quy trình cập nhật
<điền> — nguồn: <link / người / ngày>

## Eval (tự chấm)

| Tiêu chí | Điểm 1–5 | Bằng chứng |
|---|---|---|
| Đại diện & không leakage |  |  |
| Phủ slice |  |  |
| Chấm đáng tin |  |  |
| Ca khó & cập nhật |  |  |

Điểm TB: __ · Thấp nhất: __ · PASS / CHƯA ĐẠT

## Việc cần PO quyết

- 
```

</details>

## B. Guide – làm từng bước

1. **Chọn nguồn & cách tách.** Mẫu phải giống traffic thật và không trùng dữ liệu train (tránh data leakage). Với agent: gom 30–100 task thật từ log / phỏng vấn.
2. **Xác định slice.** Liệt kê nhóm user / loại query / loại task quan trọng; mỗi slice đủ mẫu để đọc riêng.
3. **Chọn cách chấm.** Ưu tiên label từ hành vi (RecSys), rater theo guideline (Search), rubric + người chấm (Agent). Dùng LLM-judge thì phải so với người chấm ≥ 50 mẫu.
4. **Thêm ca khó.** Đưa ca lỗi đã biết, edge case, ca nhạy cảm vào một nhóm riêng – nhóm này phải luôn pass.
5. **Đóng băng phiên bản.** Đặt version, lưu link; ghi vào Eval Log. Mọi so sánh model phải dùng cùng version.

**⚠️ Lỗi hay gặp**

- Eval set trùng dữ liệu train → điểm đẹp giả.
- Chỉ đo số tổng, không đo slice → model mới tệ hẳn với user mới mà không ai thấy.
- Dùng LLM-judge mà không kiểm độ khớp với người.

## C. Eval – chấm 1–5 (5 = Great)

2 và 4 là mức giữa. **PASS** khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Bằng chứng phải nằm ngay trong output (link, ảnh chụp, hoặc ghi người + ngày).

| # | Tiêu chí (cách kiểm) | 1 – Yếu | 3 – Đạt | 5 – Great |
|---|---|---|---|---|
| 1 | **Đại diện & không leakage** – kiểm: Trường 1 | Không rõ nguồn | Nguồn rõ | Nguồn rõ + tách khỏi train, giải thích cách tách |
| 2 | **Phủ slice** – kiểm: Trường 3 | Không có slice | Có slice | Slice quan trọng đủ mẫu để đọc riêng |
| 3 | **Chấm đáng tin** – kiểm: Trường 4 | Không rõ cách chấm | Có cách chấm | Có guideline / độ khớp LLM-judge với người |
| 4 | **Ca khó & cập nhật** – kiểm: Trường 5, 6 | Không có | Có ca khó | Có ca khó + quy trình cập nhật + version |

## D. Resources

- [Your AI Product Needs Evals (Hamel Husain)](https://hamel.dev/blog/posts/evals/) · _Article_ – Xây eval theo tầng: unit test, chấm bằng người/LLM, A/B; đọc trace
- [Creating a LLM-as-a-Judge (Hamel Husain)](https://hamel.dev/blog/posts/llm-judge/) · _Article_ – Cách dùng LLM chấm điểm và hiệu chỉnh với người chấm
- [Introduction to Information Retrieval (Stanford)](https://nlp.stanford.edu/IR-book/) · _Book (free)_ – Đánh giá search: precision, recall, NDCG, relevance judgement

<details><summary><b>E. Agent mode</b> (dành cho AI agent)</summary>

1. Đọc input từ SoT: Dashboards, Feedback, Traces / logs, Customer Interviews (vị trí thật xem `operation/source-config.md`). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>`, không ước đoán.
2. Làm lần lượt các bước mục B; điền mục A theo khung output, mỗi trường ghi nguồn.
3. Viết Kết luận theo format: Eval set v[n]: [số] mẫu từ [nguồn], phủ [các slice]. Chấm bằng [label / rater / LLM-judge – độ khớp với người: x%]. Cập nhật [nhịp].
4. Tự chấm mục C, mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.
5. Tiêu chí < 3 → làm lại bước liên quan, tối đa 2 vòng; vẫn < 3 → dừng, ghi lý do, chuyển DS / ML lead.
6. **Human gate:** DS lead duyệt eval set & guideline chấm; PO duyệt danh sách slice.
7. Hoàn tất: ghi output vào SoT (AI Companion (Eval Log), Insights) và cập nhật trạng thái trong checklist của việc.

</details>
