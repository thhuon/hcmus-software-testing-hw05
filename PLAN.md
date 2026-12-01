# HW05-AI – Kế hoạch làm bài & ghi chú

> File nội bộ để theo dõi tiến độ — **không bắt buộc nộp** (có thể để trong zip như "supporting material").
> Đề bài và bài giảng S11.2: tài liệu môn học, bản trên máy đã chuyển sang `../hw05-local/` (không nộp) · Quy định: `../___2026.Homework.Policies.md` · Hồ sơ dự án cho agent: `CLAUDE.md`
>
> Các bước được gọi bằng **tên** (ví dụ "AI sinh plan Load", "Review & sửa Load"), không dùng mã viết tắt (SV 29/11).

| Sinh viên | MSSV | Bài tập | Tên file nộp |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW05-AI (cá nhân) | `23120046_HW05_AI_Performance_100_part1.zip` + `_part2.zip` (`results/`, `evidence/`) |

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
5. **Chỉ quay khi đề bắt buộc** (SV 30/11: máy không đủ tài nguyên để quay suốt). Đề chỉ bắt buộc 2 video: **video Task 1** = các lần chạy có JMeter và trình theo dõi tài nguyên cùng khung, tổng ≥ 6 phút, được chia mỗi kịch bản một clip, thuyết minh tiếng Việt bằng giọng SV (đề §6 Task 1, §11); **video skill** = dùng skill trọn một nhóm endpoint (đề §7). Vì vậy chỉ quay **3 lần chạy chính thức** Load, Stress, Spike và video skill. **Không quay:** AI sinh plan, review, sửa, chạy thử, Soak, Task 2–3 – đề chỉ cần ảnh chụp mỗi lần chạy và ghi lại các bước bằng chữ. Quay đúng lần chạy chính thức để video khớp `.jtl` và report được nộp (đề §11). **Baseline:** bật OBS quay trong lúc chạy baseline (vài giây) rồi bỏ đoạn đó, để baseline cùng điều kiện tài nguyên với lần chạy chính thức (SV 30/11). Lúc chạy: trái = terminal JMeter CLI in tiến độ mỗi 5 giây, phải = `htop -p <PID backend>`; `whoami && hostname && date` đầu mỗi clip không bắt buộc (vài giây); giọng thật tiếng Việt, **lồng tiếng sau khi quay** (lúc quay không cần nói), giải thích W6 bằng lời thuyết minh đè lên hình lúc chạy; file lời thuyết minh chỉ tạo khi SV yêu cầu, sau khi quay xong hết. Bước cần quay có dấu **[QUAY]** để SV tự kiểm tra; agent **không hỏi, không nhắc** về việc quay trong lúc làm (SV 29/11). Shot list: shot list (chỉ trên máy).
6. Dòng AI-02 ghi cùng lượt với mỗi artifact; các sửa nhỏ trong cùng một bước gộp vào một dòng (SV 29/11). Chạy `prompt_log` cuối mỗi buổi làm.
7. Không sửa tay file `.jtl` hay báo cáo HTML; tên plan đúng `23120046_<Scenario>_<YYYYMMDD>` từ lúc tạo, không đổi tên sau khi chạy (đề §11).

### Lịch quay video

Chỉ quay khi đề bắt buộc (SV 30/11). Các bước có **[QUAY]** cần đang quay; **SV tự kiểm tra**, agent không hỏi hay nhắc trong lúc làm.

| Clip | Bật OBS | Quay gì | Tắt | Dùng cho |
| --- | --- | --- | --- | --- |
| Load | ngay trước khi khởi động lại backend cho lần chạy chính thức Load | khởi động lại backend → chạy CLI cạnh `htop` → chụp ảnh → nạp `.jtl` vào Summary Report, mở HTML report | sau khi mở report | Video 1 (đề §6), clip Load |
| Stress | ngay trước lần chạy chính thức Stress | (nếu lần trước có 403: các bước reset) → khởi động lại backend → chạy → chụp ảnh → Aggregate Report + HTML report | sau khi mở report | Video 1, clip Stress |
| Spike | ngay trước lần chạy chính thức Spike | như Stress, listener thứ ba | sau khi mở report | Video 1, clip Spike |
| Skill | khi bắt đầu bước Video skill, sau khi **đã viết xong các skill** | dùng skill trọn **một nhóm endpoint** | khi xong | Video 2 (đề §7) |
| Baseline | lúc chạy baseline Load | chỉ để cùng điều kiện tài nguyên | ngay khi baseline xong | **không dùng**, xóa đoạn quay |

