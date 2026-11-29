# PM Pack – Product Development Playbook

Playbook phát triển sản phẩm cho Product Owner, chia **3 tầng: Strategy · Development · Operation**. 47 step, mỗi step có Câu hỏi cần chốt, Template, Guide, Eval 1–5, Resources và Agent mode. Dùng được với Claude Code ngay sau khi clone, hoặc làm trên Google Sheets / Excel / Lark.

**Xem online:** https://jackson-phuongnguyen.github.io/pm-pack/

## Bắt đầu nhanh với Claude

```bash
git clone https://github.com/jackson-phuongnguyen/pm-pack.git
cd pm-pack
claude
```

Claude tự đọc `CLAUDE.md` và có sẵn 5 lệnh:

| Lệnh | Làm gì |
|---|---|
| `/pm-start <mô tả việc>` | Phân loại việc vào đúng tầng / template, tạo `work/<ngày>-<tên>/` kèm checklist |
| `/pm-step <step>` | Làm 1 step: đọc guide → lấy dữ liệu → điền template → kết luận → tự chấm eval → cập nhật checklist |
| `/pm-review <file>` | Chấm output như reviewer theo rubric 1–5, chỉ ra việc cần sửa để PASS |
| `/pm-ai-eval` | Chạy cổng offline AI-3 (so baseline, slice, ca khó), ghi Eval Log |
| `/pm-loop <loop>` | Chạy 1 loop Operation, ghi Operation Log, soạn tin informed |

Lần đầu: điền [`operation/source-config.md`](operation/source-config.md) – dữ liệu nằm ở đâu, kết nối bằng gì, agent có quyền gì.

## 3 tầng

| Tầng | Stage | Dùng gì |
|---|---|---|
| **Strategy** | 1 Assessment & Discovery · 2 Strategy & Priority | [`templates/strategy`](templates/strategy.md) – đầu quý / khi đổi chiến lược. Initiative được duyệt → chạy bằng New Feature |
| **Development** | 3 Problem & Solution · 4 Testing & Experiment · 5 GTM & Growth | [`bug`](templates/bug.md) · [`small-improvement`](templates/small-improvement.md) · [`new-feature`](templates/new-feature.md) |
| **Operation** | 6 Monitor & Support · 7 Engage | [`operation/`](operation/README.md) – 5 loop chạy nền: Incident, Daily Pulse, Weekly Review, Release Follow-up, Business Review |

### Chọn đúng chỗ (dừng ở câu "Có" đầu tiên)

1. Đang ảnh hưởng nhiều user, tiền, hoặc sập flow chính ngay lúc này? → **Incident** loop
2. Việc lặp lại / theo dõi / báo cáo? → **Operation** loop
3. Thay đổi chiến lược, mở segment / mô hình / sản phẩm mới, lập kế hoạch quý? → **Strategy**
4. Có thứ gì chạy sai so với spec? → **Bug**
5. Làm khác hành vi user và ≤ 1 sprint? → **Small Improvement**
6. Còn lại (kể cả initiative từ Strategy) → **New Feature**

Overlay: đụng tiền, dữ liệu cá nhân hoặc khuyến mãi → bắt buộc Risk & Compliance Review.

### Có AI / ML? → AI Companion

File đi kèm mọi việc có AI – 4 loại theo output cuối: Ranking (RecSys, Search) · Prediction · Generation · Agent – tab đầu chọn Loại AI + Loại việc + Mức tự chủ là ra checklist, owner DS / ML lead, sống lâu hơn feature: [`templates/ai-companion`](templates/ai-companion.md) · hướng dẫn [`playbook/ai/`](playbook/ai/README.md).

| Tab | Câu hỏi |
|---|---|
| AI-1 Objective & Metric | Output tốt là gì, đo online / offline bằng gì? |
| AI-2 Eval Set | Đánh giá trên dữ liệu nào, ai chấm? |
| AI-S System Design | 5 khâu Understand → Retrieve → Infer → Act → Learn; harness, data, memory, context, ngân sách, fallback |
| AI-3 Offline Gate | Thắng baseline, không slice nào tệ đi? |
| AI-4 Risk & Safe Launch | Rủi ro AI, shadow / canary, kill switch |
| Eval Log | Mỗi lần chạy cổng 1 dòng |

Template chính có các dòng 🤖 là cổng – phải ĐẠT trong AI Companion mới đi tiếp.

## Cấu trúc repo

```
pm-pack/
├── CLAUDE.md              # hướng dẫn cho Claude
├── .claude/skills/        # /pm-start, /pm-step, /pm-review, /pm-ai-eval, /pm-loop
├── playbook/              # 47 step + playbook/ai/ (AI Companion) dạng markdown
├── templates/             # checklist theo loại việc + ai-companion: .md (Claude) + .xlsx (sheet)
├── operation/             # 5 loop: README, prompts/, source-config.md, operating-cadence.xlsx, operation-log.xlsx
├── library/               # 7 worksheet theo stage (.xlsx) – tra cứu / đào tạo
├── work/                  # việc đang làm: mỗi việc 1 thư mục
├── docs/                  # GitHub Pages (sinh tự động)
└── src/                   # nguồn nội dung + script build
```

## Không dùng Claude?

Tải file `.xlsx` trong `templates/` (mỗi việc copy 1 file), làm theo sheet **0-Checklist**; mỗi dòng có link tới tab step chứa Template, Guide, Eval. Import được vào Google Sheets / Excel / Lark.

## Sửa nội dung

`playbook/`, `templates/`, `operation/` (trừ `source-config.md`), `library/`, `docs/` được sinh từ `src/` – sửa ở `src/` rồi build lại:

| File | Nội dung |
|---|---|
| `src/stage1.py` … `stage7.py` | 47 step |
| `src/res.py` | Tài liệu học |
| `src/checklist.py` | Template theo loại việc & câu hỏi chọn |
| `src/ai.py` | AI Companion: 5 tab, khung 5 khâu, ma trận áp dụng, glossary AI |
| `src/loops.py` | 5 loop: input, prompt, output template, informed |
| `src/sot.py` | Danh sách source (dùng để tạo `source-config.md` lần đầu) |

```bash
pip install openpyxl
bash src/build.sh
```

`operation/source-config.md` và `work/` là phần team tự điền – build không ghi đè.
