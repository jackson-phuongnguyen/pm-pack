# Source Config

Mỗi loại thông tin chỉ có 1 nơi lưu. **Claude đọc file này để biết lấy dữ liệu ở đâu** – điền cột Tool, Link, Cách kết nối, Quyền agent, Owner khi setup.

- Cách kết nối: `API` / `Connector (MCP)` / `Export định kỳ` / `Thủ công`
- Quyền agent: `Read` / `Read-write` / `Không`
- Dữ liệu nhạy cảm = Có → agent chỉ đọc bản đã ẩn danh, không ghi.

| Nhóm | Source | Chứa gì | Tool | Link | Cách kết nối | Quyền agent | Nhạy cảm? | Owner | Loop đọc | Loop ghi |
|---|---|---|---|---|---|---|---|---|---|---|
| RAW | **Bug** | Bug & sự cố: mô tả, severity, owner, trạng thái |  |  |  |  |  | QA / PO | Incident, Weekly Review | Incident |
| RAW | **Feedback** | Feedback thô từ CS ticket, in-app, store review, social |  |  |  |  |  | PO + CS | Weekly Review | – |
| RAW | **Ideas** | Ý tưởng / cơ hội chưa đánh giá, từ mọi nguồn |  |  |  |  |  | PO | – | – |
| RAW | **Dashboards** | Link dashboard gốc: NSM, funnel, retention, error rate |  |  |  |  |  | Data + PO | Incident, Daily Pulse, Release Follow-up | – |
| RAW | **Traces** | Log / trace từng request của hệ thống AI (retrieval, ranking, các bước agent, tool call) |  |  |  |  |  | ML / AI Eng | Weekly Review | – |
| RAW | **Market & Competitors** | Benchmark đối thủ, giải pháp thay thế, tin thị trường |  |  |  |  |  | PO | Business Review | – |
| TRACKER | **Strategy** | Vision, chẩn đoán, strategic bets, non-goals, North Star |  |  |  |  |  | Head of Product | – | Business Review |
| TRACKER | **OKR** | Objective, KR, baseline, target, confidence hàng tuần |  |  |  |  |  | Head of Product | Daily Pulse, Weekly Review, Release Follow-up, Business Review | Weekly Review |
| TRACKER | **Product Health** | Đánh giá định kỳ: PMF, adoption, chất lượng, bất thường |  |  |  |  |  | PO | Business Review | Daily Pulse, Release Follow-up |
| TRACKER | **Roadmap** | Now / Next / Later gắn outcome |  |  |  |  |  | PO | Business Review | Business Review |
| TRACKER | **Backlog** | Item đã chấm điểm ưu tiên (RICE), quyết định làm / sau / bỏ |  |  |  |  |  | PO | Weekly Review | Weekly Review |
| TRACKER | **RAID** | Risks, Assumptions, Issues, Dependencies – owner & ngày xem lại |  |  |  |  |  | PO | Incident, Weekly Review, Business Review | Incident, Weekly Review |
| TRACKER | **Tasks** | Link board quản lý task – Jira / Linear / Asana… (không chép lại) |  |  |  |  |  | Eng lead + PO | Weekly Review | – |
| TRACKER | **Decision Log** | Quyết định: nội dung, người quyết, lý do, phương án bị loại |  |  |  |  |  | PO | Business Review | Release Follow-up |
| TRACKER | **GTM Updates** | Positioning, launch plan, campaign, enablement |  |  |  |  |  | PO + Marketing | – | Release Follow-up |
| TRACKER | **Experiments** | Danh sách A/B test: thiết kế, trạng thái, kết quả, bài học |  |  |  |  |  | PO + Data | Daily Pulse, Release Follow-up | Release Follow-up |
| TRACKER | **AI Companion** | Eval set, Eval Log, phiên bản model / prompt / tool của các feature có AI |  |  |  |  |  | DS / ML lead | Daily Pulse, Weekly Review | Weekly Review |
| TRACKER | **Releases** | Changelog: cái gì ra mắt khi nào, % rollout, log quyết định |  |  |  |  |  | PO + Eng | Incident, Release Follow-up | – |
| ENGAGEMENT | **Customer Interviews** | Ghi chép / snapshot từng buổi phỏng vấn user & prospect |  |  |  |  |  | PO | Weekly Review | – |
| ENGAGEMENT | **Insights** | Insight đã tổng hợp, có bằng chứng & trích dẫn |  |  |  |  |  | PO | – | Weekly Review |
| ENGAGEMENT | **Meeting Minutes** | Biên bản họp với stakeholder, action items |  |  |  |  |  | PO | – | Business Review |
| ENGAGEMENT | **Stakeholders** | Stakeholder map, nhịp & kênh giao tiếp từng người |  |  |  |  |  | PO | – | – |
| SPECS | **Product Area 1** | PRD, design, tracking plan của khu vực sản phẩm 1 (đổi tên theo khu vực thật) |  |  |  |  |  | PO phụ trách | Release Follow-up | – |
| SPECS | **Product Area 2** | PRD, design, tracking plan của khu vực sản phẩm 2 (đổi tên theo khu vực thật) |  |  |  |  |  | PO phụ trách | Release Follow-up | – |
| SPECS | **Product Area 3** | PRD, design, tracking plan của khu vực sản phẩm 3 (thêm dòng nếu cần) |  |  |  |  |  | PO phụ trách | Release Follow-up | – |