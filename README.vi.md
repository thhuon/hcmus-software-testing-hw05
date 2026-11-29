# HW05-AI – Kiểm thử hiệu năng (Performance Testing) trên EShop

> Bản đọc tiếng Việt tạm thời của `README.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

| Họ tên | MSSV | Lớp | Bài tập | File nộp |
| --- | --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW05-AI | `23120046_HW05_AI_Performance_<grade>.zip` |

**Khai báo AI:** I use AI tools for the following tasks (tôi dùng công cụ AI cho các việc sau), ghi lại trong [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md) và [prompt_log.md](prompt_log.md).

**Repo public:** <https://github.com/thhuon/hcmus-software-testing-hw05> (test plan, file dữ liệu, log thô, báo cáo HTML)

## 1. Nhóm endpoint và workflow

Workflow **W6 "Quên mật khẩu rồi mua"** (chọn trong file phân công nhóm, không trùng thành viên khác; đề §5). Ba plan Load, Stress và Spike chạy cùng một vòng lặp (đề §6 Task 1): quên mật khẩu → đặt lại mật khẩu → đăng nhập bằng mật khẩu mới → tìm kiếm → xem chi tiết sản phẩm → thêm vào giỏ → thanh toán.

| Nhóm | Endpoint | Bước trong workflow | Dữ liệu CSV |
| --- | --- | --- | --- |
| Auth-heavy | `POST /api/forgot-password`, `POST /api/reset-password`, `POST /api/login` | 1–3 | e-mail, mật khẩu mới (mỗi tài khoản chỉ được một thread dùng tại một thời điểm) |
| Read-heavy | `GET /api/products?search=`, `GET /api/products/:id` | 4–5 | từ khóa tìm kiếm, product id |
| Transactional | `POST /api/cart`, `POST /api/checkout` | 6–7 | product id / số lượng, địa chỉ giao hàng, tổng tiền |

Chi tiết: [test-plans/design/workflow.md](test-plans/design/workflow.md).

## 2. Báo cáo tổng kết kiểm thử (test summary report)

<!-- Số liệu lấy từ log .jtl thô (results/) — phải khớp với reports/ và HW05_Report.md. -->

| Kịch bản | Test plan | Kiểu báo cáo (report view) | Threads / ramp-up / thời lượng | Số mẫu | Error % | Avg (ms) | p95 (ms) | Throughput (req/s) |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Load | `test-plans/23120046_Load_<YYYYMMDD>.jmx` | | | | | | | |
| Stress | `test-plans/23120046_Stress_<YYYYMMDD>.jmx` | | | | | | | |
| Spike | `test-plans/23120046_Spike_<YYYYMMDD>.jmx` | | | | | | | |
| Soak (độ bền – endurance) | `test-plans/23120046_Soak_<YYYYMMDD>.jmx` | | | | | | | |

- Các kịch bản đã chạy: …
- Nhóm endpoint đã phủ: auth-heavy, read-heavy, transactional
- **Ngưỡng chịu tải (endurance threshold)** (máy này, `hostname` = `hg`): RPS ổn định tối đa …, trần bộ nhớ … MB, CPU …% (chi tiết: [HW05_Report.md §6](HW05_Report.md))
- Phần cứng: [HW05_Report.md §1](HW05_Report.md) · ảnh chụp [evidence/hardware/](evidence/hardware/)
- Bug / vấn đề hiệu năng: … ([bugs/BUG_REPORT.md](bugs/BUG_REPORT.md) · GitHub Issues: …)
- Video demo: … (unlisted, giọng của SV)
- Báo cáo chính: [HW05_Report.md](HW05_Report.md) · PDF: [pdf/](pdf/)

## 3. Agent Skills

**Video demo skill:** …

Các skill là skill chung (mỗi chủ đề kiểm thử một skill): các giá trị riêng của HW05 mà skill dùng nằm trong [CLAUDE.md](CLAUDE.md). Tổng quan: [skills/README.md](skills/README.md).

| Skill | Chủ đề | Dùng cho việc gì trong HW05 |
| --- | --- | --- |
| performance-testing (sẽ viết, PLAN.md K1) | Kiểm thử hiệu năng | Task 1–3 |
| [recording-test-demo-videos](skills/recording-test-demo-videos/SKILL.md) | Video demo | Video demo Task 1 và video skill |
| [git-commit-conventions](skills/git-commit-conventions/SKILL.md) | Quản lý phiên bản | Mỗi bước một commit (đề §12) |

## 4. Tự đánh giá

| STT | Tiêu chí | Điểm | Điểm tự đánh giá |
| ---: | --- | ---: | ---: |
| 1 | Task 1 — Kiểm thử tải (Load testing) | 30 | |
| 2 | Task 1 — Kiểm thử quá tải (Stress testing) | 20 | |
| 3 | Task 1 — Kiểm thử tải đột biến (Spike testing) | 20 | |
| 4 | Task 2 — Phân tích bằng AI + săn chỗ AI đọc sai số liệu (kèm giá trị đúng từ log thô) | 10 | |
| 5 | Task 3 — Đề xuất kiểm thử hiệu năng liên tục (G9.6) | 10 | |
| 6 | Agent Skills | 10 | |
| | **Tổng** | **100** | |

## 5. Nội dung bài nộp

| File / thư mục | Nội dung |
| --- | --- |
| `HW05_Report.md` + `pdf/HW05_Report.pdf` | Báo cáo chính: phần cứng, workflow, 3 kịch bản, ngưỡng chịu tải, review phân tích của AI, đề xuất kiểm thử hiệu năng liên tục |
| `test-plans/` | Test plan JMeter `23120046_{Load,Stress,Spike}_<YYYYMMDD>.jmx` (+ soak) |
| `test-plans/design/` | Workflow, tham số và review các plan do AI sinh, theo từng kịch bản |
| `data/` | Dữ liệu đầu vào CSV |
| `results/<scenario>/` | Log `.jtl` thô (đầy đủ) |
| `reports/<scenario>/` | Thư mục báo cáo HTML của JMeter |
| `evidence/` | Báo cáo phần cứng, ảnh JMeter + trình theo dõi tài nguyên của từng lần chạy, các bước reset khóa tài khoản |
| `analysis/` | Phân tích log `.jtl` của AI và bản review (giá trị đúng, tối ưu khả thi / ảo giác) |
| `bugs/BUG_REPORT.md` + `bugs/screenshots/` | Báo cáo bug / vấn đề hiệu năng + ảnh trang GitHub Issues |
| `AI-02_AI_Audit_Report.md` (+ PDF), `AI_Critique.md` (+ PDF) | AI Audit Report, AI Critique (200–300 chữ) |
| `AI-03_AI_Disclosure_Form.md`, `AI-05_AI_Privacy_Checklist.md` | Biểu mẫu AI |
| `prompt_log.md` | Log đầy đủ các lượt tương tác với AI |
| `skills/` + `CLAUDE.md` | Agent Skills + hồ sơ dự án HW05 mà skill đọc |
| `git_log.txt` | Log commit Git |
