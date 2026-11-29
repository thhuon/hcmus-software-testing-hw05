# HW05-AI – Kế hoạch làm bài & ghi chú

> File nội bộ để theo dõi tiến độ — **không bắt buộc nộp** (có thể để trong zip như "supporting material").
> Đề bài: `2026.HW05.Performance Testing_En.md` (xóa trước khi nộp, D5) · Bài giảng: `S11.2_Performance Testing.pdf` ([SLIDE], không commit, không nộp) · Quy định: `../___2026.Homework.Policies.md` · Hồ sơ dự án cho agent: `CLAUDE.md`

| Sinh viên | MSSV | Bài tập | Tên file nộp |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW05-AI (cá nhân) | `23120046_HW05_AI_Performance_<điểm>.zip` |

## 0. Nguyên tắc sắp việc

Thứ tự dưới đây là thứ tự **làm**, không theo thứ tự mục của đề:

1. Thiết kế **một** workflow end-to-end – W6: quên mật khẩu → đặt lại mật khẩu → đăng nhập bằng mật khẩu mới → tìm sản phẩm → xem chi tiết → thêm giỏ → checkout – dùng chung cho cả 3 plan Load / Stress / Spike (đề §6 Task 1). Plan Load làm trước và kỹ nhất (30 điểm); Stress và Spike chỉ đổi thread group, ramp-up, think-time và listener.
2. Đi theo **quy trình 7 bước của bài giảng** ([SLIDE] tr. 26–30) – mỗi bước ứng với các việc dưới đây:

   | Bước ([SLIDE]) | Việc trong kế hoạch |
   | --- | --- |
   | 1. Identify test environment | S1–S4 (SUT, JMeter, `htop`, báo cáo phần cứng) |
   | 2. Determine performance criteria | P3 (chỉ số và ngưỡng đạt, chốt trước khi chạy) |
   | 3. Plan and design | P1–P2 (workflow, dữ liệu CSV), tham số từng kịch bản ở L1 / ST1 / SP1 |
   | 4. Configure test environment | S2–S3, reset DB / khóa tài khoản trước mỗi lần chạy |
   | 5. Implement test design | L1–L2, ST1–ST2, SP1–SP2 (sinh plan, review, sửa) |
   | 6. Run tests | L3, ST3, SP3, E1 (chạy + theo dõi tài nguyên) |
   | 7. Analyze and retest | A1–A3 (phân tích `.jtl`), chạy lại khi đổi tham số; C1 (tự động hóa việc chạy lại) |

3. Mỗi bước một prompt, một commit, push ngay (đề §12 cần commit riêng cho từng plan, phần phân tích AI, đề xuất CI). Message commit theo README nhóm §7.3 (`[Load][plan] …`, `[T2][analysis] …`); `T1`–`T3` ở đó là Task của đề, còn bước thiết kế trong kế hoạch này là P1–P3.
4. Ghi bảng "AI sai gì / vì sao" **ngay lúc sửa plan** (`test-plans/design/<scenario>.md`), bảng "AI đọc sai số liệu" ngay lúc review phân tích (`analysis/ai_analysis_review.md`). Report và AI Critique ở cuối chỉ ghép lại.
5. **Quay video lúc chạy chính thức** từng kịch bản (shot list: `demo/shot_list.md`, chỉ trên máy): mỗi kịch bản 1 clip, tổng ≥ 6 phút; bố cục trái = terminal JMeter CLI in tiến độ mỗi 5 giây, phải = `htop -p <PID backend>` (công cụ + resource monitor cùng khung, đề §6, §11); đầu mỗi clip `whoami && hostname && date`; giọng thật tiếng Việt, **thuyết minh trực tiếp lúc quay** (đề chỉ yêu cầu giọng của SV, không yêu cầu lồng tiếng sau – SV 29/11). Chụp ảnh bằng chứng (R7) và mở report view ngay trong lần chạy được quay, không chạy lại chỉ để quay hay chụp. Vì vậy thời lượng mỗi lần chạy chính thức phải **vừa để quay**: chốt ở L1 / ST1 / SP1 (đề xuất của agent: Load ≈ 5 phút, Stress ≈ 6 phút, Spike ≈ 4 phút, cắt bớt đoạn chờ khi dựng).
6. Dòng AI-02 ghi cùng lượt với mỗi artifact. Chạy `prompt_log` cuối mỗi buổi làm.
7. Không sửa tay file `.jtl` hay báo cáo HTML; tên plan đúng `23120046_<Scenario>_<YYYYMMDD>` từ lúc tạo, không đổi tên sau khi chạy (đề §11).

