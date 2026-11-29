**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**

**CS423 / CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**

**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

AI Audit Report — Mẫu 5 mục cho mỗi Artifact

*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).*

*Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.*

## 1. Thông tin Sinh viên

| Mục | Giá trị |
| --- | --- |
| Họ tên sinh viên (in hoa): | HỒ THÙY HƯƠNG |
| MSSV: | 23120046 |
| Lớp / Khoá: | CQ2023/3 |
| Mã bài tập (ví dụ HW#00, HW#02): | HW05-AI |
| Ngày làm bài: | 29/11/2026 - |
| Công cụ AI đã dùng: | Claude Code (claude-opus-5-5) |
| Công cụ AI đã dùng: | [x] Có  [ ] Không |

## 2. Hướng dẫn (đọc trước khi điền)

- Thêm 1 hàng cho mỗi artifact AI sinh (test case, script, checklist, OpenAPI spec, JMeter plan…).

- Dán nguyên văn prompt — KHÔNG paraphrase.

- Dán nguyên văn output AI (hoặc kèm screenshot có chú thích trong báo cáo).

- Gắn nhãn: VALID / INVALID / INCOMPLETE.

- Lý do phải dẫn chiếu slide, mục ISTQB, hoặc RFC kỹ thuật.

- Hiển thị bản sửa với phần thay đổi được tô sáng.

- Hàng mẫu in nghiêng — thay trước khi nộp.

## 3. Bảng Audit — 1 hàng / artifact

**Khai báo (theo Đề HW05 §9):** *"I use AI tools for the following tasks,"* — chi tiết từng tương tác (tool, ngày giờ, prompt, output) ở bảng dưới và trong `prompt_log.md`.

Nguồn dẫn chiếu trong cột (4):

- **[ĐỀ]**: `2026.HW05.Performance Testing_En.md`
- **[POL]**: `___2026.Homework.Policies.md`
- **[SRS]**: `eshop-sut/README.md`; **[API]**: `eshop-sut/api_specification.md`
- **[SLIDE]**: `S11.2_Performance Testing.pdf` (bài giảng Performance Testing, CSC13003)
- **[JM]**: Apache JMeter User's Manual – https://jmeter.apache.org/usermanual/ (Best Practices, Generating Dashboard Report, Component Reference)

Cột (1): `Artifact #n` cho sản phẩm bài làm, `Artifact #Sn` cho mỗi prompt thay đổi Agent Skill.

| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB) | (5) Bản SV sửa |
| --- | --- | --- | --- | --- |
| **Artifact #1 – Đề bài HW05 dạng Markdown, repo git + remote, hồ sơ dự án, kế hoạch, khung file nộp**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 29/11 04:08 (logged later)<br>Prompt: "chuyển file yêu cầu trong folder hw05 thành file md và tạo hoặc copy các file docs, báo cáo cần thiết cho bài tập tuần theo quy định bài tập và các folder bài tập các tuần trước<br>add remote cho repo này git@github-home.com:thhuon/hcmus-software-testing-hw05.git" | File: `2026.HW05.Performance Testing_En.md` (commit 581d81d, chuyển từ PDF, giữ đủ 17 mục); repo git nhánh `master`, remote `git@github-home:thhuon/hcmus-software-testing-hw05.git` (alias SSH `github-home`, sửa từ `github-home.com` không phân giải được, như HW04), `.gitignore` (232c343); `CLAUDE.md` (44339e0): SUT, 3 nhóm endpoint, quy ước tên plan / thư mục `.jtl`, HTML, bằng chứng, ghi chú khóa tài khoản trong code khác SRS (`+2` mỗi lần sai, khóa 180 s so với 3 lần / 30 s); `PLAN.md` (24d3b06); khung README, `HW05_Report.md`, `AI_Critique.md`, `bugs/BUG_REPORT.md`, file design / analysis (16a78bf); AI-02, AI-03, AI-05, `prompt_log.md` (2a966a6, AI-05 chép câu trả lời từ HW04); skill `git-commit-conventions`, `recording-test-demo-videos` chép từ HW04 (1a6e009); ghi workflow W6 "Quên mật khẩu rồi mua" mà SV đã chọn trong file phân công nhóm vào `CLAUDE.md` (bảng endpoint, lưu ý mỗi thread một tài khoản vì mật khẩu đổi mỗi vòng) và `PLAN.md` S8, T1 (a1f0047) | Đề xuất: VALID – SV xác nhận | (đề xuất) Phủ đủ danh mục nộp [ĐỀ] §14 (report MD + PDF, 3 plan, 3 `.jtl` + 3 thư mục HTML, ảnh tài nguyên / phần cứng, AI Critique, AI-02, git log, bug report, README có bảng tự đánh giá §15); quy ước tên plan theo [ĐỀ] §6, §11; còn mở: nơi báo bug và phân công workflow trong nhóm (PLAN.md S8), chưa có slide Performance Testing trong `materials/` (S9) | [SV điền] – chưa review |
| **Artifact #2 – Kiểm workflow W6 so với đề và code backend; cập nhật tài liệu theo W6 và bài giảng S11.2**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "hai file csv tôi vừa đưa vào là phần flow tôi đã chọn cho bài tập này, check lại tính xác thực của flow mà tôi chọn đã đúng với yêu cầu của bài tập này chưa<br>nếu đã đúng thì chỉnh sửa các tài liệu liên quan nếu có đề cập đến flow đã chọn<br>tôi đã thêm vào slide của chủ đề này -> chỉnh sửa/bổ sung các docs liên quan mà bạn đã tạo nếu cần thiết" | File: `test-plans/design/workflow.md` §0 (commit b416e15): bảng 8 yêu cầu (3 nhóm endpoint [ĐỀ] §5, cùng workflow cho 3 plan và CSV [ĐỀ] §6 Task 1, không trùng W3, độ phức tạp [POL], 7 route có trong `server.js`) – kết luận W6 hợp lệ; 6 điểm file nhóm chưa nêu (seed chỉ 2 tài khoản → đăng ký bằng setUp Thread Group, email không UNIQUE → khởi động lại backend trước mỗi lần chạy, tài khoản bị khóa trả 403 cả khi đúng mật khẩu và reset không mở khóa, chi tiết sản phẩm sai id trả `200 {}`, giỏ trong RAM tăng dần, phần đọc chỉ 2/7 request); bảng endpoint và các bước §1–§2; `CLAUDE.md`, `README.md` §1, `PLAN.md` S8, T1, T2 (b416e15); file nhóm (295c7db). Theo bài giảng (f3aec3a): quy trình 7 bước [SLIDE] tr. 26–30 ghép vào `PLAN.md` (nguyên tắc 2, bước mới T3 – tiêu chí hiệu năng) và `HW05_Report.md` (Method, §2.2), chỉ số [SLIDE] tr. 9–10 (thêm latency, KB/s vào bảng kết quả), định nghĩa Load / Stress / Spike / Endurance trong file design; slide nằm trong `.gitignore` (1b697ea) và trong D5 | Đề xuất: VALID – SV xác nhận | (đề xuất) W6 có đủ 3 nhóm endpoint theo [ĐỀ] §5, chạy chung cho cả 3 plan [ĐỀ] §6 Task 1, khác W3 ở 2/3 nhóm theo quy tắc của file nhóm; mọi nhận định về code có dẫn `server.js` / `database.js`; các bước làm bài khớp quy trình [SLIDE] tr. 26–30, tiêu chí đạt chốt trước khi chạy theo [SLIDE] tr. 27 | [SV điền] – chưa review |
| **Artifact #3 – Môi trường kiểm thử hiệu năng: SUT, JMeter 5.6.3, script theo dõi tài nguyên backend, báo cáo phần cứng (PLAN S1–S4)**<br>Tool: Claude Code (claude-opus-5-5) + JMeter, pidstat<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "ok giữ W6, làm tiếp S1–S4" | S1: chép `eshop-sut` (commit upstream 85af3ba, git-ignored), DB về bản gốc, chạy thử 7 request W6 bằng `curl` (đều OK; xác nhận giá dạng chuỗi với id chẵn và id sai trả `200 {}`). S2: JMeter 5.6.3 (bản mới nhất trên dlcdn.apache.org, kiểm SHA-512) ở `~/opt`, lệnh `jmeter`, ghi vào `CLAUDE.md` (65220e7). S3: `scripts/monitor-backend.sh` – CPU %, RSS của tiến trình backend mỗi giây ra CSV, chỉ chọn `node server.js` trong `eshop-sut/backend` (753fd82). S4: `evidence/hardware/hardware_spec.txt` (output lệnh thật) + bảng phần cứng `HW05_Report.md` §1: ASUS Vivobook M6500QC, Ryzen 5 5600H 6 nhân / 12 luồng, 14.5 GiB RAM, NVMe 476.9 GB, Ubuntu 26.04.1, hostname `hg` (dec80e4) | Đề xuất: INCOMPLETE – SV xác nhận | (đề xuất) Đúng bước 1 và 4 của quy trình [SLIDE] tr. 26, 29 (biết rõ phần cứng, phần mềm; chuẩn bị công cụ và theo dõi tài nguyên); hostname `hg` trùng các bài trước theo [ĐỀ] §11. Ảnh `fastfetch` do SV tự chụp (`evidence/hardware/fastfetch.png`, 826609e) bổ sung phần còn thiếu của [ĐỀ] §6 Task 1; agent thêm vào bảng §1 các số đọc từ ảnh (CPU boost 4.28 GHz, GPU, phân vùng `/home`, RAM 52 % / swap 74 % đã dùng sẵn lúc chụp → ghi chú tắt bớt ứng dụng trước khi chạy). Lần chạy đầu, script ghi CSV rỗng (mawk đọc pipe theo khối); agent sửa bằng `stdbuf` + vòng `read` của bash rồi chạy thử lại. Lệnh `pkill -f` của agent khớp nhầm chính shell; lệnh `pkill -x node` bị chặn vì có thể tắt node app khác → sau đó chỉ dừng theo PID; ghi quy tắc này vào `CLAUDE.md` | SV sửa (prompt 29/11, logged later): che IP cục bộ trong ảnh `fastfetch` trước khi repo chuyển public (7d06d0e); phần còn lại [SV điền] – chưa review |
| **Artifact #4 – T1: thiết kế chi tiết workflow W6 (sampler, assertion, think-time, xử lý khóa tài khoản)**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "che đi IP của tôi rồi push lên<br>nói bằng tiếng việt đi<br>bắt đầu T1 luôn" | File: `test-plans/design/workflow.md` §1–§3 (commit a1f6e87): assertion cho 7 request lấy từ `server.js` (kiểm cả nội dung, không chỉ mã 200: `resetToken` 4 chữ số, `$.id` = id gửi đi vì id sai trả `200 {}`, `orderId` > 0, search phải là JSON có kết quả); nhãn sampler `01 …`–`07 …`; think-time Uniform Random theo thuộc tính `think_scale` (cơ sở 20–40 s / vòng); Start Next Thread Loop khi lỗi; timeout 5 s / 30 s; khóa tài khoản: SRS (3 lần, 30 s) so với code (+2, 180 s, 403 cả khi đúng mật khẩu) + issue nhóm #90, #91, 4 bước reset có bằng chứng `GET /api/admin/users`; sửa nhận định cũ: không cần nhớ mật khẩu cũ, chỉ cần không cho 2 thread dùng 1 tài khoản cùng lúc (sửa cả `CLAUDE.md`, README §1, PLAN T1) | Đề xuất: VALID – SV xác nhận | (đề xuất) Bước 3 "Plan and design" [SLIDE] tr. 28 (kịch bản, dữ liệu, chỉ số); phủ đủ 3 nhóm endpoint và xử lý khóa tài khoản theo [ĐỀ] §5, §6 Task 1 ("missing account-lockout handling", "reset it between runs and document the steps"); assertion kiểm nội dung để tránh "weak assertions" [ĐỀ] §6; mọi giá trị mong đợi dẫn số dòng `server.js`. Nhận định "mỗi thread giữ mật khẩu mới trong biến" ở Artifact #1–#2 là thừa: agent tự phát hiện khi thiết kế và đã sửa | SV xác nhận (prompt 29/11, logged later): không cố ý login sai, giữ think-time và timeout, mỗi vòng xem 1 chi tiết sản phẩm; bỏ các dấu (proposed) ở `workflow.md` §0–§3 (2acd30d) |
| **Artifact #5 – Bản dịch tiếng Việt của đề bài HW05 và bản đọc tiếng Việt tạm thời của 13 tài liệu tiếng Anh**<br>Tool: Claude Code (claude-opus-5-5), 2 subagent dịch song song<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "thêm một bảng tiếng việt tạm thời cho các docs mà bạn đã tạo ra để tôi đọc, sau khi tôi đọc xong và đã duyệt thì bạn xóa các file đó<br>chuyển file yêu cầu thành md, có cả bẳn tiếng anh (nguyên bản) và bản tiếng việt" | File: `2026.HW05.Performance Testing_Vi.md` (commit cd2f34b; bản tiếng Anh `_En.md` đã có từ 581d81d) – đủ 17 mục, cùng số bảng và danh sách với bản gốc; 13 bản `*.vi.md` (318293c): `README`, `HW05_Report`, `CLAUDE`, `AI_Critique`, `bugs/BUG_REPORT`, `skills/README`, `test-plans/design/{workflow,load,stress,spike}`, `analysis/{ai_analysis,ai_analysis_review}`; quy tắc trong `CLAUDE.md` (bản tiếng Anh là chính thức, sửa `.vi.md` cùng commit, xóa từng bản khi SV duyệt) và `PLAN.md` S10, D5 | Đề xuất: VALID – SV xác nhận | (đề xuất) Bản dịch giữ nguyên cấu trúc (đếm số mục `##`, số dòng bảng, số mục danh sách giữa bản gốc và bản dịch); giữ tiếng Anh cho tên file, endpoint, câu khai báo bắt buộc [ĐỀ] §9; nếu khác nhau thì theo bản gốc. Bản đọc tạm không thuộc bài nộp, xóa theo [POL] / D5 | SV sửa (prompt 29/11, logged later): không commit các file tiếng Việt – gỡ 14 file khỏi repo, thêm `*.vi.md`, `*_Vi.md` vào `.gitignore`, sửa quy tắc `CLAUDE.md`, PLAN S10 (67956a1); phần còn lại [SV điền] – chưa review |
| **Artifact #6 – Ghi các quyết định của SV: nơi báo bug, quy ước commit theo README nhóm §7.3, thời điểm public repo; điền bảng phân công ở repo nhóm**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "ở T0, repo public sau khi hoàn thành bài tập, báo bug ở repo báo bug ở hw02 (cái nào có rồi thì comment như bài tập tuần trước). các bản dịch ko có vấn đề gì<br>tôi đã đọc các file trong folder design -> xóa các bản tiếng việt<br>ko cố ý login sai, giữ think-time và timeout, làm tiếp T2" | `CLAUDE.md` mục Bug reports (repo nhóm HW02, README nhóm §7.4: tiêu đề, label, severity, bằng chứng; bug đã có issue thì bình luận "HW05") và mục quy tắc commit (README nhóm §7.3), môi trường theo README nhóm §7.5; `bugs/BUG_REPORT.md` (tracker, thang severity theo §7.4); `PLAN.md` S5 (public lúc nộp, D6), S8; đổi tên bước T1–T3 của PLAN thành P1–P3 để không lẫn với phạm vi `T1`–`T3` (= Task) của §7.3 (commit 19b2d6d). Repo nhóm: điền dòng 23120046 ở bảng §7.1 (W6, Nặng, 29/11/2026), commit `209e50a [docs] Update HW05 workflow allocation for 23120046`. Hỏi SV trước 2 việc: kiểu commit, có điền bảng nhóm không | Đề xuất: VALID – SV xác nhận | (đề xuất) Theo đúng README nhóm §7.1–§7.5 (repo private khi làm, public lúc nộp; issue HW05 có label `hw: HW05`; bug cũ bình luận); [ĐỀ] §12 mỗi bước một commit; commit repo nhóm theo README nhóm §3.2 `[docs]` | [SV điền] – chưa review |
| **Artifact #7 – P2: dữ liệu CSV cho workflow W6 (tài khoản, sản phẩm, đơn hàng)**<br>Tool: Claude Code (claude-opus-5-5) + Python (kiểm thử dữ liệu trên backend)<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "ở T0, repo public sau khi hoàn thành bài tập, báo bug ở repo báo bug ở hw02 (cái nào có rồi thì comment như bài tập tuần trước). các bản dịch ko có vấn đề gì<br>tôi đã đọc các file trong folder design -> xóa các bản tiếng việt<br>ko cố ý login sai, giữ think-time và timeout, làm tiếp T2" | File (commit 8241832): `data/users.csv` 1 000 tài khoản sinh bằng `scripts/make-users-csv.py` (email miền `.test`, mật khẩu đăng ký + `new_password`); `data/products.csv` 10 dòng (5 sản phẩm seed, mỗi sản phẩm 2 từ khóa: đúng tên, chữ thường, 2 từ, tiếng Việt có dấu); `data/orders.csv` 10 dòng (số lượng 1–3, địa chỉ chung chung); `workflow.md` §4: cấu hình CSV Data Set (setUp đăng ký mỗi dòng một lần; nhóm chính *All threads* + recycle), quy tắc số tài khoản ≥ 3 × số thread lớn nhất, cách dùng cột trong body; client tự tính `total_amount` = giá × số lượng. Chạy thử 10 vòng 7 bước trên backend mới bằng Python: đạt hết assertion §1, mỗi từ khóa chỉ trả đúng sản phẩm của nó | Đề xuất: INCOMPLETE – SV xác nhận | (đề xuất) [ĐỀ] §6 Task 1 "Use CSV input data … to parameterize requests (credentials, product IDs, order payloads)" – có đủ cả 3; dữ liệu sản phẩm lấy từ seed (`database.js`), không bịa; số tài khoản tối thiểu (≥ số thread chạy cùng lúc) suy ra từ code (2 thread chung 1 tài khoản ghi đè mã reset của nhau). **Sửa (SV hỏi nguồn, 29/11):** hệ số ×3 và con số 1 000 là phán đoán của agent, không có trong [ĐỀ], [SLIDE] hay README nhóm; trước đó cột này dẫn [SLIDE] tr. 28 cho con số là không chính xác. 1 000 là số tạm, chốt theo số thread lớn nhất ở L1 / ST1 / SP1. Agent để sót tiến trình backend 2 lần (lệnh `cd … && node … &` trả PID của bash, không phải node); lần chạy thử JMeter đã gọi vào backend sót này; đã tắt đúng PID (kiểm thư mục làm việc) và ghi cách khởi động / dừng an toàn vào `CLAUDE.md` (33750be) | SV sửa (prompt 29/11, logged later: "tôi thấy 1000 là quá nhiều … hãy check lại các yêu cầu thật kĩ và đưa ra một con số vừa đủ"): giảm còn **100 tài khoản**, mỗi thread giữ cố định 1 tài khoản bằng `__CSVRead` (JMeter User's Manual §20.5.8, đã chạy thử trên JMeter 5.6.3) nên số tài khoản = số thread, không cần hệ số dư; trần 100 thread mỗi plan là đề xuất của agent, tăng tải bằng `think_scale`; bảng nguồn từng con số ở `workflow.md` §4 (cc9747d); SV duyệt (prompt 29/11 "tiếp tục"): 100 tài khoản, trần 100 thread, tăng tải bằng `think_scale` (0c95021) |
| **Artifact #8 – Sắp lại quy trình quanh 2 video demo (skill recording-test-demo-videos, bước V1–V2)**<br>Tool: Claude Code (claude-opus-5-5) + skill recording-test-demo-videos<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "tiếp tục<br>điều chỉnh flow để có thể quay video demo theo yêu cầu của thầy" | `demo/shot_list.md` (tiếng Việt, chỉ trên máy, `.gitignore`): 12 yêu cầu R1–R12 kèm nguồn trong đề, video 1 = 3 clip quay ngay lúc chạy chính thức Load / Stress / Spike (≈ 9:50, ≥ 6 phút), video 2 = skill trên một nhóm endpoint; bố cục JMeter CLI (`-Jsummariser.interval=5`) + `htop -p <PID>` cùng khung; `whoami && hostname && date` đầu mỗi clip; ảnh và report view lấy trong cùng lần chạy. `PLAN.md` nguyên tắc 5, S11 (chuẩn bị quay), L3, ST3, SP3, K2, D4; `CLAUDE.md` mục video (commit dd7b6cf). Thông số OBS khi SV hỏi (prompt 29/11 "các thông số cần setup trong obs…, tôi scale màn hình obs lên được ko"): đọc cấu hình OBS hiện tại (canvas 1920×1080, output 1280×720, encoder x264 chạy CPU) → đề xuất canvas 2880×1620, output 2560×1440, NVENC H.264 trên GPU để không tranh CPU với JMeter / backend, CQP 20, Hybrid MP4, lọc ồn micro; PLAN S11 (4da5366). Đề xuất thời lượng chạy Load ≈ 5, Stress ≈ 6, Spike ≈ 4 phút là phán đoán của agent, chốt ở L1 / ST1 / SP1 | Đề xuất: VALID – SV xác nhận | (đề xuất) Phủ đủ yêu cầu video [ĐỀ] §6 Task 1 (≥ 6 phút, unlisted, công cụ + resource monitor cùng khung, giọng SV tiếng Việt), §7 (skill trên trọn một nhóm endpoint), §11 (không dựng giả, hostname); quay trong lần chạy chính thức để video, ảnh, `.jtl` và report là cùng một lần chạy | SV sửa (prompt 29/11, logged later): thuyết minh trực tiếp lúc quay vì đề không yêu cầu lồng tiếng sau; thêm bảng "Lịch quay video" vào `PLAN.md` §0 – 4 lần quay gắn với L3, ST3, SP3, K2 và điều kiện trước mỗi lần (06d247c, 04d3198); SV hỏi "cụ thể khi nào bắt đầu quay video để thuận tiện nhất" → gộp video 1 thành **một buổi quay** chạy chính thức L3 → ST3 → SP3 liền nhau, bắt đầu khi đủ 4 điều kiện (3 plan đã review, đã chạy thử, S11 xong, còn ≈ 1 giờ liên tục); Giai đoạn 2 = sinh và review cả 3 plan, Giai đoạn 3 = buổi quay (9f6ba44); SV sửa tiếp (prompt 29/11: "thuận tiện nhất là quay video từ khi bắt đầu thực hiện phần việc đó luôn …", "skills … khi đã viết xong các skill thì mới quay", "bước nào cần quay thì nhắc tôi"): mỗi kịch bản một buổi quay từ bước đầu (L1 / ST1 / SP1) đến khi commit lần chạy chính thức, dựng bằng cách cắt bớt; video skill quay cuối cùng ở K2 sau khi viết xong các skill; đánh dấu **[QUAY]** các bước cần quay và quy tắc agent nhắc bật OBS trước mỗi bước đó trong `CLAUDE.md` (571a578) |
| **Artifact #9 – P3: tiêu chí hiệu năng C1–C8 cho Load, Stress, Spike, Soak**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "tiếp tục<br>điều chỉnh flow để có thể quay video demo theo yêu cầu của thầy" | `test-plans/design/workflow.md` §5 (commit 57054e1): p95 mỗi request ≤ 1 000 ms ở Load / Soak, 3 900 ms là giới hạn cứng (điểm gãy của Stress, trong đợt Spike); max ≤ 3 900 / 8 000 ms; error rate 0 % ở Load / Soak, > 1 % = điểm gãy; throughput đạt ≥ 95 % throughput yêu cầu; Spike hồi phục trong 60 s; CPU backend ≤ 80 % một nhân; RSS cuối soak ≤ 1,2 × sau warm-up; 403 khi login = 0; cách xác định điểm gãy và tải ổn định tối đa (điểm bắt đầu của soak) | Đề xuất: INVALID – SV xác nhận | (đề xuất) Bước 2 [SLIDE] tr. 27 (tiêu chí đạt chốt trước khi chạy), chỉ số [SLIDE] tr. 9–10. Nguồn từng ngưỡng ghi trong bảng: 3,9 s / 5,1 s / 8 s từ [SLIDE] tr. 12, 4 s ví dụ [SLIDE] tr. 7, 0 % lỗi ở Load theo thang severity README nhóm §7.4; các ngưỡng 1 000 ms, 1 %, 95 %, 60 s, 80 %, 1,2× là **phán đoán của agent** (đề, SRS, README nhóm không có con số) . Bổ sung khi SV hỏi nguồn (c6f6350): lý do phải đặt tiêu chí là [SLIDE] tr. 27 và README nhóm §7.3 (`[T1][design]` gồm "ngưỡng đạt"), §7.4; [ĐỀ] không yêu cầu tiêu chí đặt trước mà yêu cầu ngưỡng chịu tải đo thực nghiệm (§6 Task 1) và ngưỡng do AI đề xuất (§6 Task 2); các mốc của slide là độ trễ người dùng thấy trên web, dùng 3,9 s cho một request API là cách ánh xạ của agent | SV sửa (prompt 29/11, logged later: "slide chỉ là tài liệu tham khảo về mặt quy trình chứ ko thể áp đặt các ngưỡng một cách cưỡng ép như vậy được -> đề xuất lại các ngưỡng"): bỏ các ngưỡng cố định lấy từ slide (3,9 s, 8 s); bản đề xuất lần 2 suy ra ngưỡng từ chính hệ thống – baseline đo bằng lần chạy thử 1 thread ở L2 (`p95_base`), tải yêu cầu tính từ plan, lỗi = 0 ở Load (README nhóm §7.4), giới hạn 1 nhân CPU của Node.js; điểm bão hòa / điểm gãy của Stress được đo, không giả định; còn lại 3 hệ số dung sai (95 %, ×2, ×1,2) ghi rõ là của agent (396647e); SV duyệt bản lần 2 (prompt 29/11 "các ngưỡng ok, tiếp tục L1", c011381) |
| **Artifact #S1 – Skill recording-test-demo-videos: không hỏi / nhắc về việc quay khi tester đang quay trong lúc làm**<br>Tool: Claude Code (claude-opus-5-5)<br>Thời gian: prompt 29/11 (logged later)<br>Prompt: "bổ sung thêm vào skill, ko được hỏi lại đã bật máy quay chưa vì nó sẽ làm hỏng flow ko thể nộp cho giáo viên, tôi sẽ tự kiểm tra bước nào cần quay video" | `skills/recording-test-demo-videos/SKILL.md` V4 thêm mục "Recording while working" (agent không hỏi máy quay đã bật chưa, không nhắc bật / tắt, không chờ xác nhận; tester tự quyết bước nào quay) + dòng mới ở bảng Integrity; `review-rubric.md` tiêu chí 12 (M) (commit 49ea36c); bỏ quy tắc nhắc quay trong `CLAUDE.md` và các chữ "agent nhắc" trong `PLAN.md`, giữ dấu **[QUAY]** cho SV tự kiểm tra (922cfa8); symlink `.claude/skills/recording-test-demo-videos` chuyển sang bản week05 | Đề xuất: VALID – SV xác nhận | (đề xuất) Theo yêu cầu của SV; video phải là bản quay thật, nộp được ([ĐỀ] §6 Task 1, §11), câu hỏi về máy quay xen giữa luồng làm việc làm hỏng bản quay; skill vẫn chung theo chủ đề, không nhắc bài tập | SV yêu cầu (prompt trên); [SV điền] – chưa review |

