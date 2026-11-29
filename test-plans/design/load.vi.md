# Load test – thiết kế và review

> Bản đọc tiếng Việt tạm thời của `load.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

<!-- Kiểm thử tải (Load testing) ([SLIDE] tr. 18): hiệu năng dưới tải người dùng dự kiến, để tìm điểm nghẽn trước khi phát hành. Test plan: test-plans/23120046_Load_<YYYYMMDD>.jmx. Workflow: workflow.md. -->

## 1. Tham số

| Tham số | AI đề xuất | Giá trị chốt | Lý do |
| --- | --- | --- | --- |
| Threads (virtual users) | | | |
| Ramp-up | | | |
| Thời lượng / số vòng | | | |
| Think-time | | | |
| Report view (listener) | | | |

## 2. Review plan do AI sinh

| # | AI sai hoặc thiếu gì | Vì sao (chất lượng prompt / giới hạn model / đặc điểm endpoint) | Cách sửa | Người quyết định |
| ---: | --- | --- | --- | --- |

## 3. Lần chạy

| Mục | Giá trị |
| --- | --- |
| Bắt đầu – kết thúc (ISO) | |
| Lệnh | |
| `.jtl` | `results/load/` |
| Báo cáo HTML | `reports/load/` |
| Ảnh chụp | `evidence/load/` |
| Reset khóa tài khoản | |