### Lịch quay video

Quay đúng 4 lần, mỗi lần gắn với một bước của kế hoạch (shot list chi tiết: `demo/shot_list.md`, chỉ trên máy). Không có buổi quay riêng ngoài các bước này.

| Lần quay | Quay ở bước | Phải xong trước khi quay | Nội dung (cảnh) | Thuộc video |
| --- | --- | --- | --- | --- |
| 1 | **L3** – chạy chính thức Load | S11 (chuẩn bị quay), L2 (plan Load đã review, commit) | `whoami && hostname && date` → giới thiệu plan → chạy CLI + `htop` → report view + HTML report (1.1–1.4) | Video 1 – demo Task 1 (đề §6) |
| 2 | **ST3** – chạy chính thức Stress | ST2 | reset khóa tài khoản → giới thiệu plan → chạy + `htop` → report view (2.1–2.4) | Video 1 |
| 3 | **SP3** – chạy chính thức Spike | SP2 | như lần 2 (3.1–3.4) | Video 1 |
| 4 | **K2** – dùng skill trên một nhóm endpoint | K1 (skill đã viết, commit) | skill + `CLAUDE.md` → từng bước của skill → kết quả, commit (4.1–4.4) | Video 2 – Agent Skill (đề §7) |

Dựng và đăng: video 1 ngay sau SP3 (ghép 3 clip, ≥ 6 phút), video 2 ngay sau K2; YouTube Unlisted; link vào README ở D4. Soak (E1) không bắt buộc quay.

## 1. Công việc

### Giai đoạn 0 – Chuẩn bị môi trường (≈ 1 giờ)

- [x] **S1. SUT** (29/11: đã chép, DB về bản gốc; chạy thử 7 request của W6 bằng `curl` đều OK, thấy đúng 2 điểm lạ: giá dạng chuỗi với id chẵn, id sai trả `200 {}`) – chép `eshop-sut` từ `../week04/eshop-sut` (đã có `node_modules`, commit upstream `85af3ba`), khôi phục `backend/database.sqlite` về bản gốc. Đã nằm trong `.gitignore`. Khởi động lại backend = DB mới, hết khóa tài khoản.
- [x] **S2. JMeter** (29/11: JMeter 5.6.3 – bản mới nhất trên Apache, đã kiểm SHA-512, chạy được với Java 25; `~/opt/apache-jmeter-5.6.3`, lệnh `jmeter`; chưa cài plugin) – cài Apache JMeter (bản mới nhất, Java 25 đã có), ghi version vào `CLAUDE.md`; thêm plugin nếu cần (ví dụ Ultimate Thread Group cho Spike – SV quyết định). k6 (bonus): SV quyết định có làm không.
- [x] **S3. Theo dõi tài nguyên** (29/11: `htop`, `pidstat` có sẵn; `scripts/monitor-backend.sh <file.csv>` ghi CPU % và RSS của backend mỗi giây, đã chạy thử) – `htop -p <pid backend>` cho khung hình video; file CSV làm số liệu cho ngưỡng chịu tải (E1).
- [x] **S4. Báo cáo phần cứng** (29/11) – bảng thông số `HW05_Report.md` §1, output lệnh `evidence/hardware/hardware_spec.txt`, ảnh `fastfetch` SV tự chụp `evidence/hardware/fastfetch.png` (hostname `hg`, đề §11). Lưu ý: lúc chụp RAM đã dùng 52 %, swap 74 % → tắt bớt ứng dụng trước mỗi lần chạy chính thức.
- [ ] **S5. Repo** – `git@github-home:thhuon/hcmus-software-testing-hw05.git`, nhánh `master`; để **PRIVATE** khi làm, chuyển **PUBLIC sau khi hoàn thành bài**, lúc nộp (SV 29/11, README nhóm §7.2; đề §14), sau khi kiểm không có token / mật khẩu thật – làm ở D6.
- [x] **S6. `CLAUDE.md`** – hồ sơ dự án cho agent (29/11).
- [x] **S7. Khung file nộp** – README, `HW05_Report.md`, `AI_Critique.md`, `bugs/BUG_REPORT.md`, AI-02 / AI-03 / AI-05, `prompt_log.md`, các thư mục `test-plans/`, `data/`, `results/`, `reports/`, `evidence/`, `analysis/` (29/11).
- [x] **S8. Phân công nhóm & nơi báo bug** – (a) ✓ SV đã chọn **W6 "Quên mật khẩu rồi mua"** trong file nhóm `HW05_Chon_workflow_Nhom.xlsx` (29/11); đã kiểm W6 đúng đề §5, §6 Task 1 và không trùng W3 (`test-plans/design/workflow.md` §0); đã chép vào bảng README nhóm §7.1. (b) ✓ Báo bug ở **repo nhóm HW02** theo README nhóm §7.4 (SV 29/11): bug đã có issue thì bình luận "HW05" như HW04, bug mới thì issue mới có label `hw: HW05`; môi trường HW05 ở README nhóm §7.5.
- [x] **S9. Bài giảng** – SV thêm `S11.2_Performance Testing.pdf` (29/11): chỉ số tr. 9–10, các loại kiểm thử hiệu năng tr. 18–23, quy trình 7 bước tr. 26–30; dẫn chiếu `[SLIDE] tr. N` trong report, AI-02 và skill. File nằm trong `.gitignore`.
- [ ] **S10. Bản đọc tiếng Việt** (29/11) – đề bài `2026.HW05.Performance Testing_Vi.md` + bản đọc tạm `*.vi.md` của các tài liệu tiếng Anh do agent viết (danh sách trong `CLAUDE.md` mục Language); chỉ để trên máy, không commit (`.gitignore`). SV đọc và duyệt từng tài liệu → agent xóa `.vi.md` tương ứng; còn lại đến D5 thì xóa hết.
- [ ] **S11. Chuẩn bị quay** (SV làm trước L3, theo `demo/shot_list.md` §3) – OBS quay 1920×1080 (màn hình 2880×1620), font terminal ≥ 18 px; micro thử 10 giây; tắt app riêng tư, giải phóng RAM / swap; chạy thử một lượt không quay để đo thời gian.

