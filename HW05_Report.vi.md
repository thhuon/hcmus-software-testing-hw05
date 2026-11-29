# HW05-AI – Kiểm thử hiệu năng (Performance Testing) trên EShop

> Bản đọc tiếng Việt tạm thời của `HW05_Report.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

| Họ tên | MSSV | Lớp | Bài tập |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW05-AI |

**Phương pháp:** quy trình kiểm thử hiệu năng 7 bước của bài giảng ([SLIDE] S11.2 tr. 26–30): xác định môi trường kiểm thử (§1) → xác định tiêu chí hiệu năng (§2.2) → lập kế hoạch và thiết kế (§2–§3) → cấu hình môi trường kiểm thử (§1, §4) → hiện thực thiết kế kiểm thử (§3) → chạy kiểm thử (§4–§6) → phân tích và kiểm thử lại (§7–§8).

**Khai báo AI:** I use AI tools for the following tasks (tôi dùng công cụ AI cho các việc sau), ghi lại trong AI Audit Report (§12, [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md)) và [prompt_log.md](prompt_log.md).

## Mục lục

1. Môi trường và phần cứng
2. Workflow và tiêu chí hiệu năng
3. Test plan và review các plan do AI sinh
4. Thực thi và bằng chứng
5. Kết quả
6. Ngưỡng chịu tải (endurance threshold)
7. Phân tích bằng AI và săn chỗ AI đọc sai (Task 2)
8. Đề xuất kiểm thử hiệu năng liên tục (Task 3)
9. Bug và vấn đề hiệu năng
10. Video demo và Agent Skills
11. AI Critique
12. Phụ lục – AI Audit Report

## 1. Môi trường và phần cứng

<!-- PLAN.md S1–S4. Ảnh phần cứng: evidence/hardware/. Hostname phải trùng các bài trước (đề §11). -->

Output lệnh gốc: [evidence/hardware/hardware_spec.txt](evidence/hardware/hardware_spec.txt) (29/11/2026). Ảnh chụp: [evidence/hardware/fastfetch.png](evidence/hardware/fastfetch.png) (`fastfetch`, SV tự chụp ngày 29/11/2026, dấu nhắc `hg@hg`). Bộ sinh tải (JMeter) và SUT chạy trên cùng một laptop nên dùng chung CPU và bộ nhớ.

| Mục | Giá trị |
| --- | --- |
| Hostname / user | `hg` / `hg` |
| Máy | ASUSTeK Vivobook M6500QC (laptop) |
| OS / kernel | Ubuntu 26.04.1 LTS, Linux 7.0.0-44-generic |
| CPU (model, nhân / luồng) | AMD Ryzen 5 5600H with Radeon Graphics, 6 nhân / 12 luồng, boost 4.28 GHz (`fastfetch`; `lscpu` tối đa 3301 MHz) |
| GPU | NVIDIA GeForce RTX 3050 Mobile + AMD Radeon Vega (tích hợp) – không dùng trong kiểm thử |
| RAM | 14.5 GiB dùng được (`MemTotal` 15 229 752 kB); swap 4 GiB. Lúc chụp, các ứng dụng khác đã dùng sẵn 7.57 GiB RAM (52 %) và 2.96 GiB swap (74 %): tắt bớt trước khi chạy, vì tải nền này làm giảm ngưỡng tìm được ở §6 |
| Ổ đĩa | NVMe SSD 476.9 GB (HFM512GD3JX013N), `/` 89 GiB ext4, `/home` 251 GiB ext4 |
| Java | OpenJDK 25.0.5.1 |
| JMeter | Apache JMeter 5.6.3 (`~/opt/apache-jmeter-5.6.3`, đã kiểm SHA-512) |
| SUT | EShop @ commit upstream `85af3ba`, backend `http://localhost:3000` (Node.js v22.22.1 + SQLite) |
| Theo dõi tài nguyên | `htop -p <backend pid>` (xem trực tiếp, trong khung hình video) + `scripts/monitor-backend.sh` (`pidstat` ghi CPU / RSS của backend mỗi giây → CSV) |

## 2. Workflow và tiêu chí hiệu năng

<!-- Lấy từ test-plans/design/workflow.md (PLAN.md T1–T3). -->

Workflow W6 "Quên mật khẩu rồi mua" (file phân công nhóm; kiểm so với đề: `test-plans/design/workflow.md` §0).

### 2.1 Nhóm endpoint và workflow

### 2.2 Tiêu chí hiệu năng

<!-- Chỉ số ([SLIDE] tr. 9–10) và tiêu chí đạt cho từng kịch bản, chốt trước khi chạy ([SLIDE] tr. 27). -->

