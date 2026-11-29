# HW05-AI – Kế hoạch làm bài & ghi chú

> File nội bộ để theo dõi tiến độ — **không bắt buộc nộp** (có thể để trong zip như "supporting material").
> Đề bài: `2026.HW05.Performance Testing_En.md` (xóa trước khi nộp, xem "Dọn trước khi nộp") · Bài giảng: `S11.2_Performance Testing.pdf` ([SLIDE], không commit, không nộp) · Quy định: `../___2026.Homework.Policies.md` · Hồ sơ dự án cho agent: `CLAUDE.md`
>
> Các bước được gọi bằng **tên** (ví dụ "AI sinh plan Load", "Review & sửa Load"), không dùng mã viết tắt (SV 29/11).

| Sinh viên | MSSV | Bài tập | Tên file nộp |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW05-AI (cá nhân) | `23120046_HW05_AI_Performance_<điểm>.zip` |

## 0. Nguyên tắc sắp việc

Thứ tự dưới đây là thứ tự **làm**, không theo thứ tự mục của đề:

1. Thiết kế **một** workflow end-to-end – W6: quên mật khẩu → đặt lại mật khẩu → đăng nhập bằng mật khẩu mới → tìm sản phẩm → xem chi tiết → thêm giỏ → checkout – dùng chung cho cả 3 plan Load / Stress / Spike (đề §6 Task 1). Plan Load làm trước và kỹ nhất (30 điểm); Stress và Spike chỉ đổi thread group, ramp-up, think-time và listener.
2. Đi theo **quy trình 7 bước của bài giảng** ([SLIDE] tr. 26–30) – mỗi bước ứng với các việc dưới đây:

   | Bước ([SLIDE]) | Việc trong kế hoạch |
   | --- | --- |
   | 1. Identify test environment | Giai đoạn 0: SUT, JMeter, theo dõi tài nguyên, báo cáo phần cứng |
   | 2. Determine performance criteria | Tiêu chí hiệu năng (chỉ số và ngưỡng đạt, chốt trước khi chạy) |
   | 3. Plan and design | Thiết kế workflow, dữ liệu CSV; tham số từng kịch bản ở bước AI sinh plan của Load / Stress / Spike |
   | 4. Configure test environment | Cài JMeter, theo dõi tài nguyên; reset DB / khóa tài khoản trước mỗi lần chạy |
   | 5. Implement test design | AI sinh plan + review & sửa của Load, Stress, Spike |
   | 6. Run tests | Chạy chính thức Load, Stress, Spike và Soak (chạy + theo dõi tài nguyên) |
   | 7. Analyze and retest | Phân tích bằng AI (`.jtl`), chạy lại khi đổi tham số; đề xuất CI hiệu năng (tự động hóa việc chạy lại) |

3. Mỗi bước một prompt, một commit, push ngay (đề §12 cần commit riêng cho từng plan, phần phân tích AI, đề xuất CI). Message commit theo README nhóm §7.3 (`[Load][plan] …`, `[T2][analysis] …`); `T1`–`T3` trong message là Task 1–3 của đề (quy ước bắt buộc của nhóm), không phải tên bước trong kế hoạch này.
4. Ghi bảng "AI sai gì / vì sao" **ngay lúc sửa plan** (`test-plans/design/<scenario>.md`), bảng "AI đọc sai số liệu" ngay lúc review phân tích (`analysis/ai_analysis_review.md`). Report và AI Critique ở cuối chỉ ghép lại.
5. **Quay video ngay từ lúc bắt đầu làm mỗi kịch bản** (SV 29/11): bật OBS khi bắt đầu bước đầu tiên của kịch bản (bước AI sinh plan) và quay liên tục qua sinh plan, review, chạy thử, chạy chính thức; dựng lại sau bằng cách cắt bớt, không quay lại. Lúc chạy: trái = terminal JMeter CLI in tiến độ mỗi 5 giây, phải = `htop -p <PID backend>` (công cụ + resource monitor cùng khung, đề §6, §11); đầu mỗi buổi `whoami && hostname && date`; giọng thật tiếng Việt, **lồng tiếng sau khi quay** để làm nhanh nhất (lúc quay không cần nói); file lời thuyết minh chỉ tạo khi SV yêu cầu, sau khi quay xong hết. Bước nào cần quay được đánh dấu **[QUAY]** để SV tự kiểm tra; agent **không hỏi, không nhắc** về việc quay trong lúc làm, vì câu hỏi đó nằm giữa video sẽ làm hỏng bản quay (SV 29/11). Shot list: `demo/shot_list.md` (chỉ trên máy).
6. Dòng AI-02 ghi cùng lượt với mỗi artifact; các sửa nhỏ trong cùng một bước gộp vào một dòng (SV 29/11). Chạy `prompt_log` cuối mỗi buổi làm.
7. Không sửa tay file `.jtl` hay báo cáo HTML; tên plan đúng `23120046_<Scenario>_<YYYYMMDD>` từ lúc tạo, không đổi tên sau khi chạy (đề §11).