Không cắt giữa lệnh chạy và kết quả của nó. Dựng video 1 sau clip Spike: **ghép 3 clip thành 1 video**, có thẻ tiêu đề "1. Load", "2. Stress", "3. Spike" trước mỗi phần; **không tua nhanh** (đề chỉ cần ≥ 6 phút, không giới hạn trên), chỉ cắt các đoạn chuyển sang VS Code / màn hình không liên quan, đoạn gõ lệnh quá nhanh thì làm chậm một chút; phụ đề tiếng Việt giải thích ngắn từng bước, không in lại câu lệnh (SV 30/11). Bản dựng 30/11: `~/Videos/hw05/task1/task1_demo.mp4`, 23:30, video 2 sau khi quay skill; YouTube Unlisted; link vào README ở bước cập nhật README. Đoạn đã quay lúc AI sinh plan Load không dùng.

### Giai đoạn 0 – Chuẩn bị môi trường (≈ 1 giờ)

- [x] **SUT** (29/11: đã chép, DB về bản gốc; chạy thử 7 request của W6 bằng `curl` đều OK, thấy đúng 2 điểm lạ: giá dạng chuỗi với id chẵn, id sai trả `200 {}`) – chép `eshop-sut` từ `../week04/eshop-sut` (đã có `node_modules`, commit upstream `85af3ba`), khôi phục `backend/database.sqlite` về bản gốc. Đã nằm trong `.gitignore`. Khởi động lại backend = DB mới, hết khóa tài khoản.
- [x] **JMeter** (29/11: JMeter 5.6.3 – bản mới nhất trên Apache, đã kiểm SHA-512, chạy được với Java 25; `~/opt/apache-jmeter-5.6.3`, lệnh `jmeter`; chưa cài plugin) – cài Apache JMeter (bản mới nhất, Java 25 đã có), ghi version vào `CLAUDE.md`; thêm plugin nếu cần (ví dụ Ultimate Thread Group cho Spike – SV quyết định). k6 (bonus): SV quyết định có làm không.
- [x] **Theo dõi tài nguyên** (29/11: `htop`, `pidstat` có sẵn; `scripts/monitor-backend.sh <file.csv>` ghi CPU % và RSS của backend mỗi giây, đã chạy thử) – `htop -p <pid backend>` cho khung hình video; file CSV làm số liệu cho ngưỡng chịu tải (Soak).
- [x] **Báo cáo phần cứng** (29/11) – bảng thông số `HW05_Report.md` §1, output lệnh `evidence/hardware/hardware_spec.txt`, ảnh `fastfetch` SV tự chụp `evidence/hardware/fastfetch.png` (hostname `hg`, đề §11). Lưu ý: lúc chụp RAM đã dùng 52 %, swap 74 % → tắt bớt ứng dụng trước mỗi lần chạy chính thức.
- [ ] **Repo** – `git@github-home:thhuon/hcmus-software-testing-hw05.git`, nhánh `master`; để **PRIVATE** khi làm, chuyển **PUBLIC sau khi hoàn thành bài**, lúc nộp (SV 29/11, README nhóm §7.2; đề §14), sau khi kiểm không có token / mật khẩu thật – làm ở bước Nộp.
- [x] **`CLAUDE.md`** – hồ sơ dự án cho agent (29/11).
- [x] **Khung file nộp** – README, `HW05_Report.md`, `AI_Critique.md`, `bugs/BUG_REPORT.md`, AI-02 / AI-03 / AI-05, `prompt_log.md`, các thư mục `test-plans/`, `data/`, `results/`, `reports/`, `evidence/`, `analysis/` (29/11).
- [x] **Phân công nhóm & nơi báo bug** – (a) ✓ SV đã chọn **W6 "Quên mật khẩu rồi mua"** trong file nhóm `HW05_Chon_workflow_Nhom.xlsx` (29/11); đã kiểm W6 đúng đề §5, §6 Task 1 và không trùng W3 (`test-plans/design/workflow.md` §0); đã chép vào bảng README nhóm §7.1. (b) ✓ Báo bug ở **repo nhóm HW02** theo README nhóm §7.4 (SV 29/11): bug đã có issue thì bình luận "HW05" như HW04, bug mới thì issue mới có label `hw: HW05`; môi trường HW05 ở README nhóm §7.5.
- [x] **Bài giảng** – SV thêm slide S11.2 (29/11): chỉ số tr. 9–10, các loại kiểm thử hiệu năng tr. 18–23, quy trình 7 bước tr. 26–30; dẫn chiếu `[SLIDE] tr. N` trong report, AI-02 và skill. Không commit; bản trên máy ở `../hw05-local/`.
- [x] **Bản đọc tiếng Việt** (29/11; 01/12: các bản còn lại chuyển sang `../hw05-local/`) – đề bài tiếng Việt + bản đọc tạm `*.vi.md` của các tài liệu tiếng Anh do agent viết (danh sách trong `CLAUDE.md` mục Language); chỉ để trên máy, không commit (`.gitignore`). SV đọc và duyệt từng tài liệu → agent xóa `.vi.md` tương ứng; còn lại đến bước "Dọn trước khi nộp" thì xóa hết.
- [x] **Chuẩn bị quay** (30/11: đã quay baseline và 3 lần chạy chính thức) (SV làm **trước khi chạy baseline Load**, theo shot list §3) – OBS 33: canvas 2880×1620, output 2560×1440 (Lanczos, 30 FPS); ghi Hybrid MP4, encoder **NVIDIA NVENC H.264** (chạy trên GPU, không tranh CPU với JMeter / backend), CQP 20, preset P5, profile high; audio 48 kHz 192 kbps, micro có Noise Suppression + Limiter; nguồn Screen Capture (PipeWire). Nếu máy nặng: output 1920×1080. Quay thử 30 giây kiểm chữ đọc rõ; tắt app riêng tư, giải phóng RAM / swap. OBS quay trong 3 lần chạy chính thức và cả lúc chạy baseline (bỏ đoạn quay baseline) để số liệu cùng điều kiện; ghi vào phần giới hạn của report.

