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
5. **Quay video lúc chạy chính thức** – một buổi cho cả 3 kịch bản (xem "Lịch quay video") (shot list: `demo/shot_list.md`, chỉ trên máy): mỗi kịch bản 1 clip, tổng ≥ 6 phút; bố cục trái = terminal JMeter CLI in tiến độ mỗi 5 giây, phải = `htop -p <PID backend>` (công cụ + resource monitor cùng khung, đề §6, §11); đầu mỗi clip `whoami && hostname && date`; giọng thật tiếng Việt, **thuyết minh trực tiếp lúc quay** (đề chỉ yêu cầu giọng của SV, không yêu cầu lồng tiếng sau – SV 29/11). Chụp ảnh bằng chứng (R7) và mở report view ngay trong lần chạy được quay, không chạy lại chỉ để quay hay chụp. Vì vậy thời lượng mỗi lần chạy chính thức phải **vừa để quay**: chốt ở L1 / ST1 / SP1 (đề xuất của agent: Load ≈ 5 phút, Stress ≈ 6 phút, Spike ≈ 4 phút, cắt bớt đoạn chờ khi dựng).
6. Dòng AI-02 ghi cùng lượt với mỗi artifact. Chạy `prompt_log` cuối mỗi buổi làm.
7. Không sửa tay file `.jtl` hay báo cáo HTML; tên plan đúng `23120046_<Scenario>_<YYYYMMDD>` từ lúc tạo, không đổi tên sau khi chạy (đề §11).

### Lịch quay video

Chỉ có **2 buổi quay** (shot list chi tiết: `demo/shot_list.md`, chỉ trên máy). Video 1 quay trong **một buổi duy nhất**, chạy chính thức 3 kịch bản liền nhau: bật OBS và dựng bố cục màn hình một lần, cả 3 clip cùng cách trình bày, không phải xen việc thiết kế vào giữa các lần quay.

| Buổi | Bắt đầu quay khi | Trình tự trong buổi | Thời gian | Video |
| --- | --- | --- | --- | --- |
| **1** – Giai đoạn 3 (L3 → ST3 → SP3) | Đủ 4 điều kiện: (1) L2, ST2, SP2 đã commit – 3 plan đã review xong; (2) mỗi plan đã chạy thử một lần (không quay) và chạy được; (3) S11 xong – OBS, font, micro, máy đã giải phóng RAM; (4) còn ≈ 1 giờ liên tục | Bật OBS → cảnh 1.1–1.4 (Load) → cảnh 2.1–2.4 (reset khóa tài khoản rồi Stress) → cảnh 3.1–3.4 (reset rồi Spike) → tắt OBS. Đoạn chờ dài thì tạm dừng OBS (không cắt giữa lệnh chạy và kết quả của nó). Commit kết quả từng kịch bản ngay sau buổi quay | ≈ 45–60 phút quay thô → dựng ≈ 10 phút | Video 1 – demo Task 1 (đề §6) |
| **2** – K2 | K1 xong (skill đã viết, commit); đã chọn nhóm endpoint | Cảnh 4.1–4.4: skill + `CLAUDE.md` → từng bước của skill trên nhóm endpoint → kết quả, commit | ≈ 20–30 phút quay thô | Video 2 – Agent Skill (đề §7) |

Thuyết minh trực tiếp lúc quay, giọng của SV. Dựng và đăng YouTube Unlisted ngay sau mỗi buổi; link vào README ở D4. Soak (E1) chạy sau buổi 1, không bắt buộc quay.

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

### Giai đoạn 2 – Sinh và review 3 plan (≈ 3 giờ, chưa quay)

Làm xong cả 3 plan trước rồi mới quay; mỗi plan chạy thử ngắn để chắc chạy được (lần chạy thử không phải lần chạy chính thức, không nộp, không quay).

- [ ] **L1. AI sinh plan Load** – `test-plans/23120046_Load_<YYYYMMDD>.jmx`: setUp đăng ký tài khoản, 7 sampler W6, `__CSVRead` + CSV Data Set, HTTP Header Manager, JSON Extractor, think-time, assertion theo `workflow.md` §1, listener #1 (ví dụ Summary Report); tham số (thread, ramp-up, thời lượng, think-time) do AI đề xuất kèm lý do. Lưu nguyên văn bản AI sinh (`[Load][plan]`).
- [ ] **L2. Review & sửa Load** – SV soát ramp-up / think-time / số thread / assertion yếu / thiếu xử lý khóa tài khoản; ghi bảng "AI sai gì / vì sao" → `test-plans/design/load.md` (`[Load][review]`). Chạy thử **baseline** 1 thread, không think-time, 20 vòng trên backend mới → điền `p95_base` vào `workflow.md` §5 (P3).
- [ ] **ST1–ST2. Stress** – như L1–L2: tăng tải từng bậc (giảm `think_scale`, tối đa 100 thread); listener #2 (khác Load, ví dụ Aggregate Report); chạy thử ngắn; `test-plans/design/stress.md`.
- [ ] **SP1–SP2. Spike** – như L1–L2: tải nền thấp + đợt tăng vọt ngắn; listener #3 (ví dụ View Results Tree chỉ ghi lỗi, hoặc Response Time Graph); chạy thử ngắn; `test-plans/design/spike.md`.

### Giai đoạn 3 – Buổi quay 1: chạy chính thức (≈ 1 giờ, quay video 1)

Bắt đầu khi đủ 4 điều kiện ở "Lịch quay video". Mỗi kịch bản: khởi động lại backend (= reset khóa tài khoản), `whoami && hostname && date`, giới thiệu plan trong JMeter GUI, chạy CLI `jmeter -n -t <plan> -l results/<scenario>/<plan>.jtl -e -o reports/<scenario> -Jsummariser.interval=5` cạnh `htop -p <PID>` + `scripts/monitor-backend.sh evidence/<scenario>/resources.csv`, chụp ảnh JMeter + `htop` → `evidence/<scenario>/`, sau khi chạy nạp `.jtl` vào listener của plan trong GUI và mở HTML report.

- [ ] **L3. Load** (cảnh 1.1–1.4) → commit `[Load][run]`.
- [ ] **ST3. Stress** (cảnh 2.1–2.4: quay luôn các bước reset khóa tài khoản `GET /api/admin/users` trước / sau → `evidence/lockout/`) → commit `[Stress][run]`.
- [ ] **SP3. Spike** (cảnh 3.1–3.4, có reset) → commit `[Spike][run]`.
- [ ] **E1. Soak / endurance** (sau buổi quay, không quay) – 10–15 phút ở tải ổn định tối đa tìm được từ Stress (`workflow.md` §5); ghi RPS ổn định tối đa, trần bộ nhớ, CPU của `node` (số cụ thể) → `results/soak/`, `reports/soak/`, report §6.
- [ ] **B1. Bug / vấn đề hiệu năng** – lỗi 5xx, crash, hồi quy chức năng → `bugs/BUG_REPORT.md` + issue có ảnh (repo nhóm HW02, README nhóm §7.4).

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