### Lịch quay video

Quay **trong lúc làm**, không để dồn đến cuối: mỗi kịch bản là một buổi quay, bắt đầu từ bước đầu tiên của kịch bản. Các bước có **[QUAY]** cần đang quay; **SV tự kiểm tra**, agent không hỏi hay nhắc trong lúc làm.

| Buổi | Bật OBS khi bắt đầu | Quay liên tục qua | Tắt khi xong | Video |
| --- | --- | --- | --- | --- |
| 1 – Load | **AI sinh plan Load** | AI sinh plan → review, sửa, chạy baseline → chạy chính thức + report view | commit lần chạy chính thức Load | Video 1 – demo Task 1 (đề §6), clip Load |
| 2 – Stress | **AI sinh plan Stress** | sinh plan → review, sửa → chạy chính thức (có reset khóa tài khoản) | commit lần chạy chính thức Stress | Video 1, clip Stress |
| 3 – Spike | **AI sinh plan Spike** | sinh plan → review, sửa → chạy chính thức (có reset) | commit lần chạy chính thức Spike | Video 1, clip Spike |
| 4 – Skill | **Video skill**, sau khi **đã viết xong các skill** | dùng skill trên **một nhóm endpoint**, làm cuối cùng | commit bước video skill | Video 2 – Agent Skill (đề §7) |

Có thể tạm dừng OBS khi chờ lâu hoặc khi nghỉ giữa chừng, nhưng không cắt giữa lệnh chạy và kết quả của nó. Dựng video 1 sau buổi 3 (ghép 3 clip đã cắt bớt, nhắm **6–8 phút**, đề cần ≥ 6 phút – SV 29/11), video 2 sau buổi 4; YouTube Unlisted; link vào README ở bước cập nhật README. Soak không bắt buộc quay.

### Giai đoạn 0 – Chuẩn bị môi trường (≈ 1 giờ)