### Giai đoạn 1 – Thiết kế workflow chung (≈ 1 giờ)

- [x] **Thiết kế workflow** (29/11; viết lại ở mức high level 29/11) – `test-plans/design/workflow.md`: 7 bước W6, độ phủ 3 nhóm endpoint, kiểm W6 so với đề và quy định nhóm, các nguyên tắc chung của 3 plan (cùng workflow, mỗi người dùng ảo một tài khoản, think-time thay đổi theo người dùng, assertion kiểm nội dung, bước lỗi thì bỏ vòng, có timeout, khởi động lại backend trước mỗi lần chạy, chạy CLI), cách xử lý khóa tài khoản, cách đánh giá kết quả từng kịch bản. **Không có con số nào**: SV duyệt workflow và cách làm, **không duyệt các thông số** agent đề xuất (SV 29/11); mọi con số chốt ở review từng kịch bản, kèm nguồn trong `test-plans/design/sources.md`.
- [x] **Dữ liệu CSV** (29/11) – `data/users.csv`, `data/products.csv`, `data/orders.csv` đã tạo và chạy thử trên backend và JMeter; mỗi người dùng ảo giữ 1 tài khoản suốt lượt chạy. Số dòng hiện tại là **đề xuất của agent**, chưa phải số đã chốt: số tài khoản phải ≥ số thread lớn nhất, chốt ở review các kịch bản (sinh lại bằng `scripts/make-users-csv.py <số dòng>` nếu cần).
- [x] **Tiêu chí hiệu năng** (29/11) – cách đánh giá từng kịch bản ở `workflow.md` §6 (Load: không lỗi, độ trễ gần baseline; Stress: điểm bão hòa, điểm gãy, tải ổn định tối đa; Spike: lỗi sau đợt tăng vọt, có hồi phục; Soak: ngưỡng chịu tải bằng số), [SLIDE] tr. 27 về quy trình. Hệ số dung sai, số bậc, thời lượng **chốt ở review từng kịch bản** kèm nguồn (`sources.md`), không nằm trong `workflow.md` → report §2.2.

### Giai đoạn 2 – Load (≈ 2 giờ; chỉ quay lần chạy chính thức)

Lần chạy thử (baseline, chạy thử plan) không phải lần chạy chính thức, không nộp, không dùng trong video (baseline vẫn bật OBS quay để cùng điều kiện, rồi bỏ đoạn quay).

- [x] **AI sinh plan Load** (29/11, Prompt053) – `whoami && hostname && date`; `test-plans/23120046_Load_<YYYYMMDD>.jmx`: setUp đăng ký tài khoản, 7 sampler W6, `__CSVRead` + CSV Data Set, HTTP Header Manager, JSON Extractor, think-time, assertion kiểm nội dung theo `workflow.md` §4, listener thứ nhất (ví dụ Summary Report); tham số (thread, ramp-up, thời lượng, think-time) do AI đề xuất kèm lý do. Lưu nguyên văn bản AI sinh (`[Load][plan]`).
- [x] **Review & sửa Load** (30/11: 8 dòng "AI sai gì" trong `load.md` §4.2, baseline 100 vòng; nguyên nhân SV chốt 01/12) – SV soát ramp-up / think-time / số thread / assertion yếu / thiếu xử lý khóa tài khoản; ghi bảng "AI sai gì / vì sao" → `test-plans/design/load.md` (`[Load][review]`). Chạy thử **baseline** (một người dùng, không think-time, trên backend mới; số vòng chốt trong review) → ghi `p95_base` vào `load.md`.
- [x] **[QUAY] Chạy chính thức Load** (30/11 02:49–02:55: 4 655 request đo, 0 lỗi, 0 login 403, p95 trong ngưỡng; `load.md` §5) – khởi động lại backend; chạy CLI `jmeter -n -t <plan> -l results/load/<plan>.jtl -e -o reports/load -Jsummariser.interval=5` cạnh `htop -p <PID>`; chụp ảnh JMeter + `htop` → `evidence/load/`; nạp `.jtl` vào listener của plan trong GUI và mở HTML report → commit `[Load][run]`.
- [x] **Viết skill `performance-testing`** (30/11: `skills/performance-testing/` – SKILL.md, review-rubric.md, `templates/scenario-design.md`; nguồn chung `skills/SOURCES.md`) (SV 30/11: ngay sau lần chạy chính thức Load, để dùng cho Stress / Spike / Soak và giảm prompt tay) – chung theo chủ đề, không nhắc HW05 / EShop, giá trị của bài nằm trong `CLAUDE.md`; dùng được cho mọi kịch bản: chọn endpoint và workflow → dữ liệu CSV → thông số từng kịch bản kèm nguồn (`sources.md`) → sinh plan JMeter → review plan theo các lỗi AI đã gặp ở Load (phạm vi assertion, assertion chỉ kiểm mã 200, khóa tài khoản, quên khởi động lại backend, think-time / ramp-up không nguồn, lệnh chạy, độ chia report) + bảng "AI sai gì / vì sao" → baseline → chạy CLI cạnh `htop`, ảnh, đếm 403, reset khi cần. **Quy tắc cho kịch bản mới của một workflow đã có:** bắt đầu từ plan đã review, chỉ đổi thread group, `think_scale`, thời lượng và listener; review có bước so sánh (diff) sampler, assertion, extractor với plan Load – phải giống hệt, vì đề §6 yêu cầu 3 plan cùng một workflow (nội dung), không quy định cách sinh plan (commit `[skill]`).