### Giai đoạn 1 – Thiết kế workflow chung (≈ 1 giờ)

- [x] **P1. Thiết kế workflow** (29/11: `workflow.md` §1–§3, SV duyệt 29/11 – không cố ý login sai, giữ think-time và timeout, mỗi vòng xem 1 chi tiết sản phẩm) – W6 (đã chọn, đã kiểm 29/11): auth-heavy `POST /api/forgot-password`, `/api/reset-password`, `/api/login`; read-heavy `GET /api/products?search=`, `/api/products/:id`; transactional `POST /api/cart`, `/api/checkout` (`CLAUDE.md` bảng Endpoint groups); giải thích workflow phủ từng nhóm, không cho 2 thread dùng cùng một tài khoản cùng lúc (mật khẩu cũ không cần nhớ, xem `workflow.md` §2); think-time giữa các bước; assertion từng request (không chỉ mã trạng thái: chi tiết sản phẩm sai id vẫn trả `200 {}`); xử lý khóa tài khoản: code `+2` mỗi lần sai (khóa ở lần sai thứ 2), khóa 180 s, reset mật khẩu không mở khóa – so với SRS (3 lần, 30 s) và các issue HW02 → `test-plans/design/workflow.md` §2–§3.
- [x] **P2. Dữ liệu CSV** (29/11: `data/users.csv` **100 tài khoản** = trần 100 thread mỗi plan (đề xuất của agent, SV duyệt), mỗi thread giữ 1 tài khoản suốt lượt chạy bằng `__CSVRead` nên không cần dư; `data/products.csv` 10 dòng, `data/orders.csv` 10 dòng; đã chạy thử trên backend và trên JMeter; nguồn từng con số ở `workflow.md` §4, SV duyệt 29/11) – tăng cường độ tải chủ yếu bằng `think_scale` (giảm think-time), không bằng tăng thread.
- [ ] **P3. Tiêu chí hiệu năng** (29/11: bản đề xuất lần 2 – ngưỡng suy ra từ chính hệ thống: baseline đo ở L2, tải yêu cầu của plan, giới hạn của backend; lần 1 lấy ngưỡng cố định từ slide bị SV bác vì slide chỉ là tham khảo quy trình; chờ SV review) ([SLIDE] tr. 27 về quy trình) – C1–C8 ở `workflow.md` §5; cách xác định điểm bão hòa, điểm gãy của Stress và tải ổn định tối đa (điểm bắt đầu của soak) → report §2.2.

