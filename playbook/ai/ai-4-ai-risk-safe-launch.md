# AI-4 · AI Risk & Safe Launch

> 🤖 **AI Companion** – đọc [tổng quan](README.md) trước · **PIC:** DS / ML lead · **Timebox:** 3–5 ngày · **Làm cùng:** ML Eng, Risk, Security

## 🎯 Câu hỏi cần chốt

**AI có thể gây hại, sai lệch hay lộ dữ liệu ở đâu, và ra mắt thế nào để tắt được ngay khi có vấn đề?**

## ✅ Kết luận

_Format:_ [n] rủi ro AI, [m] đã có biện pháp. Ra mắt: shadow [x ngày] → canary [y%] → A/B. Kill switch: [cách]. Fallback: [z]. Sign-off: [ai, ngày].

_Ví dụ:_ 5 rủi ro AI, 5 đã có biện pháp. Ra mắt: shadow 3 ngày → canary 5% → A/B 14 ngày. Kill switch: flag reco_v3, on-call tắt < 5 phút. Fallback: luật giáo trình. Sign-off: Security 12/12.

## Bối cảnh

- **Why:** AI sai theo cách khó đoán và có thể sai hàng loạt. Rủi ro lớn nhất nằm ở memory, context lấy từ nguồn ngoài và tool có quyền ghi.
- **Khi nào dùng:** Báo sớm cùng Risk & Compliance Review khi chọn phương án; hoàn tất trước Release Readiness.
- **Input (đọc từ SoT):** Specs, AI Companion (AI-S), RAID – vị trí thật: [`operation/source-config.md`](../../operation/source-config.md)
- **Output (ghi vào SoT):** RAID, Decision Log, AI Companion

## Bảng tra cứu theo loại AI

| Khái niệm | Ranking | Prediction | Generation | Agent |
|---|---|---|---|---|
| **Rủi ro đặc trưng** | Filter bubble, popularity bias, nội dung nhạy cảm | Bias giữa nhóm user, quyết định khó giải thích, chặn nhầm | Nội dung có hại, sai sự thật, prompt injection qua tài liệu | Prompt injection, hành động sai không đảo ngược, lộ dữ liệu qua memory |
| **Ra mắt an toàn** | Shadow → canary → A/B (đủ lâu vượt novelty) | Shadow (chỉ chấm, không chặn) → % → A/B | Shadow → nội bộ → %; lọc output | Shadow → nội bộ → %; kill switch theo tool; người duyệt hành động quan trọng |

<details><summary><b>Thuật ngữ trong step này</b></summary>

- **AC:** Acceptance Criteria – điều kiện kiểm được (có/không) để nghiệm thu một user story.
- **A/B:** A/B test – chia user ngẫu nhiên thành nhóm cũ (A) và nhóm mới (B) để đo impact thật.
- **RAID:** SoT ghi Risks, Assumptions, Issues, Dependencies – mỗi dòng có owner và ngày xem lại.
- **Decision Log:** SoT ghi quyết định: nội dung, người quyết, lý do, phương án bị loại.
- **Slice:** Một nhóm con của dữ liệu (user mới, trình độ, loại query) cần đo riêng.
- **Feedback loop:** Output của model ảnh hưởng dữ liệu train lần sau, có thể tự củng cố sai lệch.
- **Prompt injection:** Nội dung từ bên ngoài (web, tài liệu, user) chứa lệnh điều khiển LLM / agent làm việc khác.
- **Canary:** Mở cho một nhóm rất nhỏ trước khi mở rộng.
- **Kill switch:** Công tắc tắt ngay tính năng / model khi có vấn đề.
- **Fallback:** Phương án trả về khi model / tool lỗi (luật đơn giản, bản cũ).

</details>

## A. Template output

| # | Trường | Mô tả / format | Ví dụ |
|---|---|---|---|
| 1 | **Output sai / có hại** | Ca output gây hại, sai sự thật, không phù hợp; biện pháp. | _Gợi ý bài quá khó cho user mới → chặn chênh > 1 trình độ_ |
| 2 | **Bias & công bằng** | Nhóm nào có thể bị đối xử kém hơn. | _User vùng ít dữ liệu bị gợi ý kém → theo dõi slice_ |
| 3 | **Dữ liệu cá nhân, memory, context** | Dữ liệu nào vào model / memory / context; lưu bao lâu; ai xem được. | _Lịch sử học 90 ngày, không đưa tên/email vào context_ |
| 4 | **Prompt injection & quyền tool (agent)** | Nội dung ngoài có thể điều khiển agent không; tool nào có quyền ghi; giới hạn. | _Tutor agent chỉ có tool đọc; không gửi tin thay user_ |
| 5 | **Feedback loop** | Model có tự củng cố lệch không (chỉ gợi ý cái đã phổ biến). | _Giữ 10% suất khám phá_ |
| 6 | **Shadow / canary / A-B** | Các bước ra mắt và thời gian. | _Shadow 3 ngày → 5% → A/B 50/50 14 ngày_ |
| 7 | **Kill switch & fallback** | Ai tắt được, mất bao lâu, tắt xong trả gì. | _Flag reco_v3 – on-call tắt < 5 phút → luật giáo trình_ |
| 8 | **Sign-off** | Risk / Legal / Security, ngày, điều kiện. | _Security – 12/12 – không thêm tool ghi_ |