- [x] **SUT** (29/11: đã chép, DB về bản gốc; chạy thử 7 request của W6 bằng `curl` đều OK, thấy đúng 2 điểm lạ: giá dạng chuỗi với id chẵn, id sai trả `200 {}`) – chép `eshop-sut` từ `../week04/eshop-sut` (đã có `node_modules`, commit upstream `85af3ba`), khôi phục `backend/database.sqlite` về bản gốc. Đã nằm trong `.gitignore`. Khởi động lại backend = DB mới, hết khóa tài khoản.
- [x] **JMeter** (29/11: JMeter 5.6.3 – bản mới nhất trên Apache, đã kiểm SHA-512, chạy được với Java 25; `~/opt/apache-jmeter-5.6.3`, lệnh `jmeter`; chưa cài plugin) – cài Apache JMeter (bản mới nhất, Java 25 đã có), ghi version vào `CLAUDE.md`; thêm plugin nếu cần (ví dụ Ultimate Thread Group cho Spike – SV quyết định). k6 (bonus): SV quyết định có làm không.
- [x] **Theo dõi tài nguyên** (29/11: `htop`, `pidstat` có sẵn; `scripts/monitor-backend.sh <file.csv>` ghi CPU % và RSS của backend mỗi giây, đã chạy thử) – `htop -p <pid backend>` cho khung hình video; file CSV làm số liệu cho ngưỡng chịu tải (Soak).
- [x] **Báo cáo phần cứng** (29/11) – bảng thông số `HW05_Report.md` §1, output lệnh `evidence/hardware/hardware_spec.txt`, ảnh `fastfetch` SV tự chụp `evidence/hardware/fastfetch.png` (hostname `hg`, đề §11). Lưu ý: lúc chụp RAM đã dùng 52 %, swap 74 % → tắt bớt ứng dụng trước mỗi lần chạy chính thức.
- [ ] **Repo** – `git@github-home:thhuon/hcmus-software-testing-hw05.git`, nhánh `master`; để **PRIVATE** khi làm, chuyển **PUBLIC sau khi hoàn thành bài**, lúc nộp (SV 29/11, README nhóm §7.2; đề §14), sau khi kiểm không có token / mật khẩu thật – làm ở bước Nộp.
- [x] **`CLAUDE.md`** – hồ sơ dự án cho agent (29/11).
- [x] **Khung file nộp** – README, `HW05_Report.md`, `AI_Critique.md`, `bugs/BUG_REPORT.md`, AI-02 / AI-03 / AI-05, `prompt_log.md`, các thư mục `test-plans/`, `data/`, `results/`, `reports/`, `evidence/`, `analysis/` (29/11).
- [x] **Phân công nhóm & nơi báo bug** – (a) ✓ SV đã chọn **W6 "Quên mật khẩu rồi mua"** trong file nhóm `HW05_Chon_workflow_Nhom.xlsx` (29/11); đã kiểm W6 đúng đề §5, §6 Task 1 và không trùng W3 (`test-plans/design/workflow.md` §0); đã chép vào bảng README nhóm §7.1. (b) ✓ Báo bug ở **repo nhóm HW02** theo README nhóm §7.4 (SV 29/11): bug đã có issue thì bình luận "HW05" như HW04, bug mới thì issue mới có label `hw: HW05`; môi trường HW05 ở README nhóm §7.5.
- [x] **Bài giảng** – SV thêm `S11.2_Performance Testing.pdf` (29/11): chỉ số tr. 9–10, các loại kiểm thử hiệu năng tr. 18–23, quy trình 7 bước tr. 26–30; dẫn chiếu `[SLIDE] tr. N` trong report, AI-02 và skill. File nằm trong `.gitignore`.
- [ ] **Bản đọc tiếng Việt** (29/11) – đề bài `2026.HW05.Performance Testing_Vi.md` + bản đọc tạm `*.vi.md` của các tài liệu tiếng Anh do agent viết (danh sách trong `CLAUDE.md` mục Language); chỉ để trên máy, không commit (`.gitignore`). SV đọc và duyệt từng tài liệu → agent xóa `.vi.md` tương ứng; còn lại đến bước "Dọn trước khi nộp" thì xóa hết.
- [ ] **Chuẩn bị quay** (SV làm **trước khi AI sinh plan Load**, theo `demo/shot_list.md` §3) – OBS 33: canvas 2880×1620, output 2560×1440 (Lanczos, 30 FPS); ghi Hybrid MP4, encoder **NVIDIA NVENC H.264** (chạy trên GPU, không tranh CPU với JMeter / backend), CQP 20, preset P5, profile high; audio 48 kHz 192 kbps, micro có Noise Suppression + Limiter; nguồn Screen Capture (PipeWire). Quay thử 30 giây kiểm chữ đọc rõ; tắt app riêng tư, giải phóng RAM / swap. OBS bật trong **mọi** lần chạy (kể cả baseline) để số liệu cùng điều kiện; ghi vào phần giới hạn của report.

### Giai đoạn 1 – Thiết kế workflow chung (≈ 1 giờ)

- [x] **Thiết kế workflow** (29/11: `workflow.md` §1–§3, SV duyệt 29/11 – không cố ý login sai, giữ think-time và timeout, mỗi vòng xem 1 chi tiết sản phẩm) – W6 (đã chọn, đã kiểm 29/11): auth-heavy `POST /api/forgot-password`, `/api/reset-password`, `/api/login`; read-heavy `GET /api/products?search=`, `/api/products/:id`; transactional `POST /api/cart`, `/api/checkout` (`CLAUDE.md` bảng Endpoint groups); giải thích workflow phủ từng nhóm, không cho 2 thread dùng cùng một tài khoản cùng lúc (mật khẩu cũ không cần nhớ, xem `workflow.md` §2); think-time giữa các bước; assertion từng request (không chỉ mã trạng thái: chi tiết sản phẩm sai id vẫn trả `200 {}`); xử lý khóa tài khoản: code `+2` mỗi lần sai (khóa ở lần sai thứ 2), khóa 180 s, reset mật khẩu không mở khóa – so với SRS (3 lần, 30 s) và các issue HW02 → `test-plans/design/workflow.md` §2–§3.
- [x] **Dữ liệu CSV** (29/11: `data/users.csv` **100 tài khoản** = trần 100 thread mỗi plan (đề xuất của agent, SV duyệt), mỗi thread giữ 1 tài khoản suốt lượt chạy bằng `__CSVRead` nên không cần dư; `data/products.csv` 10 dòng, `data/orders.csv` 10 dòng; đã chạy thử trên backend và trên JMeter; nguồn từng con số ở `workflow.md` §4, SV duyệt 29/11) – tăng cường độ tải chủ yếu bằng `think_scale` (giảm think-time), không bằng tăng thread.
- [x] **Tiêu chí hiệu năng** (29/11: `workflow.md` §5, mỗi kịch bản một dòng – bản lần 3, SV duyệt 29/11: rút gọn từ 8 tiêu chí, bỏ throughput ≥ 95 % ở Load; ngưỡng suy ra từ chính hệ thống – baseline đo ở bước review Load, tải yêu cầu của plan, giới hạn của backend; SV duyệt bản lần 2 ngày 29/11, bản lần 1 lấy ngưỡng cố định từ slide đã bỏ) ([SLIDE] tr. 27 về quy trình) – cách xác định điểm bão hòa, điểm gãy của Stress và tải ổn định tối đa (điểm bắt đầu của soak) → report §2.2.

