# AI 3D Animation Production Pipeline

Quy trình chuẩn hóa sản xuất phim hoạt hình 3D ứng dụng Trí tuệ nhân tạo tạo sinh (Generative AI), triển khai trên dự án mẫu **"A Ticket to Clifton Forge"** (45 phân cảnh, thời lượng 04:32, độ phân giải 4K).

## 1. Tổng quan kiến trúc quy trình

```text
[Kịch bản phân cảnh (45 Scenes)] 
        │
        ▼
[Khóa tạo hình nhân vật (@Character_Ref)] 
        │
        ▼
[Kết xuất Keyframe tĩnh (Google Flow - Nano Banana 2.1)]
        │
        ▼
[Tạo sinh Video 8s/cảnh (Google Flow - Veo 3.1)]
        │
        ▼
[Hậu kỳ, đồng bộ âm thanh & Xuất 4K MP4 (CapCut Desktop)]
        │
        ▼
[Kiểm thử chất lượng (QA/QC Checklist) & Đóng gói lưu trữ]