<details><summary><b>Khung output – copy vào file của bạn để điền</b></summary>

```markdown
# AI-4 · AI Risk & Safe Launch – <tên việc>

## Kết luận

<1–3 câu, có số liệu>

## Template

### Output sai / có hại
<điền> — nguồn: <link / người / ngày>

### Bias & công bằng
<điền> — nguồn: <link / người / ngày>

### Dữ liệu cá nhân, memory, context
<điền> — nguồn: <link / người / ngày>

### Prompt injection & quyền tool (agent)
<điền> — nguồn: <link / người / ngày>

### Feedback loop
<điền> — nguồn: <link / người / ngày>

### Shadow / canary / A-B
<điền> — nguồn: <link / người / ngày>

### Kill switch & fallback
<điền> — nguồn: <link / người / ngày>

### Sign-off
<điền> — nguồn: <link / người / ngày>

## Eval (tự chấm)

| Tiêu chí | Điểm 1–5 | Bằng chứng |
|---|---|---|
| Phủ rủi ro AI |  |  |
| Biện pháp cụ thể |  |  |
| Ra mắt an toàn |  |  |
| Sign-off |  |  |

Điểm TB: __ · Thấp nhất: __ · PASS / CHƯA ĐẠT

## Việc cần PO quyết

- 
```

</details>

## B. Guide – làm từng bước

1. **Liệt kê rủi ro theo AI-S.** Đi qua từng khâu: output sai, bias, dữ liệu trong memory / context, prompt injection, quyền tool, feedback loop.
2. **Biện pháp cho từng rủi ro.** Chặn bằng luật, giới hạn quyền, lọc context, theo dõi slice; ghi vào RAID.
3. **Thiết kế ra mắt an toàn.** Shadow (chạy song song, không hiển thị) → canary nhỏ → A/B; mỗi bước có điều kiện dừng bằng số.
4. **Kill switch & fallback.** Thử tắt thật trên staging; ghi ai tắt được và mất bao lâu.
5. **Sign-off.** Gửi Risk / Legal / Security cùng 4.5; ghi điều kiện vào AC.

**⚠️ Lỗi hay gặp**

- Cho agent tool có quyền ghi khi chưa cần.
- Đưa dữ liệu cá nhân vào context / memory 'cho tiện'.
- Không thử kill switch trước khi ra mắt.

## C. Eval – chấm 1–5 (5 = Great)

2 và 4 là mức giữa. **PASS** khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Bằng chứng phải nằm ngay trong output (link, ảnh chụp, hoặc ghi người + ngày).

| # | Tiêu chí (cách kiểm) | 1 – Yếu | 3 – Đạt | 5 – Great |
|---|---|---|---|---|
| 1 | **Phủ rủi ro AI** – kiểm: Trường 1–5 | 1–2 loại | Phần lớn | Đủ 5 nhóm, gắn với khâu trong AI-S |
| 2 | **Biện pháp cụ thể** – kiểm: Mỗi rủi ro | Chung chung | Có biện pháp | Có biện pháp + cách theo dõi + đã vào RAID |
| 3 | **Ra mắt an toàn** – kiểm: Trường 6, 7 | Bật 100% | Có canary | Shadow → canary → A/B, kill switch đã thử |
| 4 | **Sign-off** – kiểm: Trường 8 | Không | Có miệng | Văn bản + điều kiện đã thành AC |

## D. Resources

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) · _Reference_ – Prompt injection, lộ dữ liệu, quyền quá rộng của agent…
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) · _Framework_ – Khung quản trị rủi ro AI: map, measure, manage
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) · _Paper_ – Ghi lại model dùng cho gì, đo thế nào, giới hạn ở đâu
- [People + AI Guidebook (Google PAIR)](https://pair.withgoogle.com/guidebook/) · _Guide_ – Thiết kế trải nghiệm AI: kỳ vọng user, lỗi, feedback, niềm tin

<details><summary><b>E. Agent mode</b> (dành cho AI agent)</summary>

1. Đọc input từ SoT: Specs, AI Companion (AI-S), RAID (vị trí thật xem `operation/source-config.md`). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>`, không ước đoán.
2. Làm lần lượt các bước mục B; điền mục A theo khung output, mỗi trường ghi nguồn.
3. Viết Kết luận theo format: [n] rủi ro AI, [m] đã có biện pháp. Ra mắt: shadow [x ngày] → canary [y%] → A/B. Kill switch: [cách]. Fallback: [z]. Sign-off: [ai, ngày].
4. Tự chấm mục C, mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.
5. Tiêu chí < 3 → làm lại bước liên quan, tối đa 2 vòng; vẫn < 3 → dừng, ghi lý do, chuyển DS / ML lead.
6. **Human gate:** Risk / Legal / Security sign-off bắt buộc; on-call nắm kill switch. Agent không được bỏ bước này.
7. Hoàn tất: ghi output vào SoT (RAID, Decision Log, AI Companion) và cập nhật trạng thái trong checklist của việc.

</details>