### Giai đoạn 2 – Load (≈ 2 giờ, buổi quay 1)

Lần chạy thử (baseline, chạy thử plan) không phải lần chạy chính thức, không nộp; vẫn nằm trong bản quay, khi dựng có thể cắt.

- [ ] **[QUAY] AI sinh plan Load** – `whoami && hostname && date`; `test-plans/23120046_Load_<YYYYMMDD>.jmx`: setUp đăng ký tài khoản, 7 sampler W6, `__CSVRead` + CSV Data Set, HTTP Header Manager, JSON Extractor, think-time, assertion theo `workflow.md` §1, listener thứ nhất (ví dụ Summary Report); tham số (thread, ramp-up, thời lượng, think-time) do AI đề xuất kèm lý do. Lưu nguyên văn bản AI sinh (`[Load][plan]`).
- [ ] **[QUAY] Review & sửa Load** – SV soát ramp-up / think-time / số thread / assertion yếu / thiếu xử lý khóa tài khoản; ghi bảng "AI sai gì / vì sao" → `test-plans/design/load.md` (`[Load][review]`). Chạy thử **baseline** 1 thread, không think-time, 20 vòng trên backend mới → điền `p95_base` vào `workflow.md` §5.
- [ ] **[QUAY] Chạy chính thức Load** – khởi động lại backend; giới thiệu plan trong JMeter GUI; chạy CLI `jmeter -n -t <plan> -l results/load/<plan>.jtl -e -o reports/load -Jsummariser.interval=5` cạnh `htop -p <PID>`; chụp ảnh JMeter + `htop` → `evidence/load/`; nạp `.jtl` vào listener của plan trong GUI và mở HTML report → commit `[Load][run]`.

### Giai đoạn 3 – Stress & Spike (≈ 2 giờ, buổi quay 2 và 3)

- [ ] **[QUAY] Stress: AI sinh plan → review & sửa → chạy chính thức** – các bước như Load: tăng tải từng bậc (giảm `think_scale`, tối đa 100 thread); listener thứ hai (khác Load, ví dụ Aggregate Report); khởi động lại backend trước mỗi lần chạy; chỉ khi `.jtl` có login bị 403 mới làm và ghi đủ các bước reset khóa tài khoản (`workflow.md` §3 → `evidence/lockout/`), không có 403 thì report ghi số 403 = 0 làm bằng chứng (SV 29/11); `test-plans/design/stress.md`.
- [ ] **[QUAY] Spike: AI sinh plan → review & sửa → chạy chính thức** – tải nền thấp + đợt tăng vọt ngắn; listener thứ ba (ví dụ View Results Tree chỉ ghi lỗi, hoặc Response Time Graph); khởi động lại backend trước lần chạy; reset khóa tài khoản đầy đủ chỉ khi có 403 (như Stress); `test-plans/design/spike.md`.
- [ ] **Soak / endurance** (không bắt buộc quay) – 10–15 phút ở tải ổn định tối đa tìm được từ Stress (`workflow.md` §5); ghi RPS ổn định tối đa, trần bộ nhớ, CPU của `node` (số cụ thể; CSV tài nguyên bằng `scripts/monitor-backend.sh evidence/soak/resources.csv` – chỉ Soak cần, SV 29/11) → `results/soak/`, `reports/soak/`, report §6.
- [ ] **Bug / vấn đề hiệu năng** – lỗi 5xx, crash, hồi quy chức năng → `bugs/BUG_REPORT.md` + issue có ảnh (repo nhóm HW02, README nhóm §7.4).