| Chỉ số | Load | Stress | Spike |
| --- | --- | --- | --- |
| Thời gian phản hồi p95 (ms) | | | |
| Tỉ lệ lỗi (%) | | | |
| Throughput (req/s) | | | |
| CPU / bộ nhớ của tiến trình `node` backend | | | |

## 3. Test plan và review các plan do AI sinh

| Kịch bản | Test plan | Threads | Ramp-up | Thời lượng / số vòng | Think-time | Report view |
| --- | --- | ---: | ---: | --- | --- | --- |
| Load | `23120046_Load_<YYYYMMDD>.jmx` | | | | | |
| Stress | `23120046_Stress_<YYYYMMDD>.jmx` | | | | | |
| Spike | `23120046_Spike_<YYYYMMDD>.jmx` | | | | | |

### 3.1 Load

<!-- Lấy từ test-plans/design/load.md: tham số + lý do, bảng review (AI sai / thiếu gì, vì sao: chất lượng prompt, giới hạn model, đặc điểm endpoint, cách sửa). -->

### 3.2 Stress

### 3.3 Spike

### 3.4 Xử lý khóa tài khoản

<!-- Stress / Spike gây khóa tài khoản thế nào, reset giữa các lần chạy ra sao (các bước + evidence/lockout/). -->

## 4. Thực thi và bằng chứng

| Kịch bản | Lần chạy (bắt đầu – kết thúc, ISO) | Lệnh | `.jtl` | Báo cáo HTML | Ảnh (JMeter + htop) |
| --- | --- | --- | --- | --- | --- |
| Load | | | `results/load/` | `reports/load/` | `evidence/load/` |
| Stress | | | `results/stress/` | `reports/stress/` | `evidence/stress/` |
| Spike | | | `results/spike/` | `reports/spike/` | `evidence/spike/` |
| Soak | | | `results/soak/` | `reports/soak/` | `evidence/soak/` |

## 5. Kết quả

<!-- Giá trị tính từ log .jtl thô, theo từng endpoint (label) và tổng. -->

| Kịch bản | Label | Số mẫu | Error % | Avg (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Latency TB (ms) | Throughput (req/s) | Nhận (KB/s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

## 6. Ngưỡng chịu tải (endurance threshold)

<!-- Kiểm thử độ bền ([SLIDE] tr. 19: tải dự kiến trong thời gian dài). Soak 10–15 phút ở tải ổn định (PLAN.md E1): RPS ổn định tối đa, trần bộ nhớ, CPU, thời điểm lỗi / độ trễ bắt đầu tăng. -->

| Chỉ số | Giá trị | Nguồn |
| --- | --- | --- |
| Throughput ổn định tối đa (req/s) | | |
| p95 ở mức tải đó (ms) | | |
| Trần bộ nhớ của tiến trình backend (MB) | | |
| CPU của tiến trình backend (%) | | |

## 7. Phân tích bằng AI và săn chỗ AI đọc sai (Task 2)

<!-- Lấy từ analysis/ai_analysis.md và analysis/ai_analysis_review.md. -->

### 7.1 Ngưỡng do AI đề xuất

### 7.2 Chỗ AI đọc sai số liệu (giá trị đúng từ `.jtl`)

| # | Nhận định của AI | Giá trị đúng (từ `.jtl`) | Vì sao AI sai |
| --- | --- | --- | --- |

### 7.3 Tối ưu do AI đề xuất: khả thi hay ảo giác

| # | Tối ưu AI đề xuất | Kết luận | Lý do (code backend / SQLite / Node.js) |
| --- | --- | --- | --- |

## 8. Đề xuất kiểm thử hiệu năng liên tục (Task 3)

<!-- Theo dõi commit của SUT → quyết định có chạy không → chạy → so p95 với baseline → cảnh báo hồi quy. Sơ đồ (Mermaid) + đánh đổi (chi phí, báo động giả). -->

## 9. Bug và vấn đề hiệu năng

<!-- Tóm tắt bugs/BUG_REPORT.md. -->

## 10. Video demo và Agent Skills

| Video | Link | Độ dài | Nội dung |
| --- | --- | --- | --- |
| Demo Task 1 (JMeter + theo dõi tài nguyên, SV tự thuyết minh tiếng Việt) | | | |
| Demo Agent Skill | | | |

## 11. AI Critique

Xem [AI_Critique.md](AI_Critique.md).

## 12. Phụ lục – AI Audit Report

Xem [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md), [AI-03_AI_Disclosure_Form.md](AI-03_AI_Disclosure_Form.md), [AI-05_AI_Privacy_Checklist.md](AI-05_AI_Privacy_Checklist.md) và [prompt_log.md](prompt_log.md).
