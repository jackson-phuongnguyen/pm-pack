"""AI Companion – đi kèm mọi việc có AI/ML (RecSys, Search, LLM Agent, …)."""

AIR = {
    "rules_ml": ("Rules of Machine Learning (Google, Martin Zinkevich)", "Guide", "https://developers.google.com/machine-learning/guides/rules-of-ml/", "Bắt đầu bằng heuristic & pipeline vững; objective đo được; training-serving skew"),
    "pair": ("People + AI Guidebook (Google PAIR)", "Guide", "https://pair.withgoogle.com/guidebook/", "Thiết kế trải nghiệm AI: kỳ vọng user, lỗi, feedback, niềm tin"),
    "evals": ("Your AI Product Needs Evals (Hamel Husain)", "Article", "https://hamel.dev/blog/posts/evals/", "Xây eval theo tầng: unit test, chấm bằng người/LLM, A/B; đọc trace"),
    "llm_judge": ("Creating a LLM-as-a-Judge (Hamel Husain)", "Article", "https://hamel.dev/blog/posts/llm-judge/", "Cách dùng LLM chấm điểm và hiệu chỉnh với người chấm"),
    "discovery": ("System Design for Recommendations and Search (Eugene Yan)", "Article", "https://eugeneyan.com/writing/system-design-for-discovery/", "Offline vs online, retrieval vs ranking – khung chung cho RecSys & Search"),
    "llm_patterns": ("Patterns for Building LLM-based Systems (Eugene Yan)", "Article", "https://eugeneyan.com/writing/llm-patterns/", "Evals, RAG, guardrails, caching, defensive UX"),
    "agents": ("Building effective agents (Anthropic)", "Article", "https://www.anthropic.com/engineering/building-effective-agents", "Workflow vs agent; chọn mức phức tạp tối thiểu; thiết kế tool"),
    "context": ("Effective context engineering for AI agents (Anthropic)", "Article", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents", "Context là tài nguyên hữu hạn: chọn gì đưa vào, memory, ghi chú ngoài context"),
    "owasp_llm": ("OWASP Top 10 for LLM Applications", "Reference", "https://genai.owasp.org/llm-top-10/", "Prompt injection, lộ dữ liệu, quyền quá rộng của agent…"),
    "nist": ("NIST AI Risk Management Framework", "Framework", "https://www.nist.gov/itl/ai-risk-management-framework", "Khung quản trị rủi ro AI: map, measure, manage"),
    "ir_book": ("Introduction to Information Retrieval (Stanford)", "Book (free)", "https://nlp.stanford.edu/IR-book/", "Đánh giá search: precision, recall, NDCG, relevance judgement"),
    "model_cards": ("Model Cards for Model Reporting", "Paper", "https://arxiv.org/abs/1810.03993", "Ghi lại model dùng cho gì, đo thế nào, giới hạn ở đâu"),
}

# 5 khâu chung + phần xuyên suốt
PIPELINE = [
    ("1. Understand", "Hiểu input / bối cảnh thế nào?", "User & context features (lịch sử, thời gian, thiết bị)", "Query understanding: intent, sửa chính tả, đồng nghĩa", "Hiểu task, lập plan, ghép context"),
    ("2. Retrieve", "Lấy ứng viên từ đâu?", "Candidate generation", "Retrieval từ index (keyword / vector)", "RAG, đọc memory, chọn tool"),
    ("3. Infer", "Model chấm / sinh ra cái gì?", "Scoring / ranking", "Ranking", "LLM suy luận, sinh output"),
    ("4. Act / Present", "Trả gì cho user / hệ thống?", "Slot hiển thị, re-rank theo luật kinh doanh", "Trang kết quả, answer box", "Gọi tool, thực hiện hành động, trả lời"),
    ("5. Learn", "Học lại từ đâu?", "Click, convert, dwell → retrain", "Click, reformulation, nhãn rater", "Trace, feedback, ghi memory → cập nhật eval set"),
]
CROSS = [
    ("Orchestration / harness", "Pipeline cố định 1 lượt (RecSys, Search) hay vòng lặp agent: số bước tối đa, điều kiện dừng, khi nào chuyển cho người"),
    ("Data & state", "Schema input, feature, document, trạng thái task; định dạng log / trace"),
    ("Memory / persistence", "Lưu gì về user / phiên, bao lâu, ai xoá được (lịch sử, embedding, memory của agent)"),
    ("Context budget", "Mỗi request đưa vào những gì, giới hạn ra sao (feature, số candidate, token) và ưu tiên gì khi vượt"),
    ("Serving: latency & cost", "Ngân sách latency / chi phí cho từng khâu; cache; scale"),
    ("Fallback & versioning", "Model lỗi thì trả gì; phiên bản model / prompt / index / eval set đi cùng nhau"),
]

# Áp dụng theo loại việc: (tab id) -> {loại việc: mức}
APPLY = {
    "AI-1": {"New Feature": "Bắt buộc", "Small Improvement": "Xác nhận metric không đổi", "Bug": "–", "Strategy": "Sơ bộ", "Incident": "–"},
    "AI-2": {"New Feature": "Bắt buộc", "Small Improvement": "Bổ sung ca cho phần thay đổi", "Bug": "Thêm ca lỗi vào eval set", "Strategy": "Có data để làm eval set không?", "Incident": "Sau sự cố: thêm ca vào eval set"},
    "AI-S": {"New Feature": "Bắt buộc", "Small Improvement": "Cập nhật khâu bị đổi", "Bug": "Chẩn đoán lỗi ở khâu nào", "Strategy": "Ước chi phí / độ khó", "Incident": "–"},
    "AI-3": {"New Feature": "Bắt buộc", "Small Improvement": "Bắt buộc – không regression", "Bug": "Bắt buộc – ca lỗi pass, không regression", "Strategy": "–", "Incident": "Phải pass trước khi bật lại"},
    "AI-4": {"New Feature": "Bắt buộc", "Small Improvement": "Bắt buộc nếu đụng memory, context nguồn ngoài, tool có quyền ghi", "Bug": "Chỉ khi output có hại / lộ dữ liệu", "Strategy": "Rủi ro lớn ở mức chiến lược", "Incident": "Dùng kill switch / fallback đã thiết kế"},
}

STAGE = dict(num="AI", name="AI Companion", output="AI Companion", pic="DS / ML lead", freq="Theo feature & mỗi lần đổi model / prompt",
    desc="Đi kèm mọi việc có AI/ML. Trả lời 4 câu: output tốt là gì → đo được trước khi ra mắt không → ngoài đời có tốt thật không → giữ được chất lượng không.",
    stage_q="AI trong việc này đã đủ tốt và đủ an toàn để ra mắt / tiếp tục chưa?",
    decisions="Đạt – cho đi tiếp,Cần cải thiện,Dừng",
    steps=[
dict(id="AI-1", tab="AI-1 Objective & Metric", name="AI Objective & Quality Metric", timebox="2–3 ngày",
 q="Output tốt là gì, đo online bằng gì, đo offline bằng gì, và cái gì không được xấu đi?",
 concl="Output tốt = [định nghĩa]. Online metric: [x] (baseline [a]). Offline proxy: [y] – đã kiểm tương quan với online: [có/chưa]. Guardrail: [g].",
 why="Không định nghĩa 'tốt' trước thì không thể eval, không biết model mới hơn hay kém, và dễ tối ưu nhầm thứ dễ đo (click) thay vì giá trị thật.",
 when="Ngay sau Problem Definition của mọi việc có AI; khi đổi mục tiêu tối ưu của model.",
 inp="Specs (problem statement), OKR, Dashboards",
 out="Specs, AI Companion",
 tpl=[
  ("Loại AI", "RecSys / Search / LLM Agent / khác (ghi rõ).", "RecSys – gợi ý bài học tiếp theo"),
  ("Output tốt là gì", "Mô tả bằng lời từ góc nhìn user, có 2–3 ví dụ tốt và xấu.", "Bài gợi ý đúng trình độ, chưa học, user học xong ≥ 80%. Xấu: bài quá dễ, bài đã học"),
  ("Online metric (chính)", "Metric đo trên user thật, gắn với giá trị (không chỉ click).", "% bài gợi ý được học xong trong 24h (baseline 31%)"),
  ("Offline proxy", "Metric đo được trên eval set trước khi ra mắt.", "Recall@5 trên lịch sử học tuần gần nhất"),
  ("Liên hệ offline ↔ online", "Bằng chứng proxy đi cùng chiều với online (lần thử trước, nghiên cứu).", "2 lần A/B trước: Recall@5 +3% ↔ completion +1.2%"),
  ("Guardrail", "Metric không được xấu đi.", "Độ đa dạng chủ đề, tỉ lệ bài quá khó, latency p95 < 200ms"),
  ("Ngưỡng 'đủ tốt'", "Mức tối thiểu để được A/B / ra mắt.", "Recall@5 ≥ baseline +5% và không slice nào giảm > 2%"),
 ],
 steps=[
  ("Chọn loại AI", "Xác định loại AI để dùng đúng cột trong bảng tra cứu (AI-0)."),
  ("Viết 'output tốt' bằng lời", "Ngồi cùng DS xem 20–30 output thật hoặc giả định, ghi lại vì sao tốt / xấu. Đây là gốc của mọi metric."),
  ("Chọn online metric", "Gắn với giá trị user / kinh doanh. Tránh metric dễ bị đẩy ảo (click thuần)."),
  ("Chọn offline proxy", "Metric đo được trên eval set; ghi bằng chứng nó đi cùng chiều online metric. Chưa có bằng chứng → ghi rõ là giả định."),
  ("Đặt guardrail & ngưỡng", "Guardrail về chất lượng (đa dạng, an toàn), trải nghiệm (latency) và chi phí. Ngưỡng 'đủ tốt' quyết định cổng AI-3."),
 ],
 mistakes=["Chỉ tối ưu click → gợi ý mồi câu, giá trị dài hạn giảm.", "Offline metric tăng nhưng online không đổi vì proxy không liên quan.", "Không có ngưỡng → tranh cãi 'thế này đã đủ chưa' lúc sắp ra mắt."],
 rubric=[
  ("Định nghĩa 'tốt' rõ", "Trường 2", "Chung chung ('chính xác hơn')", "Có mô tả", "Mô tả + ví dụ tốt/xấu từ output thật"),
  ("Online metric gắn giá trị", "Trường 3", "Không có / click thuần", "Có metric", "Gắn giá trị user, có baseline + nguồn"),
  ("Offline ↔ online", "Trường 4, 5", "Không có proxy", "Có proxy, chưa có bằng chứng", "Có bằng chứng tương quan"),
  ("Guardrail & ngưỡng", "Trường 6, 7", "Không có", "Có guardrail", "Guardrail chất lượng + latency + chi phí, ngưỡng bằng số"),
 ],
 res=["rules_ml", "pair", "evals"],
 gate="PO và DS lead cùng chốt định nghĩa 'tốt' và ngưỡng; agent chỉ đề xuất.",
 lookup=[("Online metric", "Completion / convert / giá trị dài hạn", "Success rate, time to success, reformulation", "Task hoàn thành, escalation, chi phí / task"),
         ("Offline proxy", "Recall@K, NDCG@K, coverage", "NDCG, MRR, zero-result rate", "Task success, pass@k trên eval set"),
         ("Guardrail hay dùng", "Đa dạng, popularity bias, cold start", "Latency, zero-result, nội dung không phù hợp", "Hành động sai, lộ dữ liệu, chi phí, latency")]),

dict(id="AI-2", tab="AI-2 Eval Set", name="Eval Set & Judging", timebox="1–2 tuần",
 q="Lấy dữ liệu đánh giá ở đâu, ai/cái gì chấm, bao nhiêu là đủ, và cập nhật thế nào?",
 concl="Eval set v[n]: [số] mẫu từ [nguồn], phủ [các slice]. Chấm bằng [label / rater / LLM-judge – độ khớp với người: x%]. Cập nhật [nhịp].",
 why="Eval set là thước đo duy nhất để biết thay đổi làm AI tốt lên hay tệ đi trước khi user thấy. Đây là tài sản sống lâu nhất của sản phẩm AI.",
 when="Sau khi chốt AI-1; mỗi khi có bug / sự cố AI (thêm ca lỗi); khi xuất hiện slice mới.",
 inp="Dashboards, Feedback, Traces / logs, Customer Interviews",
 out="AI Companion (Eval Log), Insights",
 tpl=[
  ("Nguồn dữ liệu", "Lấy mẫu từ đâu, giai đoạn nào; có tách khỏi dữ liệu train không.", "Lịch sử học 2 tuần gần nhất, tách theo thời gian (không trùng tập train)"),
  ("Kích thước & phiên bản", "Số mẫu; đặt tên phiên bản (v1, v2…).", "v1: 5.000 user, 25.000 lượt gợi ý"),
  ("Slice cần phủ", "Nhóm quan trọng phải đo riêng.", "User mới < 7 ngày · trình độ A1/B1/C1 · học buổi tối"),
  ("Cách chấm", "Label từ hành vi / rater theo guideline / LLM-judge; nếu LLM-judge: đã so với người bao nhiêu mẫu, khớp bao nhiêu %.", "Label = có học xong bài trong 24h"),
  ("Ca khó / ca lỗi đã biết", "Ca từng sai, edge case, ca nhạy cảm.", "30 ca 'gợi ý bài đã học' từ ticket tháng 11"),
  ("Quy trình cập nhật", "Khi nào thêm ca, ai duyệt, tăng phiên bản thế nào.", "Weekly Review thêm ca lỗi; DS duyệt; tăng version mỗi tháng"),
 ],
 steps=[
  ("Chọn nguồn & cách tách", "Mẫu phải giống traffic thật và không trùng dữ liệu train (tránh data leakage). Với agent: gom 30–100 task thật từ log / phỏng vấn."),
  ("Xác định slice", "Liệt kê nhóm user / loại query / loại task quan trọng; mỗi slice đủ mẫu để đọc riêng."),
  ("Chọn cách chấm", "Ưu tiên label từ hành vi (RecSys), rater theo guideline (Search), rubric + người chấm (Agent). Dùng LLM-judge thì phải so với người chấm ≥ 50 mẫu."),
  ("Thêm ca khó", "Đưa ca lỗi đã biết, edge case, ca nhạy cảm vào một nhóm riêng – nhóm này phải luôn pass."),
  ("Đóng băng phiên bản", "Đặt version, lưu link; ghi vào Eval Log. Mọi so sánh model phải dùng cùng version."),
 ],
 mistakes=["Eval set trùng dữ liệu train → điểm đẹp giả.", "Chỉ đo số tổng, không đo slice → model mới tệ hẳn với user mới mà không ai thấy.", "Dùng LLM-judge mà không kiểm độ khớp với người."],
 rubric=[
  ("Đại diện & không leakage", "Trường 1", "Không rõ nguồn", "Nguồn rõ", "Nguồn rõ + tách khỏi train, giải thích cách tách"),
  ("Phủ slice", "Trường 3", "Không có slice", "Có slice", "Slice quan trọng đủ mẫu để đọc riêng"),
  ("Chấm đáng tin", "Trường 4", "Không rõ cách chấm", "Có cách chấm", "Có guideline / độ khớp LLM-judge với người"),
  ("Ca khó & cập nhật", "Trường 5, 6", "Không có", "Có ca khó", "Có ca khó + quy trình cập nhật + version"),
 ],
 res=["evals", "llm_judge", "ir_book"],
 gate="DS lead duyệt eval set & guideline chấm; PO duyệt danh sách slice.",
 lookup=[("Eval set", "Interaction lịch sử, tách holdout theo thời gian", "Bộ query–kết quả có nhãn relevance", "Bộ golden task + rubric"),
         ("Ai / cái gì chấm", "Hành vi user (click, học xong, convert)", "Rater theo guideline relevance", "Người chấm theo rubric + LLM-judge đã hiệu chỉnh"),
         ("Ca khó điển hình", "User mới (cold start), item mới, user ít tương tác", "Query hiếm (tail), zero-result, query mơ hồ", "Task nhiều bước, tool lỗi, input có prompt injection")]),

dict(id="AI-S", tab="AI-S System Design", name="AI System Design", timebox="1 tuần",
 q="Hệ thống AI gồm những khâu nào, mỗi khâu làm gì, đo gì, tốn bao nhiêu và lỗi thì xử lý ra sao?",
 concl="Pipeline [cố định / agent loop] gồm [các khâu]. Khâu rủi ro nhất: [x]. Ngân sách: latency p95 [a]ms, chi phí [b]/request. Fallback: [c].",
 why="Chia hệ thống thành khâu giúp biết đo ở đâu và debug ở đâu: chất lượng giảm là do lấy sai ứng viên, chấm sai hay hành động sai. Với agent, đây là nơi quyết định harness, memory và context.",
 when="Sau AI-2, trước Feasibility Review; mỗi khi thêm / đổi một khâu (model, tool, nguồn dữ liệu, memory).",
 inp="Specs, AI Companion (AI-1, AI-2)",
 out="Specs, AI Companion",
 tpl=[
  ("1. Understand", "Hiểu input / bối cảnh (feature, intent, plan).", "Trình độ, bài vừa học, giờ học thường ngày"),
  ("2. Retrieve", "Lấy ứng viên từ đâu, bao nhiêu.", "200 bài cùng trình độ chưa học (vector + luật)"),
  ("3. Infer", "Model chấm / sinh gì.", "Model ranking dự đoán xác suất học xong"),
  ("4. Act / Present", "Trả gì, luật kinh doanh nào áp sau model.", "Top 5, không quá 2 bài cùng chủ đề"),
  ("5. Learn", "Feedback nào quay về, retrain / cập nhật khi nào.", "Log học xong → retrain hằng tuần"),
  ("Orchestration / harness", "Pipeline 1 lượt hay agent loop (số bước tối đa, điều kiện dừng, chuyển người).", "Pipeline 1 lượt"),
  ("Data & state", "Schema input / feature / trạng thái; định dạng log / trace.", "Feature store: user_level, last_lessons; log recommend_served"),
  ("Memory / persistence", "Lưu gì, bao lâu, ai xoá được.", "Lịch sử học 90 ngày; user xoá được trong Cài đặt"),
  ("Context budget", "Đưa gì vào mỗi request, giới hạn bao nhiêu.", "Tối đa 50 bài gần nhất làm feature"),
  ("Latency & cost", "Ngân sách theo khâu.", "p95 < 200ms tổng; retrieve 50ms, rank 100ms"),
  ("Fallback & versioning", "Lỗi thì trả gì; version model / prompt / index / eval set.", "Lỗi → bài tiếp theo theo giáo trình; model v3 + eval set v1"),
 ],
 steps=[
  ("Vẽ 5 khâu", "Điền 5 khâu Understand → Learn; khâu nào không có thì ghi '–'. Dùng bảng tra cứu để biết khâu tương ứng với gì."),
  ("Chọn kiểu orchestration", "Ưu tiên pipeline / workflow cố định; chỉ dùng agent loop khi các bước thật sự không đoán trước được. Agent: ghi số bước tối đa, điều kiện dừng, khi nào chuyển người."),
  ("Thiết kế data, memory, context", "Schema, cái gì được lưu và xoá thế nào, cái gì được đưa vào mỗi request. Memory và context là chỗ dễ lộ dữ liệu – đánh dấu để AI-4 xem."),
  ("Đặt ngân sách & fallback", "Latency / chi phí cho từng khâu; mỗi khâu lỗi thì trả gì. Không có fallback = không được ra mắt."),
  ("Gắn metric cho từng khâu", "Mỗi khâu 1 metric để AI-3 đo riêng (vd recall của Retrieve, NDCG của Infer, tỉ lệ gọi tool đúng của Act)."),
 ],
 mistakes=["Dùng agent loop cho việc mà workflow cố định làm được → khó đo, đắt, khó debug.", "Không có fallback khi model / tool lỗi.", "Memory lưu mọi thứ, không có cách xoá."],
 rubric=[
  ("Đủ khâu", "Trường 1–5", "Chỉ mô tả model", "Có các khâu chính", "Đủ 5 khâu, mỗi khâu có metric riêng"),
  ("Orchestration hợp lý", "Trường 6", "Không nói", "Có chọn", "Có lý do chọn; agent có giới hạn bước & điều kiện dừng"),
  ("Data, memory, context an toàn", "Trường 7–9", "Không nói", "Có mô tả", "Có thời hạn lưu, cách xoá, giới hạn context"),
  ("Ngân sách & fallback", "Trường 10, 11", "Không có", "Có tổng", "Theo khâu + fallback + version đi cùng nhau"),
 ],
 res=["discovery", "agents", "context", "llm_patterns"],
 gate="ML / AI Eng lead duyệt thiết kế; PO duyệt phần memory (user được nhớ gì, xoá thế nào).",
 lookup=[("Orchestration", "Pipeline cố định 1 lượt", "Pipeline cố định 1 lượt", "Vòng lặp agent: plan → tool → quan sát"),
         ("Memory", "Lịch sử tương tác, embedding user", "Lịch sử tìm kiếm, cá nhân hoá", "Ngắn hạn (phiên) + dài hạn (qua phiên)"),
         ("Context", "Context features", "Bối cảnh query / phiên", "System prompt, retrieval, memory, tool result – theo ngân sách token"),
         ("Metric theo khâu", "Recall (Retrieve), NDCG (Infer)", "Recall (Retrieve), NDCG / MRR (Infer)", "Chọn tool đúng (Act), task success (tổng)")]),

dict(id="AI-3", tab="AI-3 Offline Gate", name="Baseline & Offline Eval Gate", timebox="2–5 ngày / lần",
 q="Trên eval set, phiên bản mới có thắng baseline và không làm slice nào tệ đi không?",
 concl="Model/prompt [vX] trên eval set [vN]: [metric] = [a] vs baseline [b] ([+/-x%]). Slice tệ nhất: [s] ([y%]). Ca khó: [k/n] pass. → [ĐẠT / CHƯA ĐẠT] ngưỡng AI-1.",
 why="Cổng này chặn phiên bản kém trước khi tới user. Không so với baseline đơn giản thì không biết AI có đáng chi phí không.",
 when="Trước mọi A/B hoặc release có thay đổi model / prompt / tool / dữ liệu; sau khi sửa bug AI.",
 inp="AI Companion (eval set, ngưỡng AI-1)",
 out="AI Companion (Eval Log), Decision Log",
 tpl=[
  ("Baseline", "Phương án đơn giản / phiên bản đang chạy.", "Bài tiếp theo theo giáo trình (luật)"),
  ("Phiên bản thử", "Model / prompt / index / tool version.", "Ranking v3"),
  ("Eval set version", "Phải giống nhau khi so.", "v1"),
  ("Metric chính", "Kết quả mới vs baseline.", "Recall@5 0.42 vs 0.36 (+17%)"),
  ("Metric theo khâu", "Từ AI-S.", "Retrieve recall@200 0.91 · Rank NDCG@5 0.38"),
  ("Theo slice", "Slice tệ nhất và mức thay đổi.", "User mới −1% (trong ngưỡng 2%)"),
  ("Ca khó", "Số ca pass / tổng.", "29/30"),
  ("Chi phí & latency", "So với ngân sách AI-S.", "p95 170ms, OK"),
  ("Kết luận cổng", "Đạt / chưa đạt + lý do.", "Đạt – cho phép A/B"),
 ],
 steps=[
  ("Chạy baseline", "Luôn có baseline đơn giản (luật, popularity, BM25, prompt đơn giản) chạy trên cùng eval set."),
  ("Chạy phiên bản mới", "Cùng eval set version; ghi version model / prompt / tool."),
  ("Đọc theo slice & theo khâu", "Không dừng ở số tổng; tìm slice tệ nhất; nếu kém, chỉ ra khâu gây ra (AI-S)."),
  ("Kiểm ca khó", "Nhóm ca khó / ca lỗi đã biết phải pass; ca fail ghi lý do."),
  ("Quyết định & ghi Eval Log", "So với ngưỡng AI-1 → Đạt / Chưa đạt; ghi 1 dòng vào Eval Log."),
 ],
 mistakes=["So hai phiên bản trên hai eval set khác nhau.", "Không có baseline đơn giản → không biết AI có đáng không.", "Bỏ qua slice nhỏ quan trọng (user mới)."],
 rubric=[
  ("Có baseline", "Trường 1", "Không có", "Có baseline", "Baseline đơn giản + phiên bản đang chạy"),
  ("So sánh công bằng", "Trường 3", "Khác eval set", "Cùng eval set", "Cùng version, ghi đủ version các thành phần"),
  ("Đọc slice & khâu", "Trường 5, 6", "Chỉ số tổng", "Có slice", "Có slice + khâu gây lỗi khi kém"),
  ("Quyết định theo ngưỡng", "Trường 9 + Eval Log", "Cảm tính", "Có so ngưỡng", "So ngưỡng AI-1 + đã ghi Eval Log"),
 ],
 res=["evals", "rules_ml", "discovery"],
 gate="DS lead xác nhận kết quả; PO quyết cho A/B / release.",
 lookup=[("Baseline đơn giản", "Popularity / luật giáo trình", "BM25 / ranking hiện tại", "Prompt đơn giản / quy trình thủ công"),
         ("Metric offline", "Recall@K, NDCG@K, coverage", "NDCG, MRR, zero-result rate", "Task success, pass@k, tỉ lệ gọi tool đúng")]),

dict(id="AI-4", tab="AI-4 Risk & Safe Launch", name="AI Risk & Safe Launch", timebox="3–5 ngày",
 q="AI có thể gây hại, sai lệch hay lộ dữ liệu ở đâu, và ra mắt thế nào để tắt được ngay khi có vấn đề?",
 concl="[n] rủi ro AI, [m] đã có biện pháp. Ra mắt: shadow [x ngày] → canary [y%] → A/B. Kill switch: [cách]. Fallback: [z]. Sign-off: [ai, ngày].",
 why="AI sai theo cách khó đoán và có thể sai hàng loạt. Rủi ro lớn nhất nằm ở memory, context lấy từ nguồn ngoài và tool có quyền ghi.",
 when="Báo sớm cùng Risk & Compliance Review khi chọn phương án; hoàn tất trước Release Readiness.",
 inp="Specs, AI Companion (AI-S), RAID",
 out="RAID, Decision Log, AI Companion",
 tpl=[
  ("Output sai / có hại", "Ca output gây hại, sai sự thật, không phù hợp; biện pháp.", "Gợi ý bài quá khó cho user mới → chặn chênh > 1 trình độ"),
  ("Bias & công bằng", "Nhóm nào có thể bị đối xử kém hơn.", "User vùng ít dữ liệu bị gợi ý kém → theo dõi slice"),
  ("Dữ liệu cá nhân, memory, context", "Dữ liệu nào vào model / memory / context; lưu bao lâu; ai xem được.", "Lịch sử học 90 ngày, không đưa tên/email vào context"),
  ("Prompt injection & quyền tool (agent)", "Nội dung ngoài có thể điều khiển agent không; tool nào có quyền ghi; giới hạn.", "Tutor agent chỉ có tool đọc; không gửi tin thay user"),
  ("Feedback loop", "Model có tự củng cố lệch không (chỉ gợi ý cái đã phổ biến).", "Giữ 10% suất khám phá"),
  ("Shadow / canary / A-B", "Các bước ra mắt và thời gian.", "Shadow 3 ngày → 5% → A/B 50/50 14 ngày"),
  ("Kill switch & fallback", "Ai tắt được, mất bao lâu, tắt xong trả gì.", "Flag reco_v3 – on-call tắt < 5 phút → luật giáo trình"),
  ("Sign-off", "Risk / Legal / Security, ngày, điều kiện.", "Security – 12/12 – không thêm tool ghi"),
 ],
 steps=[
  ("Liệt kê rủi ro theo AI-S", "Đi qua từng khâu: output sai, bias, dữ liệu trong memory / context, prompt injection, quyền tool, feedback loop."),
  ("Biện pháp cho từng rủi ro", "Chặn bằng luật, giới hạn quyền, lọc context, theo dõi slice; ghi vào RAID."),
  ("Thiết kế ra mắt an toàn", "Shadow (chạy song song, không hiển thị) → canary nhỏ → A/B; mỗi bước có điều kiện dừng bằng số."),
  ("Kill switch & fallback", "Thử tắt thật trên staging; ghi ai tắt được và mất bao lâu."),
  ("Sign-off", "Gửi Risk / Legal / Security cùng 4.5; ghi điều kiện vào AC."),
 ],
 mistakes=["Cho agent tool có quyền ghi khi chưa cần.", "Đưa dữ liệu cá nhân vào context / memory 'cho tiện'.", "Không thử kill switch trước khi ra mắt."],
 rubric=[
  ("Phủ rủi ro AI", "Trường 1–5", "1–2 loại", "Phần lớn", "Đủ 5 nhóm, gắn với khâu trong AI-S"),
  ("Biện pháp cụ thể", "Mỗi rủi ro", "Chung chung", "Có biện pháp", "Có biện pháp + cách theo dõi + đã vào RAID"),
  ("Ra mắt an toàn", "Trường 6, 7", "Bật 100%", "Có canary", "Shadow → canary → A/B, kill switch đã thử"),
  ("Sign-off", "Trường 8", "Không", "Có miệng", "Văn bản + điều kiện đã thành AC"),
 ],
 res=["owasp_llm", "nist", "model_cards", "pair"],
 gate="Risk / Legal / Security sign-off bắt buộc; on-call nắm kill switch. Agent không được bỏ bước này.",
 lookup=[("Rủi ro đặc trưng", "Filter bubble, popularity bias, gợi ý nội dung nhạy cảm", "Kết quả không phù hợp, thao túng ranking", "Prompt injection, hành động sai, lộ dữ liệu qua memory / context"),
         ("Ra mắt an toàn", "Shadow → canary → A/B (chạy đủ lâu vượt novelty effect)", "Shadow → interleaving → %", "Shadow → nhóm nội bộ → %; kill switch theo tool")]),
    ],
)

CONCL_EX = {
 "AI-1": "Output tốt = bài đúng trình độ, chưa học, user học xong. Online: % bài gợi ý học xong trong 24h (baseline 31%). Offline: Recall@5 – 2 lần A/B trước đi cùng chiều. Guardrail: đa dạng chủ đề, latency p95 < 200ms.",
 "AI-2": "Eval set v1: 25.000 lượt gợi ý của 5.000 user (2 tuần gần nhất, tách khỏi train), phủ user mới / 3 trình độ / học tối. Chấm bằng hành vi học xong. 30 ca khó từ ticket. Cập nhật hằng tháng qua Weekly Review.",
 "AI-S": "Pipeline cố định 5 khâu: lấy 200 bài cùng trình độ → model ranking → top 5 có luật đa dạng. Khâu rủi ro nhất: Retrieve với user mới. Ngân sách p95 200ms. Fallback: bài tiếp theo theo giáo trình.",
 "AI-3": "Ranking v3 trên eval set v1: Recall@5 0.42 vs 0.36 (+17%). Slice tệ nhất: user mới −1% (trong ngưỡng). Ca khó 29/30 pass. → ĐẠT, cho phép A/B.",
 "AI-4": "5 rủi ro AI, 5 đã có biện pháp. Ra mắt: shadow 3 ngày → canary 5% → A/B 14 ngày. Kill switch: flag reco_v3, on-call tắt < 5 phút. Fallback: luật giáo trình. Sign-off: Security 12/12.",
}
COLLAB = {"AI-1": "PO + DS", "AI-2": "DS, Data Eng", "AI-S": "ML / AI Eng, DS", "AI-3": "DS, ML Eng", "AI-4": "ML Eng, Risk, Security"}

RACI = [
    ("PO", "Định nghĩa 'tốt' (AI-1), chọn slice, quyết A/B / ra mắt", "A"),
    ("DS lead", "Eval set, cách chấm, chạy & đọc offline gate", "R"),
    ("ML / AI Eng", "System design, serving, fallback, kill switch", "R"),
    ("Data Eng", "Pipeline dữ liệu, logging, feature store", "C"),
    ("Risk / Legal / Security", "Sign-off AI-4", "C (sign-off bắt buộc)"),
    ("Design", "Trải nghiệm khi AI sai, cách hiển thị độ tin cậy", "C"),
]

EVAL_LOG_COLS = ["Ngày", "Chạy bởi", "Loại việc (NF / SI / Bug / Incident)", "Phiên bản model / prompt / tool", "Eval set version", "Baseline",
                 "Metric chính (mới vs baseline)", "Slice tệ nhất", "Ca khó pass / tổng", "Latency / chi phí", "Kết quả cổng", "Người duyệt", "Link chi tiết"]
EVAL_LOG_EX = ["2026-12-10", "DS – Lan", "NF", "Ranking v3", "v1", "Luật giáo trình", "Recall@5 0.42 vs 0.36 (+17%)", "User mới −1%", "29/30", "p95 170ms", "ĐẠT", "PO Minh", "https://…"]

GLOSSARY_AI = [
 ("Eval set", "Bộ dữ liệu cố định để chấm chất lượng AI trước khi ra mắt; có phiên bản (v1, v2…)."),
 ("Golden set", "Eval set có đáp án / nhãn chuẩn do người xác nhận."),
 ("Offline eval", "Đánh giá trên eval set, chưa đưa cho user thật."),
 ("Online eval", "Đánh giá trên user thật (A/B, canary)."),
 ("Offline proxy", "Metric offline dùng thay cho metric online; phải có bằng chứng đi cùng chiều."),
 ("Baseline", "Phương án đơn giản hoặc phiên bản đang chạy để so sánh."),
 ("Slice", "Một nhóm con của dữ liệu (user mới, trình độ, loại query) cần đo riêng."),
 ("Data leakage", "Dữ liệu đánh giá lọt vào dữ liệu train → điểm đẹp giả."),
 ("Drift", "Dữ liệu hoặc hành vi thật thay đổi so với lúc train → chất lượng giảm dần."),
 ("Training-serving skew", "Feature lúc train khác lúc chạy thật → model chạy kém hơn eval."),
 ("Recall@K", "Trong K kết quả đầu, lấy được bao nhiêu % thứ đúng."),
 ("Precision@K", "Trong K kết quả đầu, bao nhiêu % là đúng."),
 ("NDCG", "Điểm chất lượng thứ tự: kết quả đúng nằm càng cao càng tốt (0–1)."),
 ("MRR", "Trung bình nghịch đảo vị trí của kết quả đúng đầu tiên."),
 ("Coverage", "Tỉ lệ item trong kho được gợi ý ít nhất một lần."),
 ("Cold start", "User hoặc item mới, chưa có dữ liệu để model dựa vào."),
 ("Popularity bias", "Model chỉ gợi ý thứ đã phổ biến, item mới / ít người dùng bị lép vế."),
 ("Feedback loop", "Output của model ảnh hưởng dữ liệu train lần sau, có thể tự củng cố sai lệch."),
 ("Candidate generation", "Bước lấy nhanh vài trăm ứng viên trước khi ranking kỹ."),
 ("Re-rank", "Sắp xếp lại kết quả sau model theo luật kinh doanh / đa dạng."),
 ("Feature store", "Nơi lưu & phục vụ feature dùng chung cho train và chạy thật."),
 ("Embedding", "Biểu diễn dạng vector của user / item / văn bản để so độ giống."),
 ("Vector search", "Tìm theo độ giống của embedding thay vì từ khoá."),
 ("BM25", "Thuật toán tìm theo từ khoá cổ điển, hay dùng làm baseline cho search."),
 ("Zero-result rate", "Tỉ lệ truy vấn không có kết quả nào."),
 ("Reformulation", "User sửa lại query ngay sau khi tìm – dấu hiệu kết quả chưa tốt."),
 ("Interleaving", "Trộn kết quả của 2 ranker trong cùng một danh sách để so nhanh hơn A/B."),
 ("Novelty effect", "User tương tác nhiều với cái mới lúc đầu rồi giảm – A/B phải chạy đủ lâu."),
 ("RAG", "Retrieval-Augmented Generation – lấy tài liệu liên quan đưa vào context để LLM trả lời."),
 ("LLM-as-judge", "Dùng LLM chấm output theo rubric; phải hiệu chỉnh với người chấm."),
 ("pass@k", "Tỉ lệ task thành công khi được thử tối đa k lần."),
 ("Hallucination", "LLM tạo ra thông tin sai nhưng trông hợp lý."),
 ("Prompt injection", "Nội dung từ bên ngoài (web, tài liệu, user) chứa lệnh điều khiển LLM / agent làm việc khác."),
 ("Context window", "Lượng token tối đa LLM đọc được trong một lần gọi."),
 ("Token", "Đơn vị văn bản LLM xử lý; quyết định chi phí và giới hạn context."),
 ("Harness", "Phần code điều phối quanh model: vòng lặp agent, gọi tool, điều kiện dừng, xử lý lỗi."),
 ("Agent loop", "Vòng lặp model tự quyết bước tiếp theo: lập plan → gọi tool → quan sát → lặp."),
 ("Tool call", "Agent gọi một chức năng bên ngoài (API, tìm kiếm, ghi dữ liệu)."),
 ("Agent memory", "Thông tin agent lưu lại: ngắn hạn trong phiên, dài hạn qua các phiên."),
 ("Context engineering", "Chọn và sắp xếp thông tin đưa vào context window cho mỗi lần gọi model."),
 ("Trace", "Bản ghi từng bước agent / pipeline đã làm, dùng để debug và chấm."),
 ("Shadow mode", "Chạy phiên bản mới song song với bản cũ nhưng không hiển thị cho user, để so sánh."),
 ("Canary", "Mở cho một nhóm rất nhỏ trước khi mở rộng."),
 ("Kill switch", "Công tắc tắt ngay tính năng / model khi có vấn đề."),
 ("Fallback", "Phương án trả về khi model / tool lỗi (luật đơn giản, bản cũ)."),
 ("Model card", "Tài liệu ngắn mô tả model dùng cho gì, đo thế nào, giới hạn ở đâu."),
]


# ===== Phân loại MECE theo output cuối user nhận =====
AI_TYPES = ["Ranking", "Prediction", "Generation", "Agent"]
AUTONOMY = ["Gợi ý – người quyết", "Tự động 1 bước", "Tự động nhiều bước"]
CLASSIFY = [
    ("Ranking", "Danh sách được xếp thứ tự", "RecSys (không query), Search (có query), feed, gợi ý sản phẩm", "Recall@K, NDCG, MRR"),
    ("Prediction", "Một nhãn hoặc một con số cho mỗi input", "Fraud, churn, credit score, phân loại intent, forecasting, OCR / trích xuất", "Precision / Recall, AUC, MAE"),
    ("Generation", "Nội dung mới (text, ảnh, audio)", "Chatbot trả lời, tóm tắt, viết copy, câu trả lời RAG", "Điểm rubric (người / LLM-judge), tỉ lệ đúng sự thật"),
    ("Agent", "Chuỗi hành động nhiều bước, gọi tool, thay đổi trạng thái hệ thống", "Trợ lý thực hiện task, agentic workflow", "Task success, pass@k, tỉ lệ chọn tool đúng"),
]
CLASSIFY_RULE = ("Chọn theo output CUỐI user nhận được → mỗi sản phẩm đúng 1 loại chính. Sản phẩm ghép (vd agentic search = Ranking + Generation + Agent): "
                 "loại chính = output cuối; loại của từng khâu ghi ở AI-S và đo theo metric của loại đó.")

PIPELINE = [
    ("1. Understand", "Hiểu input / bối cảnh thế nào?", "Query / user understanding, context features", "Tạo feature từ input (giao dịch, hồ sơ)", "Hiểu yêu cầu, chọn hướng trả lời", "Hiểu task, lập plan, ghép context"),
    ("2. Retrieve", "Lấy ứng viên / thông tin từ đâu?", "Candidate generation / retrieval từ index", "Thường không có; hoặc lấy lịch sử liên quan", "RAG: lấy tài liệu liên quan", "RAG, đọc memory, chọn tool"),
    ("3. Infer", "Model chấm / sinh ra cái gì?", "Scoring / ranking", "Dự đoán nhãn / số", "LLM sinh nội dung", "LLM suy luận, quyết định bước tiếp"),
    ("4. Act / Present", "Trả gì cho user / hệ thống?", "Danh sách hiển thị, re-rank theo luật", "Áp ngưỡng → hành động (chặn, duyệt, cảnh báo)", "Hiển thị nội dung, lọc output", "Gọi tool, thực hiện hành động, trả lời"),
    ("5. Learn", "Học lại từ đâu?", "Click, convert → retrain", "Nhãn thật về sau → retrain", "Feedback, user sửa lại → cập nhật eval / prompt", "Trace, feedback, ghi memory → cập nhật eval set"),
]
CROSS[0] = ("Orchestration / harness", "Pipeline cố định 1 lượt (Ranking, Prediction, phần lớn Generation) hay vòng lặp agent: số bước tối đa, điều kiện dừng, khi nào chuyển cho người")

LOOKUP = {
 "AI-1": [("Online metric", "Completion / convert / giá trị dài hạn; search: success rate, reformulation", "Tỉ lệ bắt đúng (vd fraud chặn được), chi phí do sai", "Tỉ lệ user dùng / chấp nhận output, tỉ lệ phải sửa lại", "Task hoàn thành, escalation, chi phí / task"),
          ("Offline proxy", "Recall@K, NDCG@K, MRR, coverage", "Precision / Recall tại ngưỡng, AUC, MAE (forecast)", "Điểm rubric (người / LLM-judge), tỉ lệ đúng sự thật", "Task success, pass@k trên eval set"),
          ("Guardrail hay dùng", "Đa dạng, popularity bias, zero-result, latency", "Bias giữa nhóm user, tỉ lệ chặn nhầm", "Nội dung có hại, sai sự thật, độ dài, chi phí", "Hành động sai, lộ dữ liệu, chi phí, latency")],
 "AI-2": [("Eval set", "Interaction lịch sử tách theo thời gian; query–kết quả có nhãn relevance", "Mẫu có nhãn thật (ground truth), tách theo thời gian", "Bộ input thật + output tham chiếu hoặc rubric", "Bộ golden task nhiều bước + rubric"),
          ("Ai / cái gì chấm", "Hành vi user hoặc rater theo guideline", "Nhãn thật (kết quả xảy ra sau đó)", "Người chấm theo rubric + LLM-judge đã hiệu chỉnh", "Người chấm theo rubric + kiểm tự động trạng thái cuối"),
          ("Ca khó điển hình", "User / item mới (cold start), query hiếm, zero-result", "Lớp hiếm (class imbalance), ca sát ngưỡng", "Câu hỏi ngoài phạm vi, cần trích nguồn, dễ hallucination", "Task nhiều bước, tool lỗi, input có prompt injection")],
 "AI-S": [("Orchestration", "Pipeline 1 lượt: candidate → ranking → re-rank", "Pipeline 1 lượt: feature → model → ngưỡng → hành động", "1 lần gọi hoặc chuỗi cố định (RAG → sinh → kiểm)", "Vòng lặp agent: plan → tool → quan sát"),
          ("Memory", "Lịch sử tương tác, embedding", "Lịch sử feature của user / giao dịch", "Lịch sử hội thoại trong phiên", "Ngắn hạn (phiên) + dài hạn (qua phiên)"),
          ("Context", "Context features, số candidate", "Feature tại thời điểm dự đoán", "System prompt, tài liệu retrieval – theo ngân sách token", "System prompt, retrieval, memory, tool result – theo ngân sách token"),
          ("Metric theo khâu", "Recall (Retrieve), NDCG (Infer)", "AUC / precision (Infer), độ trễ feature", "Recall tài liệu (Retrieve), rubric (Infer)", "Chọn tool đúng (Act), task success (tổng)")],
 "AI-3": [("Baseline đơn giản", "Popularity / luật / BM25 / ranking hiện tại", "Luật nghiệp vụ / model hiện tại", "Prompt đơn giản / mẫu cố định / bản hiện tại", "Workflow cố định / quy trình thủ công"),
          ("Metric offline", "Recall@K, NDCG, MRR, coverage", "Precision / Recall, AUC, MAE, calibration", "Điểm rubric, tỉ lệ sai sự thật", "Task success, pass@k, tỉ lệ chọn tool đúng")],
 "AI-4": [("Rủi ro đặc trưng", "Filter bubble, popularity bias, nội dung nhạy cảm", "Bias giữa nhóm user, quyết định khó giải thích, chặn nhầm", "Nội dung có hại, sai sự thật, prompt injection qua tài liệu", "Prompt injection, hành động sai không đảo ngược, lộ dữ liệu qua memory"),
          ("Ra mắt an toàn", "Shadow → canary → A/B (đủ lâu vượt novelty)", "Shadow (chỉ chấm, không chặn) → % → A/B", "Shadow → nội bộ → %; lọc output", "Shadow → nội bộ → %; kill switch theo tool; người duyệt hành động quan trọng")],
}
for _s in STAGE["steps"]:
    _s["lookup"] = LOOKUP[_s["id"]]
    if _s["id"] == "AI-1":
        _s["tpl"][0] = ("Loại AI (chính) & loại theo khâu", "Ranking / Prediction / Generation / Agent – chọn theo output CUỐI user nhận; sản phẩm ghép thì ghi thêm loại của từng khâu.", "Ranking – gợi ý bài học tiếp theo (không có khâu Generation)")
        _s["tpl"].insert(1, ("Mức tự chủ", "Gợi ý – người quyết / Tự động 1 bước / Tự động nhiều bước.", "Gợi ý – user tự chọn bài"))

# ===== Checklist chi tiết: (gate, việc, loại AI áp dụng, loại việc áp dụng) =====
NF, SI, BUG, ST, INC = "New Feature", "Small Improvement", "Bug", "Strategy", "Incident"
ALL_T = "Tất cả"
ITEMS = [
 ("AI-1", "Viết định nghĩa 'output tốt' kèm ví dụ tốt / xấu", ALL_T, [NF, SI, ST]),
 ("AI-1", "Chọn online metric gắn giá trị (không chỉ click)", ALL_T, [NF, ST]),
 ("AI-1", "Chọn offline proxy + bằng chứng đi cùng chiều online", ALL_T, [NF, SI]),
 ("AI-1", "Đặt guardrail & ngưỡng 'đủ tốt' bằng số", ALL_T, [NF, SI]),
 ("AI-1", "Định nghĩa 'liên quan' cho từng vị trí trong danh sách", "Ranking", [NF]),
 ("AI-1", "Chọn ngưỡng quyết định & chi phí khi sai (chặn nhầm vs bỏ sót)", "Prediction", [NF, SI]),
 ("AI-1", "Viết rubric chất lượng: đúng sự thật, đúng giọng, đủ ý", "Generation", [NF, SI]),
 ("AI-1", "Định nghĩa task thành công & khi nào phải chuyển cho người", "Agent", [NF, SI]),
 ("AI-2", "Chọn nguồn dữ liệu, tách khỏi dữ liệu train (chống leakage)", ALL_T, [NF, ST]),
 ("AI-2", "Liệt kê slice quan trọng, đủ mẫu cho từng slice", ALL_T, [NF, SI]),
 ("AI-2", "Thêm nhóm ca khó / ca lỗi đã biết (Bug, Incident: thêm ca vừa gặp)", ALL_T, [NF, SI, BUG, INC]),
 ("AI-2", "Đặt version eval set & quy trình cập nhật", ALL_T, [NF, SI, BUG, INC]),
 ("AI-2", "Nhãn relevance: từ hành vi hoặc rater theo guideline", "Ranking", [NF]),
 ("AI-2", "Nhãn thật (ground truth) & xử lý lớp hiếm (class imbalance)", "Prediction", [NF]),
 ("AI-2", "Rubric + LLM-judge đã so với người chấm (≥ 50 mẫu)", "Generation, Agent", [NF, SI]),
 ("AI-2", "30–100 golden task nhiều bước, có ca tool lỗi & prompt injection", "Agent", [NF]),
 ("AI-S", "Điền 5 khâu, mỗi khâu 1 metric (Bug: chỉ ra khâu gây lỗi)", ALL_T, [NF, SI, BUG, ST]),
 ("AI-S", "Ngân sách latency / chi phí theo khâu", ALL_T, [NF, SI, ST]),
 ("AI-S", "Fallback khi model lỗi + version model / prompt / index / eval set", ALL_T, [NF, SI]),
 ("AI-S", "Memory: lưu gì, bao lâu, user xoá thế nào", ALL_T, [NF, SI]),
 ("AI-S", "Candidate generation + re-rank & luật kinh doanh", "Ranking", [NF, SI]),
 ("AI-S", "Feature pipeline, chống training-serving skew", "Prediction", [NF, SI]),
 ("AI-S", "Context / RAG: nguồn, giới hạn token, trích dẫn", "Generation, Agent", [NF, SI]),
 ("AI-S", "Harness: số bước tối đa, điều kiện dừng; danh sách tool & quyền", "Agent", [NF, SI]),
 ("AI-3", "Chạy baseline đơn giản trên cùng eval set version", ALL_T, [NF, SI, BUG, INC]),
 ("AI-3", "So metric chính với ngưỡng AI-1; đọc theo slice & theo khâu", ALL_T, [NF, SI, BUG, INC]),
 ("AI-3", "Ca khó / ca lỗi đều pass, không regression", ALL_T, [NF, SI, BUG, INC]),
 ("AI-3", "Ghi 1 dòng Eval Log", ALL_T, [NF, SI, BUG, INC]),
 ("AI-3", "Precision / Recall tại ngưỡng & calibration", "Prediction", [NF, SI, BUG]),
 ("AI-3", "Tỉ lệ sai sự thật / hallucination", "Generation, Agent", [NF, SI, BUG]),
 ("AI-3", "Tỉ lệ chọn tool đúng, số bước trung bình, chi phí / task", "Agent", [NF, SI, BUG]),
 ("AI-4", "Liệt kê rủi ro theo khâu AI-S, biện pháp vào RAID (Bug: chỉ khi output có hại / lộ dữ liệu)", ALL_T, [NF, SI, BUG, ST]),
 ("AI-4", "Shadow → canary → A/B, điều kiện dừng bằng số", ALL_T, [NF, SI]),
 ("AI-4", "Kill switch đã thử + fallback (Incident: dùng ngay)", ALL_T, [NF, SI, INC]),
 ("AI-4", "Sign-off Risk / Legal / Security", ALL_T, [NF, SI]),
 ("AI-4", "Popularity bias / filter bubble, nội dung nhạy cảm", "Ranking", [NF]),
 ("AI-4", "Bias giữa nhóm user; giải thích được quyết định", "Prediction", [NF, SI]),
 ("AI-4", "Nội dung có hại, sai sự thật, bản quyền; lọc output", "Generation", [NF, SI]),
 ("AI-4", "Prompt injection, quyền tool tối thiểu, người duyệt hành động không đảo ngược", "Agent", [NF, SI]),
 ("AI-4", "Mức tự chủ ≠ 'Gợi ý': giám sát tự động, giới hạn hành động, rollback", "TỰ ĐỘNG", [NF, SI]),
]

GLOSSARY_AI += [
 ("Ranking (loại AI)", "AI tạo ra danh sách xếp thứ tự – RecSys, Search, feed."),
 ("Prediction (loại AI)", "AI tạo ra 1 nhãn hoặc 1 con số cho mỗi input – fraud, churn, forecast, OCR."),
 ("Generation (loại AI)", "AI tạo ra nội dung mới – trả lời, tóm tắt, viết copy."),
 ("Agent (loại AI)", "AI thực hiện chuỗi hành động nhiều bước, gọi tool, thay đổi trạng thái hệ thống."),
 ("Mức tự chủ", "AI chỉ gợi ý (người quyết), tự động 1 bước, hay tự động nhiều bước."),
 ("Precision", "Trong những gì AI nói là 'đúng / có', bao nhiêu % thật sự đúng."),
 ("Recall", "Trong tất cả trường hợp thật sự 'đúng / có', AI bắt được bao nhiêu %."),
 ("AUC", "Điểm 0.5–1 đo model tách 2 lớp tốt cỡ nào, không phụ thuộc ngưỡng."),
 ("MAE", "Mean Absolute Error – sai số tuyệt đối trung bình của dự đoán số."),
 ("Calibration", "Xác suất model đưa ra khớp với thực tế (nói 80% thì đúng ~80%)."),
 ("Class imbalance", "Một lớp rất hiếm so với lớp còn lại (vd fraud) – cần đo riêng lớp hiếm."),
 ("Ground truth", "Nhãn đúng thật sự, dùng để chấm model."),
]
for _s in STAGE["steps"]:
    if _s["id"] == "AI-1":
        _map = {"Trường 2": "Trường 3", "Trường 3": "Trường 4", "Trường 4, 5": "Trường 5, 6", "Trường 6, 7": "Trường 7, 8"}
        _s["rubric"] = [(c, _map.get(k, k), a, b, g) for c, k, a, b, g in _s["rubric"]]