### Giai đoạn 3 – Stress & Spike (≈ 2 giờ; chỉ quay 2 lần chạy chính thức)

- [x] **Stress: sinh plan bằng skill `performance-testing` → review & sửa → [QUAY] chạy chính thức** (30/11: chạy chính thức 17:34:58–17:41:38, 0 lỗi, 0 lần 403; kết quả `stress.md` §5) (chỉ quay lần chạy chính thức) – plan bắt đầu từ plan Load đã review, workflow giữ nguyên (so sánh sampler / assertion với plan Load trong bảng review); các bước như Load: tăng tải từng bậc (cách tăng, số bậc, số thread chốt ở review Stress, kèm nguồn); listener thứ hai (khác Load, ví dụ Aggregate Report); khởi động lại backend trước mỗi lần chạy; chỉ khi `.jtl` có login bị 403 mới làm và ghi đủ các bước reset khóa tài khoản (`workflow.md` §5 → `evidence/lockout/`), không có 403 thì report ghi số 403 = 0 làm bằng chứng (SV 29/11); `test-plans/design/stress.md`.
- [x] **Spike: sinh plan bằng skill `performance-testing` → review & sửa → [QUAY] chạy chính thức** (30/11: chạy chính thức 19:12:03–19:16:33, 0 lỗi, 0 lần 403, không hồi phục trong 180 s; kết quả `spike.md` §5) (chỉ quay lần chạy chính thức) – workflow giữ nguyên như Stress; tải nền thấp + đợt tăng vọt ngắn; listener thứ ba (ví dụ View Results Tree chỉ ghi lỗi, hoặc Response Time Graph); khởi động lại backend trước lần chạy; reset khóa tài khoản đầy đủ chỉ khi có 403 (như Stress); `test-plans/design/spike.md`.
- [x] **Soak / endurance** (30/11: chạy chính thức 19:57:14–20:12:14, 0 lỗi, 0 lần 403; 275 req/s giữ 75 s rồi 134 req/s, p95 249 ms đến hết; RSS max 108,6 MB, +0,55 MB/phút; kết quả `soak.md` §5) (không quay; plan sinh bằng skill `performance-testing`) – khoảng 10–15 phút (đề §6) ở tải ổn định tối đa tìm được từ Stress (`workflow.md` §6; SV 30/11: 20 thread, `think_scale` 0,02 = bậc 1 của Stress, `stress.md` §6 Run 3); ghi RPS ổn định tối đa, trần bộ nhớ, CPU của `node` (số cụ thể; CSV tài nguyên bằng `scripts/monitor-backend.sh evidence/soak/resources.csv` – chỉ Soak cần, SV 29/11) → `results/soak/`, `reports/soak/`, report §6.
- [x] **Bug / vấn đề hiệu năng** (30/11: issue [#119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119) + bình luận HW05 trên #14) – lỗi 5xx, crash, hồi quy chức năng, nút thắt ghi SQLite từ Stress (throughput dừng ở ≈ 146 req/s từ 40 thread, `stress.md` §5, §6 Run 4) và mức chậm kéo dài sau đợt tăng vọt của Spike (p95 ≈ 30 ms so với 5 ms trước đỉnh, `spike.md` §5, §6 Run 4) – chung một issue → `bugs/BUG_REPORT.md` + issue có ảnh (repo nhóm HW02, README nhóm §7.4).

### Giai đoạn 4 – Phân tích bằng AI (Task 2, ≈ 1 giờ)

- [x] **Viết skill `analyzing-performance-results`** (30/11: `skills/analyzing-performance-results/` – SKILL.md, review-rubric.md, `scripts/jtl_stats.py` khớp số với HTML report của JMeter) (SV 30/11: trước Task 2, dùng cho cả Task 2) – script tính số liệu từ `.jtl` (p95 theo label, lỗi theo mã, throughput theo cửa sổ thời gian) → AI phân tích và đề xuất ngưỡng → săn chỗ AI đọc sai, dẫn giá trị đúng từ `.jtl` → phân loại đề xuất tối ưu khả thi / ảo giác bằng code (commit `[skill]`). Ba bước dưới đây làm bằng skill này.
- [x] **AI phân tích `.jtl`** (30/11, Prompt090, phiên riêng) – đưa 3 file `.jtl` (+ soak) cho AI, yêu cầu phân tích và đề xuất ngưỡng (p95, error rate, throughput) → `analysis/ai_analysis.md` (nguyên văn output).
- [x] **Săn chỗ AI đọc sai** (30/11: 9 chỗ, SV chốt verdict) – mỗi chỗ sai: giá trị đúng tính từ `.jtl` (script tính lại p95 / avg / error rate), giải thích lỗi → `analysis/ai_analysis_review.md`.
- [x] **Đề xuất tối ưu** (30/11: 7 đề xuất, kiểm WAL bằng lần chạy thật, SV chốt phân loại) – AI đề xuất (index DB, connection pool, SQLite WAL, …); SV phân loại khả thi / ảo giác kèm lý do dựa trên code `backend/` → `analysis/ai_analysis_review.md` §3.

### Giai đoạn 5 – Đề xuất CI hiệu năng (Task 3, ≈ 0,5 giờ)

- [x] **Mô hình continuous performance testing** (30/11: `HW05_Report.md` §8 – 3 tầng PR / main / nightly, chạy theo cặp baseline–candidate, quy tắc hồi quy max(1,5 × base, base + 5 ms) là giả định, sơ đồ Mermaid, bảng đánh đổi) – theo dõi commit của SUT, quyết định có chạy test không (đường dẫn file thay đổi, nhãn), so p95 với baseline, cảnh báo hồi quy; sơ đồ (Mermaid) + đánh đổi chi phí / báo động giả → `HW05_Report.md` §8.

### Giai đoạn 6 – Agent Skill: hoàn thiện và quay video (≈ 1 giờ; quay video skill sau cùng)

- [x] **Hoàn thiện 2 skill** (01/12: thêm cách xử lý nhóm endpoint không đăng nhập / không ghi dữ liệu, chạy thử khô 2 bước đầu trên nhóm read-heavy rồi sửa 4 chỗ chưa rõ; AI-02 #S13) – `performance-testing` (viết sau Load, đã dùng cho Stress / Spike / Soak) và `analyzing-performance-results` (viết trước Task 2): bổ sung các lỗi AI gặp thêm khi dùng, chạy tự review theo rubric. Dùng lại skill đã có: `recording-test-demo-videos`, `logging-ai-prompts`, `writing-test-reports`, `writing-bug-reports`, `git-commit-conventions`. Task 3 không cần skill riêng.
- [x] **[QUAY] Video skill** (01/12 03:05–04:50: **phiên dùng skill đã xong**; video dựng 20:34, YouTube https://youtu.be/q6rgMV8Yvl0, link + timeline ở README §3, report §10 – workflow, dữ liệu, thông số, plan Load (review tìm 2 lỗi thật, đã sửa), baseline, chạy chính thức Load (0 lỗi, p95 không đạt), plan Stress / Spike (Same workflow + smoke), thống kê, AI phân tích (subagent), săn 5 chỗ đọc sai; 48 commit `64bb78d`…`30ec73e`; video 2; SV 01/12: plan tên `23120046_ReadHeavy_<Scenario>_<date>.jmx` trong các thư mục `…/skill-demo/`, phân tích = Statistics + AI phân tích + săn chỗ đọc sai, Stress / Spike chỉ kiểm "Same workflow" + 1 smoke run; chi tiết `CLAUDE.md` "Skill demo", cảnh quay trong shot list) – làm **sau cùng, khi đã hoàn thiện 2 skill**: dùng skill từ đầu đến cuối trên **nhóm read-heavy của W6** (tìm kiếm + chi tiết sản phẩm; SV 30/11 – không lấy endpoint ngoài W6, nhóm này dùng riêng được, không cần đăng nhập, không đụng khóa tài khoản); skill **sinh cả 3 loại plan** (Load, Stress, Spike) cho nhóm này nhưng **chỉ chạy một kịch bản** (Load) rồi phân tích `.jtl` bằng `analyzing-performance-results` (SV 30/11, phương án (b): cho thấy skill xử lý được mọi loại kịch bản mà không phải chạy thêm; đề §7 chỉ yêu cầu "end to end on a complete endpoint group"); kết quả để riêng ở `results/skill-demo/`, `reports/skill-demo/`, không thay 3 lần chạy chính thức; YouTube Unlisted.

### Giai đoạn 7 – Tài liệu & nộp (≈ 1,5 giờ)

- [x] **`HW05_Report.md`** (30/11; còn link video skill ở §10) – ghép từ các file design / analysis; bảng phần cứng, kết quả 3 kịch bản + soak, ngưỡng chịu tải, bug, đề xuất CI.
- [ ] **`AI_Critique.md`** (01/12: agent viết nháp 288 từ theo yêu cầu SV – SV review, sửa, xóa mục Evidence trước khi nộp) – 200–300 từ (đề §10).
- [x] **Biểu mẫu AI** (01/12: AI-02 §4–§6, AI-03 §2–§5 bản nháp; còn SV ký và ghi ngày, review các ô `[SV điền]` của AI-02) – `prompt_log.md` (skill logging-ai-prompts), tổng AI-02 §4–§6, AI-03, AI-05.
- [x] **`README.md`** (01/12: tự đánh giá 100/100 theo SV; link 2 video; bảng kiểm yêu cầu video của shot list §4 đã điền) – bảng tự đánh giá + test summary: kịch bản đã chạy, nhóm endpoint, ngưỡng chịu tải (số), số bug / vấn đề hiệu năng, link 2 video.
- [x] **Dọn trước khi nộp** (01/12) – đề bài (En / Vi, `.md` / `.pdf`), slide S11.2, các bản `*.vi.md`, shot list: gỡ khỏi repo, chuyển sang `../hw05-local/` (không xóa hẳn, không nộp); sửa các chỗ còn nhắc tới chúng (`CLAUDE.md`, `PLAN.md`).
- [ ] **Nộp** (01/12: PDF, `git_log.txt`, zip 2 phần đã tạo; repo PUBLIC (SV, 01/12); còn kéo ảnh vào #119 và comment ở #14, nộp Moodle) – chuyển repo sang PUBLIC (xem mục Repo ở Giai đoạn 0); `git_log.txt`, PDF (report, AI Critique, AI-02, …) trong `pdf/`, zip `23120046_HW05_AI_Performance_100_part1.zip` + `_part2.zip` (`results/`, `evidence/`) → Moodle.

## 1. Hướng dẫn chạy

Có **hai loại chạy khác nhau**, lệnh khác nhau, đừng lẫn:

| | **Baseline** (mục 1.2) | **Lần chạy chính thức** (mục 1.3) |
| --- | --- | --- |
| Mục đích | Đo `p95_base` lúc chỉ có 1 người dùng, làm mốc cho ngưỡng p95 | Kết quả nộp bài: `.jtl`, HTML report, ảnh |
| Kịch bản | Chỉ Load, **một lần**, trước lần chạy chính thức Load | Load, Stress, Spike (Soak cùng cách, không quay) |
| Lệnh khác ở chỗ | `-Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=100`, ghi vào `scratch/` | Không có `-J` thông số (dùng giá trị mặc định đã chốt trong plan), ghi vào `results/` và `reports/` |
| Lưu ở | `scratch/` – **không commit** | `results/<kịch bản>/`, `reports/<kịch bản>/`, `evidence/<kịch bản>/` – commit |
| Thời gian | Khoảng 5 giây | Load khoảng 6 phút |
| Quay video | **Không dùng trong video.** OBS vẫn ghi trong lúc chạy rồi **xóa đoạn đó** – chỉ để baseline cùng điều kiện tài nguyên với lần chạy chính thức (SV 30/11) | **[QUAY]** – từ lúc khởi động lại backend đến khi mở xong report |
| Chụp ảnh | Không | Có (mục 1.4) |

File theo từng kịch bản (tên plan có ngày tạo, chốt khi sinh plan; lệnh chạy chính thức của mỗi kịch bản cũng ghi ở mục "Official run" của file design `test-plans/design/<kịch bản>.md`):

| Kịch bản | Plan | `.jtl` | HTML report | Ảnh | Listener để mở `.jtl` | Quay |
| --- | --- | --- | --- | --- | --- | --- |
| Load | `test-plans/23120046_Load_20261129.jmx` | `results/load/23120046_Load_20261129.jtl` | `reports/load/` | `evidence/load/` | Summary Report | [QUAY] |
| Stress | `test-plans/23120046_Stress_<YYYYMMDD>.jmx` | `results/stress/…` | `reports/stress/` | `evidence/stress/` | Aggregate Report | [QUAY] |
| Spike | `test-plans/23120046_Spike_<YYYYMMDD>.jmx` | `results/spike/…` | `reports/spike/` | `evidence/spike/` | listener thứ ba | [QUAY] |
| Soak | plan soak | `results/soak/…` | `reports/soak/` | `evidence/soak/` + `resources.csv` | – | không |

### 1.1 Khởi động và dừng backend (dùng cho cả hai loại chạy)

Mỗi lần chạy, dù baseline hay chính thức, đều dùng **backend vừa khởi động**: DB tạo lại, hết khóa tài khoản, giỏ hàng trống.

1. Tắt ứng dụng nặng, kiểm RAM / swap còn trống: `free -h`.
2. Nếu backend cũ còn chạy, dừng nó bằng đúng PID cũ: `kill <PID cũ>`, rồi `ps -p <PID cũ>` không còn dòng nào. **Không dùng `pkill` hay `killall node`** – máy còn ứng dụng Node khác.
3. **Terminal 1 – khởi động backend:**

   ```bash
   cd ~/source/software-testing/week05/eshop-sut/backend
   node server.js > /dev/null 2>&1 &
   BPID=$!
   echo "backend PID = $BPID"
   ```

   Lệnh `cd` để riêng một dòng, `node server.js … &` là lệnh đơn, để `$!` đúng là PID của `node`. `$!` chỉ có giá trị **trong cùng cửa sổ terminal** vừa chạy lệnh `&`.
4. **Nếu `$BPID` rỗng** (gõ ở terminal khác, mở tab mới…), lấy PID theo cổng 3000 – cách chắc chắn nhất, vì chỉ backend này nghe cổng 3000:

   ```bash
   BPID=$(ss -ltnp | grep ':3000 ' | grep -o 'pid=[0-9]*' | cut -d= -f2)
   echo "backend PID = $BPID"
   readlink /proc/$BPID/cwd    # phải in ra …/week05/eshop-sut/backend
   ```

   `ps` không kèm tham số chỉ liệt kê tiến trình của terminal hiện tại (thường là `bash` và chính `ps`), không dùng để tìm backend.
5. **Dừng backend** khi chạy xong: `kill $BPID`, rồi `ps -p $BPID` không còn dòng nào.

### 1.2 Chạy baseline Load – không dùng trong video

Một lần, trước lần chạy chính thức Load. OBS ghi trong lúc chạy rồi xóa đoạn quay (chỉ để cùng điều kiện tài nguyên); không chụp ảnh.

1. Khởi động backend mới (mục 1.1).
2. **Terminal 2 – chạy baseline:**

   ```bash
   cd ~/source/software-testing/week05
   mkdir -p scratch
   rm -rf scratch/baseline_load.jtl scratch/baseline_load_report
   jmeter -n -t test-plans/23120046_Load_20261129.jmx -l scratch/baseline_load.jtl \
     -e -o scratch/baseline_load_report \
     -Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=100 \
     -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
   ```

3. Mở `scratch/baseline_load_report/index.html`, bảng **Statistics**, cột **95th pct**: ghi `p95_base` của từng bước vào `load.md` §3 (kèm giờ chạy). Số vòng theo `load.md` §3.
4. **Dừng backend** (mục 1.1 bước 5). Baseline đã đổi mật khẩu các tài khoản, nên lần chạy chính thức phải dùng backend mới.

### 1.3 Lần chạy chính thức – [QUAY] (ví dụ Load)

**Phần quay** (bước 1–5): bắt đầu quay ở bước 1, dừng quay sau bước 5.

1. **Khởi động backend mới** (mục 1.1).
2. **Terminal 2 – theo dõi tài nguyên:** `htop -p <PID backend>`. Đặt terminal JMeter bên trái, `htop` bên phải, cùng một khung hình (đề §6, §11). Chỉ Soak: thêm **Terminal 4** `scripts/monitor-backend.sh evidence/soak/resources.csv` (dừng bằng Ctrl+C sau khi JMeter chạy xong).
3. **Terminal 3 – chạy chính thức** (lệnh giống `load.md` §5):

   ```bash
   cd ~/source/software-testing/week05
   mkdir -p results/load evidence/load
   ls results/load/23120046_Load_20261129.jtl reports/load 2>/dev/null   # phải không in gì (lần chạy đầu)
   jmeter -n -t test-plans/23120046_Load_20261129.jmx \
     -l results/load/23120046_Load_20261129.jtl -e -o reports/load \
     -Jsummariser.interval=5 \
     -Jjmeter.reportgenerator.overall_granularity=5000 \
     -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
   ```

   - `-Jsummariser.interval=5`: in tiến độ mỗi 5 giây ra terminal. `overall_granularity=5000`: biểu đồ của HTML report chia 5 giây. `sample_filter`: bỏ bước setUp khỏi report.
   - Test dừng ngay với `DATABASE NOT FRESH … restart the backend` → quay lại bước 1.
   - **Không dùng `-f`**: với plan này `-f` làm JMeter dừng trước khi chạy (`Could not delete results file …`), vì listener Summary Report trong plan để trống tên file (`load.md` §4.1). Lần chạy đầu chưa có kết quả cũ nên không cần. **Nếu phải chạy lại** (lần chạy bị dừng giữa chừng, quên khởi động lại backend…): **xóa** kết quả cũ trước – `rm results/load/23120046_Load_20261129.jtl` và `rm -rf reports/load` – vì không có `-f` thì JMeter ghi tiếp vào cuối `.jtl` cũ; không giữ bản chạy dở (SV 30/11). Ghi một câu lý do chạy lại vào `load.md` §5. **Để JMeter tự chạy hết** (Load khoảng 6 phút: 50 s ramp-up + 300 s), không bấm Ctrl+C: hết giờ thì `Active:` về 0, JMeter in `Tidying up … end of run`, tạo HTML report vài giây rồi mới hiện lại dấu nhắc lệnh.
4. **Trong lúc chạy:** chụp ít nhất một ảnh có cả terminal JMeter và `htop` (phím PrtSc), lưu `evidence/load/run_<giờ phút>.png`.
5. **Ngay sau khi chạy xong:**
   - Dòng `summary =` cuối cùng: cột `Err:` (Load cần 0).
   - Đếm login bị khóa (403) – khác 0 thì làm mục 1.5 trước khi dừng backend, và tìm nguyên nhân (workflow không có login sai):

     ```bash
     awk -F, '$3=="03 Login" && $4=="403"' results/load/23120046_Load_20261129.jtl | wc -l
     ```

   - Mở HTML report: `xdg-open reports/load/index.html`.
   - Mở `.jtl` bằng listener của kịch bản: `jmeter -t test-plans/23120046_Load_20261129.jmx` → chọn listener (Summary Report) → ô **Filename** bấm **Browse…** → chọn file `.jtl`. **Đóng GUI không lưu plan.**

**Sau khi dừng quay** (không cần quay):

6. Chụp các ảnh nên có ở mục 1.4 (listener, các trang HTML report) nếu chưa chụp.
7. **Dừng backend** (mục 1.1 bước 5).
8. Điền `load.md` §5 (giờ bắt đầu – kết thúc, lệnh, số 403), commit `[Load][run]` gồm `.jtl`, `reports/load/`, ảnh trong `evidence/load/`; push.

### 1.4 Ảnh cần chụp (ngoài video)

| Ảnh | Khi nào | Lưu ở | Bắt buộc? |
| --- | --- | --- | --- |
| Terminal JMeter + `htop` của backend **trong cùng một ảnh** | Giữa **mỗi** lần chạy chính thức (Load, Stress, Spike; nên có cả Soak) | `evidence/<kịch bản>/run_<giờ phút>.png` | **Có** – đề §6 "for each run, a screenshot of the tool together with the backend process's resource usage" |
| Báo cáo phần cứng | đã có | `evidence/hardware/fastfetch.png` | **Có** (§6, §11) |
| Bằng chứng reset khóa tài khoản | chỉ khi lần chạy có 403 | `evidence/lockout/` (JSON trước / sau, thêm ảnh nếu muốn) | **Có** khi xảy ra (§6) |
| Ảnh bug | khi có bug thật (5xx, crash) | `bugs/screenshots/` + đính kèm GitHub issue | **Có** khi xảy ra (§6) |
| Listener của plan sau khi nạp `.jtl` (Summary Report / Aggregate Report / loại thứ ba) | sau mỗi lần chạy chính thức | `evidence/<kịch bản>/listener.png` | Nên – chứng minh 3 report view khác nhau |
| HTML report: bảng Statistics (p95), Response Times Over Time, Active Threads Over Time, Errors | sau mỗi lần chạy chính thức | `evidence/<kịch bản>/report_<trang>.png` | Nên – hình cho report và Task 2 |
| Stress: `htop` khi CPU backend gần 100 % | lúc tải bão hòa | `evidence/stress/` | Nên |
| Spike: JMeter + `htop` ngay trong đợt tăng vọt | lúc tăng vọt | `evidence/spike/` | Nên |
| Soak: `htop` lúc đầu và lúc cuối | đầu / cuối | `evidence/soak/` (+ `resources.csv`) | Nên |
| Dòng `summary =` cuối cùng trong terminal | khi chạy xong | `evidence/<kịch bản>/summary.png` | Nên |

Baseline và các lần chạy thử không cần chụp. Không để lộ email, token, tab cá nhân; tên file có giờ chụp.

### 1.5 Reset khóa tài khoản (chỉ khi lần chạy có login 403)

Làm **trước khi** dừng backend của lần chạy đó, lưu bằng chứng vào `evidence/lockout/`:

```bash
TOKEN=$(curl -s -X POST localhost:3000/api/login -H 'Content-Type: application/json' \
  -d '{"email":"admin@eshop.com","password":"Admin123!"}' | python3 -c 'import sys,json; print(json.load(sys.stdin)["token"])')
curl -s localhost:3000/api/admin/users -H "Authorization: Bearer $TOKEN" > evidence/lockout/<kịch bản>_before.json
```

Sau đó dừng và khởi động lại backend (mục 1.1), lấy token admin lại bằng lệnh trên và lưu `…_after.json`: mọi `locked_until` phải là `null`. Ghi các bước và số tài khoản bị khóa vào file design của kịch bản (đề §6: "reset it between runs and document the steps").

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
