# Glossary

Thuật ngữ dùng trong playbook. Mỗi file step cũng có mục *Thuật ngữ trong step này*.

| Thuật ngữ | Nghĩa |
|---|---|
| **A/B** | A/B test – chia user ngẫu nhiên thành nhóm cũ (A) và nhóm mới (B) để đo impact thật. |
| **AC** | Acceptance Criteria – điều kiện kiểm được (có/không) để nghiệm thu một user story. |
| **Activation** | Tỉ lệ user mới làm được hành động cốt lõi lần đầu (chạm tới giá trị). |
| **Agent (loại AI)** | AI thực hiện chuỗi hành động nhiều bước, gọi tool, thay đổi trạng thái hệ thống. |
| **Agent loop** | Vòng lặp model tự quyết bước tiếp theo: lập plan → gọi tool → quan sát → lặp. |
| **Agent memory** | Thông tin agent lưu lại: ngắn hạn trong phiên, dài hạn qua các phiên. |
| **Aha moment** | Khoảnh khắc user cảm nhận giá trị lần đầu; hành động gắn mạnh với retention. |
| **AUC** | Điểm 0.5–1 đo model tách 2 lớp tốt cỡ nào, không phụ thuộc ngưỡng. |
| **Baseline** | Phương án đơn giản hoặc phiên bản đang chạy để so sánh. |
| **BM25** | Thuật toán tìm theo từ khoá cổ điển, hay dùng làm baseline cho search. |
| **CAC** | Customer Acquisition Cost – chi phí để có 1 user mới. |
| **Calibration** | Xác suất model đưa ra khớp với thực tế (nói 80% thì đúng ~80%). |
| **Canary** | Mở cho một nhóm rất nhỏ trước khi mở rộng. |
| **Candidate generation** | Bước lấy nhanh vài trăm ứng viên trước khi ranking kỹ. |
| **Capacity** | Lượng thời gian thực team có (đã trừ nghỉ, họp, support). |
| **Class imbalance** | Một lớp rất hiếm so với lớp còn lại (vd fraud) – cần đo riêng lớp hiếm. |
| **Cohort** | Nhóm user bắt đầu cùng thời điểm; retention cohort theo dõi nhóm đó qua thời gian. |
| **Cold start** | User hoặc item mới, chưa có dữ liệu để model dựa vào. |
| **Context engineering** | Chọn và sắp xếp thông tin đưa vào context window cho mỗi lần gọi model. |
| **Context window** | Lượng token tối đa LLM đọc được trong một lần gọi. |
| **Coverage** | Tỉ lệ item trong kho được gợi ý ít nhất một lần. |
| **Crash-free** | Tỉ lệ phiên dùng app không bị crash. |
| **CSAT** | Customer Satisfaction – điểm hài lòng sau một lần tương tác/sử dụng. |
| **DACI** | Vai trò trong quyết định: Driver, Approver, Contributors, Informed. |
| **Data leakage** | Dữ liệu đánh giá lọt vào dữ liệu train → điểm đẹp giả. |
| **Decision Log** | SoT ghi quyết định: nội dung, người quyết, lý do, phương án bị loại. |
| **DoD** | Definition of Done – tiêu chí chung để coi một việc là xong. |
| **Drift** | Dữ liệu hoặc hành vi thật thay đổi so với lúc train → chất lượng giảm dần. |
| **E2E** | End-to-end test – test cả luồng từ đầu tới cuối như user thật. |
| **Edge case** | Tình huống bất thường / hiếm (mất mạng, tắt quyền, dữ liệu lạ…). |
| **Embedding** | Biểu diễn dạng vector của user / item / văn bản để so độ giống. |
| **Enablement** | Chuẩn bị cho team nội bộ (CS, Ops…) đủ kiến thức để hỗ trợ user. |
| **Eval set** | Bộ dữ liệu cố định để chấm chất lượng AI trước khi ra mắt; có phiên bản (v1, v2…). |
| **Fallback** | Phương án trả về khi model / tool lỗi (luật đơn giản, bản cũ). |
| **Feature flag** | Công tắc bật/tắt tính năng không cần release lại – dùng để rollout dần và rollback nhanh. |
| **Feature store** | Nơi lưu & phục vụ feature dùng chung cho train và chạy thật. |
| **Feedback loop** | Output của model ảnh hưởng dữ liệu train lần sau, có thể tự củng cố sai lệch. |
| **Funnel** | Chuỗi bước user đi qua (thấy → bấm → làm → hoàn thành); đo tỉ lệ rơi ở mỗi bước. |
| **Generation (loại AI)** | AI tạo ra nội dung mới – trả lời, tóm tắt, viết copy. |
| **Go/No-go** | Quyết định chính thức có release hay không. |
| **Golden set** | Eval set có đáp án / nhãn chuẩn do người xác nhận. |
| **Ground truth** | Nhãn đúng thật sự, dùng để chấm model. |
| **Growth loop** | Cơ chế user cũ tạo ra user mới / quay lại (vd mời bạn), khác funnel một chiều. |
| **Guardrail** | Metric không được xấu đi khi tối ưu metric chính (vd tỉ lệ tắt thông báo, khiếu nại). |
| **Hallucination** | LLM tạo ra thông tin sai nhưng trông hợp lý. |
| **Harness** | Phần code điều phối quanh model: vòng lặp agent, gọi tool, điều kiện dừng, xử lý lỗi. |
| **Human gate** | Điểm chỉ con người được quyết; agent chỉ đề xuất. |
| **Hypothesis** | Giả thuyết: Nếu [thay đổi] thì [metric] [tăng/giảm] vì [lý do]. |
| **ICE** | Cách chấm ưu tiên nhanh: Impact × Confidence × Ease. |
| **Idempotency** | Gọi lại nhiều lần vẫn chỉ tạo ra một kết quả (chống trùng khi retry). |
| **Input metric** | Metric đòn bẩy team tác động trực tiếp được, cộng lại tạo nên North Star. |
| **Interleaving** | Trộn kết quả của 2 ranker trong cùng một danh sách để so nhanh hơn A/B. |
| **JTBD** | Jobs-to-be-Done – 'việc' user muốn hoàn thành: Khi [tình huống], tôi muốn [động cơ], để [kết quả]. |
| **Kill switch** | Công tắc tắt ngay tính năng / model khi có vấn đề. |
| **KR** | Key Result – kết quả đo được của một Objective (outcome, không phải output). |
| **LLM-as-judge** | Dùng LLM chấm output theo rubric; phải hiệu chỉnh với người chấm. |
| **MAE** | Mean Absolute Error – sai số tuyệt đối trung bình của dự đoán số. |
| **MAU** | Monthly Active Users – số user hoạt động trong tháng. |
| **MDE** | Minimum Detectable Effect – mức thay đổi nhỏ nhất experiment có thể phát hiện; quyết định sample size. |
| **Model card** | Tài liệu ngắn mô tả model dùng cho gì, đo thế nào, giới hạn ở đâu. |
| **MRR** | Trung bình nghịch đảo vị trí của kết quả đúng đầu tiên. |
| **MTTR** | Mean Time To Recovery – thời gian trung bình để khắc phục sự cố. |
| **Mức tự chủ** | AI chỉ gợi ý (người quyết), tự động 1 bước, hay tự động nhiều bước. |
| **NDCG** | Điểm chất lượng thứ tự: kết quả đúng nằm càng cao càng tốt (0–1). |
| **Non-goals** | Những việc chủ động KHÔNG làm trong phạm vi này. |
| **North Star** | North Star Metric (NSM) – 1 metric chính phản ánh giá trị user nhận được, dẫn tới doanh thu. |
| **Novelty effect** | User tương tác nhiều với cái mới lúc đầu rồi giảm – A/B phải chạy đủ lâu. |
| **NPS** | Net Promoter Score – mức sẵn sàng giới thiệu sản phẩm (−100 tới 100). |
| **NSM** | North Star Metric – xem North Star. |
| **Offline eval** | Đánh giá trên eval set, chưa đưa cho user thật. |
| **Offline proxy** | Metric offline dùng thay cho metric online; phải có bằng chứng đi cùng chiều. |
| **OKR** | Objectives & Key Results – mục tiêu định tính + 2–4 kết quả đo được. |
| **Online eval** | Đánh giá trên user thật (A/B, canary). |
| **Outcome** | Thay đổi về hành vi / kết quả (vd retention tăng) – khác Output là thứ làm ra (vd ra mắt tính năng). |
| **p-value** | Xác suất thấy kết quả như vậy nếu thật ra không có khác biệt; thường cần < 0.05. |
| **p95** | 95% request nhanh hơn mức này – đo độ chậm của nhóm user chịu ảnh hưởng nhiều. |
| **pass@k** | Tỉ lệ task thành công khi được thử tối đa k lần. |
| **PMF** | Product-Market Fit – sản phẩm thật sự đáp ứng nhu cầu của một nhóm user đủ lớn; dấu hiệu rõ nhất là retention đi ngang. |
| **Popularity bias** | Model chỉ gợi ý thứ đã phổ biến, item mới / ít người dùng bị lép vế. |
| **Positioning** | Định vị: sản phẩm tốt nhất ở điều gì, cho ai, so với giải pháp thay thế nào. |
| **Postmortem** | Phân tích sau sự cố (không đổ lỗi): timeline, nguyên nhân gốc, action phòng tránh. |
| **PRD** | Product Requirements Document – tài liệu mô tả vấn đề, giải pháp, metric, user story, AC. |
| **Precision** | Trong những gì AI nói là 'đúng / có', bao nhiêu % thật sự đúng. |
| **Precision@K** | Trong K kết quả đầu, bao nhiêu % là đúng. |
| **Prediction (loại AI)** | AI tạo ra 1 nhãn hoặc 1 con số cho mỗi input – fraud, churn, forecast, OCR. |
| **Product Health** | SoT tổng hợp sức khoẻ sản phẩm định kỳ: PMF, adoption, chất lượng, bất thường. |
| **Prompt injection** | Nội dung từ bên ngoài (web, tài liệu, user) chứa lệnh điều khiển LLM / agent làm việc khác. |
| **Prototype** | Bản mô phỏng (thường Figma) để test trước khi code. |
| **QA** | Quality Assurance – kiểm thử chất lượng. |
| **RACI** | Ai Responsible (làm), Accountable (chịu trách nhiệm), Consulted (được hỏi), Informed (được báo). |
| **RAG** | Retrieval-Augmented Generation – lấy tài liệu liên quan đưa vào context để LLM trả lời. |
| **RAID** | SoT ghi Risks, Assumptions, Issues, Dependencies – mỗi dòng có owner và ngày xem lại. |
| **Ranking (loại AI)** | AI tạo ra danh sách xếp thứ tự – RecSys, Search, feed. |
| **Re-rank** | Sắp xếp lại kết quả sau model theo luật kinh doanh / đa dạng. |
| **Recall** | Trong tất cả trường hợp thật sự 'đúng / có', AI bắt được bao nhiêu %. |
| **Recall@K** | Trong K kết quả đầu, lấy được bao nhiêu % thứ đúng. |
| **Reformulation** | User sửa lại query ngay sau khi tìm – dấu hiệu kết quả chưa tốt. |
| **Regression** | Test lại phần cũ để chắc thay đổi mới không làm hỏng. |
| **Retention** | Tỉ lệ user còn dùng sau một khoảng thời gian (vd M1 = sau 1 tháng). |
| **RICE** | Cách chấm ưu tiên: Reach × Impact × Confidence ÷ Effort. |
| **Roadmap** | Kế hoạch làm gì khi nào; nên chia Now / Next / Later và gắn outcome. |
| **Rollback** | Quay lại trạng thái trước (tắt flag / bản cũ) khi có lỗi. |
| **Rollout** | Mở tính năng dần theo % user (1% → 10% → 50% → 100%). |
| **Sample size** | Số user cần cho mỗi nhóm để kết quả A/B đáng tin. |
| **Sean Ellis** | Khảo sát PMF: hỏi 'bạn thất vọng thế nào nếu không dùng được sản phẩm nữa'; ≥ 40% 'rất thất vọng' là có PMF. |
| **Segment** | Nhóm user có đặc điểm chung (nghề nghiệp, hành vi, khu vực…). |
| **Sev1** | Mức nghiêm trọng cao nhất: sai tiền, lộ dữ liệu, sập flow chính diện rộng. |
| **Severity** | Mức nghiêm trọng của bug / sự cố: Sev1 (nặng nhất) → Sev4. |
| **Shadow mode** | Chạy phiên bản mới song song với bản cũ nhưng không hiển thị cho user, để so sánh. |
| **Slice** | Một nhóm con của dữ liệu (user mới, trình độ, loại query) cần đo riêng. |
| **SoT** | Source of Truth – nơi lưu chính thức của một loại thông tin (xem operation/source-config.md). |
| **Spike** | Thử nghiệm kỹ thuật ngắn, có timebox, để giảm điều chưa chắc chắn. |
| **Sprint** | Chu kỳ làm việc cố định (thường 2 tuần) với một mục tiêu chung. |
| **SRM** | Sample Ratio Mismatch – nhóm chia không đúng tỉ lệ dự kiến → kết quả A/B không tin được. |
| **Token** | Đơn vị văn bản LLM xử lý; quyết định chi phí và giới hạn context. |
| **Tool call** | Agent gọi một chức năng bên ngoài (API, tìm kiếm, ghi dữ liệu). |
| **Trace** | Bản ghi từng bước agent / pipeline đã làm, dùng để debug và chấm. |
| **Tracking** | Gắn event để đo hành vi user trong sản phẩm. |
| **Training-serving skew** | Feature lúc train khác lúc chạy thật → model chạy kém hơn eval. |
| **UAT** | User Acceptance Testing – người nghiệp vụ / PO nghiệm thu với kịch bản thực tế. |
| **Usability test** | Quan sát 5 user thật tự làm task trên prototype / bản build để tìm chỗ khó dùng. |
| **User story** | Mô tả nhu cầu dạng 'Là [user], tôi muốn [việc], để [lợi ích]'. |
| **Vector search** | Tìm theo độ giống của embedding thay vì từ khoá. |
| **Velocity** | Lượng việc (points) team hoàn thành trung bình mỗi sprint. |
| **WoW** | Week over Week – so với cùng kỳ tuần trước. |
| **Zero-result rate** | Tỉ lệ truy vấn không có kết quả nào. |