## 4. Tổng kết Độ chính xác AI

Tổng hợp verdict từ Mục 3 và điền vào bảng dưới.

| Chỉ số | Số lượng | Tỉ lệ |
| --- | --- | --- |
| Tổng artifact AI sinh đã audit | 10 | 100% |
| VALID (đúng, dùng nguyên) | 7 | 70.0% |
| INVALID (sai; loại bỏ) | 1 | 10.0% |
| INCOMPLETE (chấp nhận sau khi sửa) | 2 | 20.0% |

## 5. Kết luận — Khi nào nên / không nên dùng AI?

Viết 80–150 chữ mô tả pattern quan sát được. AI mạnh ở đâu? AI sai ở đâu? Khuyến nghị của bạn cho việc dùng AI trong loại công việc này?

[SV điền ở D3]

## 6. Mandatory Disclosure (dán nguyên văn)

[SV điền ở D3 – theo mẫu: *"[Test case / script / dataset / báo cáo] này được sinh phiên bản đầu bởi [tên công cụ AI]; tôi đã rà soát và chỉnh sửa [phần X], bổ sung [edge case Y, Z]; [phần W] do tôi tự viết. AI Audit Report chi tiết đính kèm ở Phụ lục A. Tôi cam đoan không dùng AI để sinh bất kỳ artifact nào thuộc danh mục bị cấm."*]

Chữ ký

| Họ tên sinh viên (in hoa): | HỒ THÙY HƯƠNG |
| --- | --- |
| MSSV: | 23120046 |
| Lớp / Khoá: | CQ2023/3 |
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | ThS. Lâm Quang Vũ |
| Ngày: | |
| Chữ ký: | |

Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

- ISTQB Foundation Level Syllabus (latest version).

- Hardman, P. (2025). A Post-AI Learning Taxonomy.

- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

- Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

- Anthropic (2025). Building reliable AI test agents — engineering blog.

- DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