### Giai đoạn 2 – Load test (≈ 2 giờ, quay video)

- [ ] **L1. AI sinh plan** – `test-plans/23120046_Load_<YYYYMMDD>.jmx`: CSV Data Set Config, HTTP Header Manager, JSON Extractor (token), think-time, assertion (mã trạng thái + nội dung), listener #1 (ví dụ Summary Report); tham số (thread, ramp-up, duration, think-time) do AI đề xuất kèm lý do.
- [ ] **L2. Review & sửa** – SV soát ramp-up / think-time / số thread / assertion yếu / thiếu xử lý khóa tài khoản; ghi bảng "AI sai gì / vì sao" (prompt, giới hạn model, đặc điểm endpoint) → `test-plans/design/load.md`.
- [ ] **L3. Chạy chính thức + quay** (cảnh 1.1–1.4) – khởi động lại backend; `whoami && hostname && date`; giới thiệu plan trong JMeter GUI; chạy CLI `jmeter -n -t … -l results/load/….jtl -e -o reports/load -Jsummariser.interval=5` cạnh `htop -p <PID>` + `scripts/monitor-backend.sh evidence/load/resources.csv`; chụp ảnh JMeter + `htop` → `evidence/load/`; sau khi chạy nạp `.jtl` vào listener của Load trong GUI và mở HTML report; clip 1 của video 1.

### Giai đoạn 3 – Stress & Spike (≈ 2 giờ, quay video)

- [ ] **ST1–ST3. Stress** – như L1–L3, tăng tải từng bậc tới khi lỗi / thời gian phản hồi vượt ngưỡng; listener #2 (khác Load, ví dụ Aggregate Report); **reset khóa tài khoản giữa các lần chạy, quay luôn các bước reset (cảnh 2.1)** và ghi các bước → `evidence/lockout/`, `test-plans/design/stress.md`; clip video 2.
- [ ] **SP1–SP3. Spike** – tải nền thấp + đột biến ngắn; listener #3 (ví dụ View Results Tree chỉ ghi lỗi, hoặc Response Time Graph); `test-plans/design/spike.md`; clip 3 của video 1 (cảnh 3.1–3.4, có reset khóa tài khoản).
- [ ] **E1. Soak / endurance** – 10–15 phút tải ổn định ở mức tìm được từ Stress; ghi RPS ổn định tối đa, trần bộ nhớ, CPU của `node` (số cụ thể) → `results/soak/`, `reports/soak/`, report §6.
- [ ] **B1. Bug / vấn đề hiệu năng** – lỗi 5xx, crash, hồi quy chức năng → `bugs/BUG_REPORT.md` + issue có ảnh (nơi báo theo S8).

### Giai đoạn 4 – Phân tích bằng AI (Task 2, ≈ 1 giờ)

- [ ] **A1. AI phân tích `.jtl`** – đưa 3 file `.jtl` (+ soak) cho AI, yêu cầu phân tích và đề xuất ngưỡng (p95, error rate, throughput) → `analysis/ai_analysis.md` (nguyên văn output).
- [ ] **A2. Săn chỗ AI đọc sai** – mỗi chỗ sai: giá trị đúng tính từ `.jtl` (script tính lại p95 / avg / error rate), giải thích lỗi → `analysis/ai_analysis_review.md`.
- [ ] **A3. Đề xuất tối ưu** – AI đề xuất (index DB, connection pool, SQLite WAL, …); SV phân loại khả thi / ảo giác kèm lý do dựa trên code `backend/` → `analysis/ai_analysis_review.md` §3.

### Giai đoạn 5 – Đề xuất CI hiệu năng (Task 3, ≈ 0,5 giờ)

- [ ] **C1. Mô hình continuous performance testing** – theo dõi commit của SUT, quyết định có chạy test không (đường dẫn file thay đổi, nhãn), so p95 với baseline, cảnh báo hồi quy; sơ đồ (Mermaid) + đánh đổi chi phí / báo động giả → `HW05_Report.md` §8.

