# Stress test – thiết kế và review

> Bản đọc tiếng Việt tạm thời của `stress.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

<!-- Kiểm thử quá tải (Stress testing) ([SLIDE] tr. 20): tải cực lớn, để tìm điểm gãy (breaking point). Test plan: test-plans/23120046_Stress_<YYYYMMDD>.jmx. Workflow: workflow.md. -->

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
| `.jtl` | `results/stress/` |
| Báo cáo HTML | `reports/stress/` |
| Ảnh chụp | `evidence/stress/` |
| Reset khóa tài khoản | |
