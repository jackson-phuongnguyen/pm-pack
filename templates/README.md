# Templates – mỗi việc 1 bản copy

Chưa biết chọn template nào? Đi theo [cây quyết định](../README.md#chọn-đúng-template) ở trang chủ, hoặc gõ `/pm-start <mô tả việc>` trong Claude Code.

| Template | Dùng khi | Timeline | Mở |
|---|---|---|---|
| **Bug** (Development) | Có thứ đang chạy sai so với spec (không ở mức sự cố). | Vài giờ – vài ngày | [Claude (.md)](bug.md) · [Sheet (.xlsx)](bug.xlsx) |
| **Small Improvement** (Development) | Thay đổi làm khác hành vi user, mất ≤ 1 sprint. | 1–2 sprint | [Claude (.md)](small-improvement.md) · [Sheet (.xlsx)](small-improvement.xlsx) |
| **New Feature** (Development) | Không phải Bug hay Small Improvement; hoặc 1 initiative đã được Strategy duyệt. Thường 1–3 tháng. | 1–3 tháng | [Claude (.md)](new-feature.md) · [Sheet (.xlsx)](new-feature.xlsx) |
| **Strategy** (Strategy) | Đầu quý, hoặc khi thay đổi chiến lược / mở segment, mô hình kinh doanh, sản phẩm mới. | 2–4 tuần | [Claude (.md)](strategy.md) · [Sheet (.xlsx)](strategy.xlsx) |
| **AI Companion** (đi kèm) | Việc có AI / ML – Ranking, Prediction, Generation, Agent | Sống cùng model | [Claude (.md)](ai-companion.md) · [Sheet (.xlsx)](ai-companion.xlsx) |

## Cách dùng

- **Với Claude:** `/pm-start` tự copy `.md` vào `work/<ngày>-<tên>/README.md` và đánh dấu dòng không áp dụng.
- **Trên sheet:** tải `.xlsx`, copy 1 file cho mỗi việc, làm theo tab **0-Checklist** (hoặc **0-AI Checklist**). Ô vàng là ô cần điền; mỗi dòng có link tới tab step chứa Template, Guide, Eval.
- **AI Companion:** tab đầu chọn ① Loại AI · ② Loại việc · ③ Mức tự chủ → cột *Cần làm?* tự tính, dòng xám là không áp dụng.

> File trong thư mục này sinh từ `src/` – đừng sửa tay, sửa `src/` rồi chạy `bash src/build.sh`.