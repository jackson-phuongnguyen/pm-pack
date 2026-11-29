<div align="center">

# PM Pack

**Playbook phát triển sản phẩm cho Product Owner và AI agent**

3 tầng · 7 stage · 47 step · 4 template · 5 loop vận hành · AI Companion

[![Xem online](https://img.shields.io/badge/Xem_online-GitHub_Pages-2563eb?style=for-the-badge)](https://jackson-phuongnguyen.github.io/pm-pack/)
[![Claude Code](https://img.shields.io/badge/Claude_Code-sẵn_sàng-d97706?style=for-the-badge)](#-bắt-đầu-trong-1-phút)
[![Sheet](https://img.shields.io/badge/Excel_·_Google_Sheets_·_Lark-dùng_được-16a34a?style=for-the-badge)](templates/README.md)

</div>

Mỗi step có đủ 6 phần: **Câu hỏi cần chốt → Template → Guide từng bước → Eval 1–5 → Resources → Agent mode**. PO mới làm theo được ngay, agent tự làm và tự chấm được, lead review theo cùng một rubric.

---

## 🚀 Bắt đầu trong 1 phút

```bash
git clone https://github.com/jackson-phuongnguyen/pm-pack.git
cd pm-pack
claude
```

Rồi gõ ví dụ: `/pm-start thêm lộ trình học cá nhân hoá cho user mới`

| Lệnh | Làm gì |
|---|---|
| `/pm-start <mô tả việc>` | Phân loại vào đúng tầng / template, tạo `work/<ngày>-<tên>/` kèm checklist |
| `/pm-step <step>` | Làm 1 step: đọc guide → lấy dữ liệu → điền template → kết luận → tự chấm eval |
| `/pm-review <file>` | Chấm output như reviewer độc lập theo rubric 1–5, chỉ ra việc cần sửa để PASS |
| `/pm-ai-eval` | Chạy cổng offline AI-3 (so baseline, slice, ca khó), ghi Eval Log |
| `/pm-loop <loop>` | Chạy 1 loop vận hành, ghi Operation Log, soạn tin informed |

> **Lần đầu:** điền [`operation/source-config.md`](operation/source-config.md): dữ liệu nằm ở đâu, kết nối bằng gì, agent được làm gì.
> **Không dùng Claude?** Tải file `.xlsx` trong [`templates/`](templates/README.md), mỗi việc copy 1 file.

---

## 🧭 3 tầng

```mermaid
flowchart LR
    subgraph S["🎯 STRATEGY · đầu quý"]
        S1["1 · Assessment & Discovery"] --> S2["2 · Strategy & Priority"]
    end
    subgraph D["🛠 DEVELOPMENT · mỗi việc 1 template"]
        D3["3 · Problem & Solution"] --> D4["4 · Testing & Experiment"] --> D5["5 · GTM & Growth"]
    end
    subgraph O["🔁 OPERATION · loop chạy nền"]
        O6["6 · Monitor & Support"] <--> O7["7 · Engage"]
    end
    S2 -- "initiative được duyệt" --> D3
    D5 -- "launch" --> O6
    O6 -- "insight, bug, cơ hội" --> D3
    O7 -- "tín hiệu chiến lược" --> S1
```

| Tầng | Dùng gì | Khi nào |
|---|---|---|
| **Strategy** | [`templates/strategy`](templates/strategy.md) | Đầu quý, đổi chiến lược, mở segment / mô hình / sản phẩm mới |
| **Development** | [`bug`](templates/bug.md) · [`small-improvement`](templates/small-improvement.md) · [`new-feature`](templates/new-feature.md) | Mỗi việc cụ thể |
| **Operation** | [`operation/`](operation/README.md): 5 loop | Chạy tự động, người chỉ duyệt ở human gate |

---

## 🔀 Chọn đúng template

Dừng ở câu **"Có"** đầu tiên.

```mermaid
flowchart TD
    Q1{"Đang ảnh hưởng nhiều user, tiền,<br/>hoặc sập flow chính NGAY LÚC NÀY?"}
    Q2{"Việc lặp lại / theo dõi / báo cáo?"}
    Q3{"Đổi chiến lược, mở segment / mô hình /<br/>sản phẩm mới, lập kế hoạch quý?"}
    Q4{"Có thứ chạy sai so với spec?"}
    Q5{"Làm khác hành vi user và ≤ 1 sprint?"}
    Q1 -- Có --> INC["🚨 Incident loop"]
    Q1 -- Không --> Q2
    Q2 -- Có --> OPS["🔁 Operation loop"]
    Q2 -- Không --> Q3
    Q3 -- Có --> STR["🎯 Strategy"]
    Q3 -- Không --> Q4
    Q4 -- Có --> BUG["🐞 Bug"]
    Q4 -- Không --> Q5
    Q5 -- Có --> SI["✨ Small Improvement"]
    Q5 -- Không --> NF["🚀 New Feature"]
```

**2 overlay** cộng thêm vào template đã chọn:

- ⚠️ **Đụng tiền, dữ liệu cá nhân hoặc khuyến mãi:** bắt buộc làm step 4.5 Risk & Compliance Review.
- 🤖 **Có AI / ML:** dùng kèm **AI Companion** (xem mục dưới).

---

## ✅ Một việc chạy thế nào

```mermaid
flowchart LR
    A["/pm-start"] --> B["README.md<br/>checklist"]
    B --> C["/pm-step<br/>từng step"]
    C --> E{"Eval ≥ 3.5<br/>và không tiêu chí dưới 3?"}
    E -- "Chưa · tối đa 2 vòng" --> C
    E -- PASS --> R["/pm-review"]
    R --> G(["👤 Human gate<br/>Go / No-go"])
    G --> L["Launch → Release<br/>Follow-up loop"]
```

Mỗi step ra 1 file `<id>-<tên>.md`: **Kết luận ở đầu → Template đã điền (mỗi trường có nguồn) → Eval tự chấm có bằng chứng**. Xem mẫu đã điền đầy đủ: [`work/_example/`](work/_example/README.md).

Trên sheet, tab **0-Checklist** là bản đồ của cả việc: ô vàng là ô cần điền, mỗi dòng có link tới tab hướng dẫn của step đó, dòng 🤖 / ⚠️ tự tô xám khi không áp dụng.

![Checklist New Feature](.github/assets/checklist-new-feature.png)

---

## 🤖 AI Companion

File đi kèm mọi việc có AI, do DS / ML lead làm owner và tồn tại lâu hơn feature. Các dòng 🤖 trong template chính là **cổng**: cổng phải ĐẠT thì việc mới đi tiếp.

**4 loại AI (MECE), chọn theo output cuối cùng user nhận được:**

| Loại | Output | Ví dụ |
|---|---|---|
| **Ranking** | Danh sách xếp thứ tự | RecSys, Search, feed |
| **Prediction** | 1 nhãn / 1 con số mỗi input | Fraud, churn, forecast, OCR |
| **Generation** | Nội dung mới | Trả lời, tóm tắt, viết copy |
| **Agent** | Chuỗi hành động nhiều bước, gọi tool | Trợ lý thực hiện task |

Trục phụ là **mức tự chủ**: Gợi ý (người quyết) → Tự động 1 bước → Tự động nhiều bước. Mức tự chủ càng cao, cổng an toàn càng chặt.

```mermaid
flowchart LR
    A1["AI-1<br/>Objective & Metric"] --> A2["AI-2<br/>Eval Set"] --> AS["AI-S<br/>System Design"] --> A3["AI-3<br/>Offline Gate"] --> A4["AI-4<br/>Risk & Safe Launch"]
    A3 -. "mỗi lần chạy" .-> LOG[("Eval Log")]
    A4 --> P["Shadow → Canary → A/B"]
```

Tab đầu chỉ có **3 ô cần chọn**: ① Loại AI · ② Loại việc · ③ Mức tự chủ. Chọn xong là ra checklist; dòng không áp dụng tự tô xám.

![AI Companion checklist](.github/assets/ai-companion-checklist.png)

Hướng dẫn: [`playbook/ai/`](playbook/ai/README.md), gồm khung 5 khâu (Understand → Retrieve → Infer → Act → Learn), harness, memory, context và ma trận áp dụng theo loại việc.

---

## 🔁 5 loop vận hành (80/20)

| Loop | Nhịp | Trigger | Owner | SLA |
|---|---|---|---|---|
| 🚨 **Incident** | Realtime | Alert bắn từ hệ thống giám sát | On-call / Incident lead | Phản hồi ≤ 15 phút |
| ☀️ **Daily Pulse** | Daily | Lịch 9:00 mỗi ngày làm việc | PO | Trong ngày |
| 📊 **Weekly Review** | Weekly | Lịch thứ 2, 9:30 | PO | Trước sprint planning |
| 🚢 **Release Follow-up** | Theo sự kiện | Mỗi release: T0, T+2 tuần, T+6 tuần | PO của tính năng | Trong 2 ngày làm việc |
| 🏢 **Business Review** | Monthly + Quarterly | Ngày làm việc cuối tháng; tuần đầu quý | Head of Product | Trước họp review tháng |

Agent chạy loop, ghi 1 dòng vào [`operation-log.xlsx`](operation/operation-log.xlsx) và **soạn** tin informed. Người duyệt rồi mới gửi. Chi tiết input, prompt, người nhận, kênh: [`operation/`](operation/README.md).

---

## 🗂 Cấu trúc repo

```
pm-pack/
├── CLAUDE.md               # luật làm việc cho Claude
├── .claude/skills/         # /pm-start  /pm-step  /pm-review  /pm-ai-eval  /pm-loop
├── templates/              # ▶ BẮT ĐẦU Ở ĐÂY: 4 template + AI Companion (.md cho Claude, .xlsx cho sheet)
├── playbook/               # 47 step + playbook/ai/ dạng markdown · GLOSSARY.md
├── operation/              # 5 loop · prompts/ · source-config.md · operation-log.xlsx
├── library/                # 7 worksheet theo stage, để tra cứu / đào tạo
├── work/                   # việc đang làm (mỗi việc 1 thư mục) · _example/ đã điền mẫu
├── docs/                   # trang GitHub Pages (sinh tự động)
└── src/                    # nguồn nội dung + script build
```

| Bạn là | Đọc gì trước |
|---|---|
| **PO mới** | [Việc mẫu](work/_example/README.md) → [template phù hợp](templates/README.md) → [Glossary](playbook/GLOSSARY.md) |
| **Lead / reviewer** | [Playbook index](playbook/README.md) (rubric từng step) → `/pm-review` |
| **DS / ML** | [AI Companion](playbook/ai/README.md) → [checklist](templates/ai-companion.md) → `/pm-ai-eval` |
| **Người set up agent** | [`CLAUDE.md`](CLAUDE.md) → [Source Config](operation/source-config.md) → [Operation](operation/README.md) |

---

## ✏️ Sửa nội dung

`playbook/`, `templates/`, `operation/` (trừ `source-config.md`), `library/` và `docs/` đều **sinh từ `src/`**. Đừng sửa tay mấy thư mục này; sửa ở `src/` rồi build lại:

```bash
pip install openpyxl
bash src/build.sh
```

| File nguồn | Nội dung |
|---|---|
| `src/stage1.py` … `stage7.py` | 47 step |
| `src/checklist.py` | 4 template & cây quyết định |
| `src/ai.py` | AI Companion: 4 loại AI, 5 cổng, 40 việc chi tiết, khung 5 khâu |
| `src/loops.py` | 5 loop: input, prompt, output, informed |
| `src/res.py` · `src/sot.py` | Tài liệu học · danh sách source |

`operation/source-config.md` và `work/` là phần team tự điền. Build không ghi đè hai chỗ này.