### Giai đoạn 6 – Agent Skill (≈ 1 giờ, quay video)

- [ ] **K1. Skill performance testing** – skill chung theo chủ đề (không nhắc HW05 / EShop): thiết kế workflow → CSV → sinh plan theo kịch bản → review → chạy CLI + bằng chứng → phân tích `.jtl` + săn chỗ AI sai → đề xuất CI; script tính số liệu từ `.jtl`. Rút ra trong lúc làm Load, dùng cho Stress / Spike.
- [ ] **K2. Video skill** (video 2, cảnh 4.1–4.4) – quay khi dùng skill từ đầu đến cuối trên trọn **một nhóm endpoint** (đề §7; SV chọn nhóm, đề xuất read-heavy vì ngắn và không đụng khóa tài khoản); lần chạy trong video này là chạy riêng cho nhóm endpoint đó, không thay 3 lần chạy chính thức; YouTube Unlisted.

### Giai đoạn 7 – Tài liệu & nộp (≈ 1,5 giờ)

- [ ] **D1. `HW05_Report.md`** – ghép từ các file design / analysis; bảng phần cứng, kết quả 3 kịch bản + soak, ngưỡng chịu tải, bug, đề xuất CI.
- [ ] **D2. `AI_Critique.md`** – 200–300 từ (đề §10).
- [ ] **D3. Biểu mẫu AI** – `prompt_log.md` (skill logging-ai-prompts), tổng AI-02 §4–§6, AI-03, AI-05.
- [ ] **D4. `README.md`** – bảng tự đánh giá + test summary: kịch bản đã chạy, nhóm endpoint, ngưỡng chịu tải (số), số bug / vấn đề hiệu năng, link 2 video; điền bảng kiểm thời điểm của R1–R12 (`demo/shot_list.md` §4) trước khi dán link.
- [ ] **D5. Dọn trước khi nộp** – xóa khỏi repo và bản nộp: đề bài `2026.HW05.Performance Testing_En.md` / `_Vi.md` / `.pdf`, các bản đọc tạm `*.vi.md` còn lại (chỉ có trên máy), slide `S11.2_Performance Testing.pdf`, các bản tiếng Việt của skill (`*.vi.md`), file kế hoạch video (`demo/`, chỉ trên máy); sửa các chỗ còn nhắc tới chúng (`README.md`, `CLAUDE.md`, `skills/README.md`).
- [ ] **D6. Nộp** – chuyển repo sang PUBLIC (S5); `git_log.txt`, PDF (report, AI Critique, AI-02, …) trong `pdf/`, zip `23120046_HW05_AI_Performance_<điểm>.zip` → Moodle.

## 2. Bố cục thư mục

| Thư mục / file | Nội dung |
| --- | --- |
| `test-plans/` | 3 plan `23120046_{Load,Stress,Spike}_<YYYYMMDD>.jmx` (+ plan soak) |
| `test-plans/design/` | Workflow chung, tham số và bảng review "AI sai gì / vì sao" từng kịch bản |
| `data/` | File CSV tham số hóa (tài khoản, sản phẩm, đơn hàng) |
| `results/<scenario>/` | File `.jtl` thô, đầy đủ |
| `reports/<scenario>/` | Thư mục báo cáo HTML của JMeter |
| `evidence/` | Ảnh phần cứng, ảnh JMeter + `htop` từng lần chạy, các bước reset khóa tài khoản |
| `analysis/` | Output phân tích của AI + bản review của SV (giá trị đúng từ `.jtl`) |
| `bugs/` | `BUG_REPORT.md` + ảnh chụp |
| `skills/` | Agent Skill (performance testing, commit, video) |
| `pdf/` | Bản PDF của report, AI Critique, AI-02, … |

## 3. Lưu ý chống gian lận (đề §11)

- Tên plan đúng `{StudentID}_{ScenarioType}_{YYYYMMDD}`; file `.jtl` nộp nguyên vẹn, không chỉ bản tóm tắt.
- Video: JMeter và trình theo dõi tài nguyên cùng khung hình, giọng thật của SV.
- Báo cáo phần cứng có hostname trùng các bài trước (`hg`).
- Thiếu tài liệu bắt buộc → 0 điểm; nộp trễ không được chấp nhận; chép bài (kể cả prompt) → 0 điểm cả hai.