### Giai đoạn 4 – Phân tích bằng AI (Task 2, ≈ 1 giờ)

- [ ] **AI phân tích `.jtl`** – đưa 3 file `.jtl` (+ soak) cho AI, yêu cầu phân tích và đề xuất ngưỡng (p95, error rate, throughput) → `analysis/ai_analysis.md` (nguyên văn output).
- [ ] **Săn chỗ AI đọc sai** – mỗi chỗ sai: giá trị đúng tính từ `.jtl` (script tính lại p95 / avg / error rate), giải thích lỗi → `analysis/ai_analysis_review.md`.
- [ ] **Đề xuất tối ưu** – AI đề xuất (index DB, connection pool, SQLite WAL, …); SV phân loại khả thi / ảo giác kèm lý do dựa trên code `backend/` → `analysis/ai_analysis_review.md` §3.

### Giai đoạn 5 – Đề xuất CI hiệu năng (Task 3, ≈ 0,5 giờ)

- [ ] **Mô hình continuous performance testing** – theo dõi commit của SUT, quyết định có chạy test không (đường dẫn file thay đổi, nhãn), so p95 với baseline, cảnh báo hồi quy; sơ đồ (Mermaid) + đánh đổi chi phí / báo động giả → `HW05_Report.md` §8.

### Giai đoạn 6 – Agent Skill (≈ 1 giờ, buổi quay 4)

- [ ] **Viết skill performance testing** – skill chung theo chủ đề (không nhắc HW05 / EShop): thiết kế workflow → CSV → sinh plan theo kịch bản → review → chạy CLI + bằng chứng → phân tích `.jtl` + săn chỗ AI sai → đề xuất CI; script tính số liệu từ `.jtl`. Rút ra trong lúc làm Load, dùng cho Stress / Spike.
- [ ] **[QUAY] Video skill** (video 2) – làm **sau cùng, khi đã viết xong các skill**: dùng skill từ đầu đến cuối trên trọn **một nhóm endpoint** (đề §7; SV chọn nhóm, đề xuất read-heavy vì ngắn và không đụng khóa tài khoản); lần chạy trong video này là chạy riêng cho nhóm endpoint đó, không thay 3 lần chạy chính thức; YouTube Unlisted.

### Giai đoạn 7 – Tài liệu & nộp (≈ 1,5 giờ)

- [ ] **`HW05_Report.md`** – ghép từ các file design / analysis; bảng phần cứng, kết quả 3 kịch bản + soak, ngưỡng chịu tải, bug, đề xuất CI.
- [ ] **`AI_Critique.md`** – 200–300 từ (đề §10).
- [ ] **Biểu mẫu AI** – `prompt_log.md` (skill logging-ai-prompts), tổng AI-02 §4–§6, AI-03, AI-05.
- [ ] **`README.md`** – bảng tự đánh giá + test summary: kịch bản đã chạy, nhóm endpoint, ngưỡng chịu tải (số), số bug / vấn đề hiệu năng, link 2 video; điền bảng kiểm thời điểm của từng yêu cầu video (`demo/shot_list.md` §4) trước khi dán link.
- [ ] **Dọn trước khi nộp** – xóa khỏi repo và bản nộp: đề bài `2026.HW05.Performance Testing_En.md` / `_Vi.md` / `.pdf`, các bản đọc tạm `*.vi.md` còn lại (chỉ có trên máy), slide `S11.2_Performance Testing.pdf`, các bản tiếng Việt của skill (`*.vi.md`), file kế hoạch video (`demo/`, chỉ trên máy); sửa các chỗ còn nhắc tới chúng (`README.md`, `CLAUDE.md`, `skills/README.md`).
- [ ] **Nộp** – chuyển repo sang PUBLIC (xem mục Repo ở Giai đoạn 0); `git_log.txt`, PDF (report, AI Critique, AI-02, …) trong `pdf/`, zip `23120046_HW05_AI_Performance_<điểm>.zip` → Moodle.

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
- Video: JMeter và trình theo dõi tài nguyên cùng khung hình, giọng thật của SV (lồng tiếng sau khi quay).
- Báo cáo phần cứng có hostname trùng các bài trước (`hg`).
- Thiếu tài liệu bắt buộc → 0 điểm; nộp trễ không được chấp nhận; chép bài (kể cả prompt) → 0 điểm cả hai.
