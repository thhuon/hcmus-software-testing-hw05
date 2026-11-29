# HW05 – Báo cáo bug và vấn đề hiệu năng

> Bản đọc tiếng Việt tạm thời của `BUG_REPORT.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

| Mục | Giá trị |
| --- | --- |
| SUT | EShop @ commit 85af3ba (`eshop-sut`), backend `http://localhost:3000` |
| Nơi báo bug (issue tracker) | (PLAN.md S8 – chờ xác nhận) |
| Đối chiếu với báo cáo bug trước | HW02 `../week02/bugs/BUG_REPORT.md` (issue nhóm #1 … #41), HW04 `../week04/bugs/BUG_REPORT.md` |
| Người báo | HỒ THÙY HƯƠNG – 23120046 |
| Bằng chứng (trang Issues) | (ảnh trong `screenshots/`) |
| Số lượng | Bug: 0 · Vấn đề hiệu năng: 0 |

## 1. Thang mức độ nghiêm trọng / ưu tiên

| Mức độ (severity) | Định nghĩa |
| --- | --- |
| Critical | Crash hoặc backend ngừng trả lời, dữ liệu mất hoặc hỏng khi chịu tải, luồng chính bị chặn |
| High | Response lỗi (5xx, 4xx sai) hoặc dữ liệu sai khi chịu tải mà người dùng không tránh được |
| Medium | Không đạt mục tiêu hiệu năng (p95, tỉ lệ lỗi) hoặc vi phạm một quy tắc, có cách khắc phục tạm |
| Low | Độ trễ nhỏ hoặc lỗi thông báo; không ảnh hưởng dữ liệu |

| Ưu tiên (priority) | Định nghĩa |
| --- | --- |
| High | Sửa trước bản phát hành kế tiếp: chặn luồng chính, liên quan tiền hoặc bảo mật |
| Medium | Sửa trong chu kỳ bình thường |
| Low | Sửa khi tiện |

## 2. Tổng quan

| Bug ID | Loại (bug / hiệu năng) | Endpoint | Tiêu đề | Phát hiện bởi (plan › sampler, kịch bản, mức tải) | Bằng chứng (dòng `.jtl`, báo cáo) | Tracker | Severity / Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |

## 3. Chi tiết

<!-- Mỗi bug một mục: BUG-NN – tiêu đề; môi trường; kịch bản và mức tải; các bước; mong đợi; thực tế (giá trị từ .jtl); ảnh chụp; link tracker. -->
