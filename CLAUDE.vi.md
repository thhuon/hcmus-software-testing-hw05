# HW05 – Kiểm thử hiệu năng (Performance Testing): hồ sơ dự án cho các skill kiểm thử

> Bản đọc tiếng Việt tạm thời của `CLAUDE.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

Các skill là chung (mỗi chủ đề kiểm thử một skill). Mọi giá trị thuộc về bài tập này đều nằm ở đây; skill đọc giá trị từ file này.

## Đề bài và quy định

- Đề bài (brief): `2026.HW05.Performance Testing_En.md` (+ `.pdf`, bản dịch tiếng Việt `2026.HW05.Performance Testing_Vi.md`; tài liệu môn học, xóa trước khi nộp, PLAN.md D5) · danh sách công việc và thứ tự thực hiện `PLAN.md`.
- Bài giảng: `S11.2_Performance Testing.pdf` (slide môn học, git-ignored, không nộp), trích dẫn dạng `[SLIDE] p. N`: các chỉ số (metrics) p. 9–10 (CPU, bộ nhớ (memory), thời gian phản hồi (response time), thông lượng (throughput), độ trễ / thời gian chờ (latency / wait time), băng thông (bandwidth), số request mỗi giây (requests per second), error rate, số giao dịch đạt / lỗi (transactions passed / failed)), các loại kiểm thử p. 18–23 (tải (load), độ bền (endurance), áp lực (stress), khối lượng (volume), tăng đột biến (spike), khả năng mở rộng (scalability)), quy trình 7 bước p. 26–30 (xác định môi trường kiểm thử → xác định tiêu chí hiệu năng → lập kế hoạch và thiết kế → cấu hình môi trường kiểm thử → hiện thực thiết kế kiểm thử → chạy kiểm thử → phân tích và kiểm thử lại).
- Quy định: `../___2026.Homework.Policies.md` (Task Complexity: nhiệm vụ quá đơn giản sẽ bị giới hạn điểm). Tính trung thực (integrity): brief §11 (tên file test plan, log `.jtl` thô, video demo, báo cáo phần cứng đều được TA kiểm tra; không bao giờ sửa tay file `.jtl` hay báo cáo HTML, không bao giờ bịa một lần chạy).
- Người kiểm thử: **HỒ THÙY HƯƠNG – 23120046** (CQ2023/3). Máy: `hostname` = `hg` (giống các video HW04, brief §11).

## Ngôn ngữ

- Skill, `CLAUDE.md`, script, test plan, báo cáo và commit message: tiếng Anh.
- `PLAN.md`: tiếng Việt (như HW02–HW04). Các biểu mẫu AI của môn học (AI-02, AI-03, AI-05) giữ tiếng Việt.
- **Bản đọc tiếng Việt tạm thời** `<name>.vi.md` cạnh các tài liệu tiếng Anh do agent viết (`README.vi.md`, `HW05_Report.vi.md`, `CLAUDE.vi.md`, `AI_Critique.vi.md`, `bugs/BUG_REPORT.vi.md`, `skills/README.vi.md`, `test-plans/design/{workflow,load,stress,spike}.vi.md`, `analysis/{ai_analysis,ai_analysis_review}.vi.md`): chỉ để SV đọc duyệt. Bản tiếng Anh là bản chính thức; khi bản tiếng Anh đổi thì sửa `.vi.md` tương ứng trong cùng commit. Xóa từng bản (và bỏ khỏi danh sách này) khi SV báo đã đọc và duyệt tài liệu đó.
- Lời thuyết minh video demo: giọng của chính SV, tiếng Việt (brief §6 Task 1, §11). Các file lên kế hoạch cho video là file làm việc, xóa trước khi nộp.
- Các bản ghi nguyên văn giữ nguyên: prompt, trích dẫn yêu cầu, thông báo của API.

## Hệ thống được kiểm thử (system under test)

- EShop, bản sao cục bộ `eshop-sut/` (git-ignored; sao chép từ `../week04/eshop-sut`, upstream `ttbhanh/eshop-sut` commit `85af3ba`). **Backend API `http://localhost:3000`** (mục tiêu tạo tải) · Web `http://localhost:5173` · Admin `http://localhost:5174`.
- Tài liệu yêu cầu: `eshop-sut/README.md`; API: `eshop-sut/api_specification.md`; mã backend `eshop-sut/backend/server.js`, `database.js` (SQLite `backend/database.sqlite`).
- Backend xóa và seed lại cơ sở dữ liệu SQLite mỗi lần khởi động, nên server mới khởi động = dữ liệu sạch và không có tài khoản bị khóa.
- Tài khoản và dữ liệu seed: đọc từ `eshop-sut/README.md` / `backend/database.js`, không bao giờ tự bịa.

## Nhóm endpoint và workflow (brief §5)

Một workflow end-to-end dùng chung cho cả ba test plan (brief §6 Task 1). **Phân bổ trong nhóm: W6 "Quên mật khẩu rồi mua", do SV chọn** trong bảng tính nhóm `HW05_Chon_workflow_Nhom.xlsx` (không có hai thành viên nào trùng workflow: hai workflow bất kỳ khác nhau ở ít nhất 2 trong 3 nhóm endpoint). Không gửi `.jmx`, CSV, prompt hay skill cho thành viên nhóm (brief §17).

Một vòng lặp (iteration): quên mật khẩu (lấy mã) → đặt lại mật khẩu → đăng nhập bằng mật khẩu mới → tìm kiếm sản phẩm → chi tiết sản phẩm → thêm vào giỏ hàng → thanh toán. Đã đối chiếu với brief và mã nguồn ngày 29/11 (`test-plans/design/workflow.md` §0): bao phủ 3 nhóm endpoint, khác dòng đã chọn còn lại (W3) ở nhóm auth-heavy và read-heavy, được đánh giá "Nặng" trong bảng tính.

| Nhóm | Endpoint (`backend/server.js`) | Ghi chú |
| --- | --- | --- |
| Auth-heavy | `POST /api/forgot-password`, `POST /api/reset-password`, `POST /api/login` | Mã đặt lại lấy từ response của forgot-password. Không bao giờ cần mật khẩu cũ (login dùng `newPassword` mà bước reset vừa đặt), nhưng hai thread không được dùng một tài khoản cùng lúc: lần forgot-password thứ hai ghi đè mã của thread thứ nhất (`test-plans/design/workflow.md` §2). Khóa tài khoản (lockout) FR-02: SRS ghi 3 lần sai mật khẩu liên tiếp → 30 s; mã nguồn cộng `login_attempts + 2` mỗi lần sai (khóa ở lần sai thứ 2) trong 180 000 ms (3 phút) — đối chiếu với các issue HW02, ghi lại các bước reset (khởi động lại = seed lại) |
| Read-heavy | `GET /api/products?search=…`, `GET /api/products/:id` | Công khai, không cần token. Search ghép chuỗi để tạo câu SQL (từ khóa có `'` trả về 500, theo bảng tính nhóm) |
| Transactional | `POST /api/cart`, `POST /api/checkout` | `Authorization: Bearer <token>` từ bước login. Giỏ hàng được giữ trong bộ nhớ server (`userCarts`) và không bị xóa sau checkout (HW04 BUG-13), nên nó lớn dần qua mỗi vòng lặp (theo dõi bộ nhớ trong lần chạy soak). Checkout lưu `total_amount` do client gửi (HW04 BUG-11) và trả về `orderId` |

Các sự thật từ mã nguồn mà thiết kế kiểm thử phải xử lý (`backend/server.js`, `database.js`):

- **Tài khoản:** seed chỉ có 2 user (`admin@eshop.com`, `test@eshop.com`). Mỗi thread một tài khoản → đăng ký các tài khoản từ một file CSV trong một setUp Thread Group (`POST /api/register`, không thuộc workflow được đo) sau mỗi lần khởi động mới. `email` không UNIQUE: đăng ký cùng một e-mail hai lần sẽ thêm dòng thứ hai, nên phải khởi động lại backend (seed lại) trước mỗi lần chạy.
- **Mã đặt lại:** 4 chữ số, trả về trong response của forgot-password (`resetToken`); `reset-password` không có quy tắc mật khẩu (HW04 BUG-08), nên mật khẩu nào trong CSV cũng được chấp nhận.
- **Sản phẩm:** 5 sản phẩm được seed (id 1–5). `GET /api/products/:id` trả về `200 {}` với id không tồn tại và trả giá dạng chuỗi với id chẵn, nên assertion phải kiểm tra body (ví dụ có `id`), không chỉ status code.
- **Khóa tài khoản (lockout):** đăng nhập thành công sẽ đặt lại bộ đếm; tài khoản bị khóa trả về `403` kể cả khi đúng mật khẩu, và việc đặt lại mật khẩu không mở khóa tài khoản.

## Thiết lập kiểm thử hiệu năng

- Công cụ: Apache JMeter 5.6.3 (mặc định, brief §8), cài ở `~/opt/apache-jmeter-5.6.3`, lệnh `jmeter` (symlink trong `~/.local/bin`); Java OpenJDK 25.0.5.1; không cài plugin JMeter nào. k6 tùy chọn (điểm cộng).
- Test plan: `test-plans/23120046_{Load|Stress|Spike}_{YYYYMMDD}.jmx` (brief §6, §11 — ngày là ngày test plan được chốt; không bao giờ đổi tên plan sau khi đã chạy). Plan soak / độ bền (endurance): `test-plans/23120046_Soak_{YYYYMMDD}.jmx`.
- File dữ liệu (CSV, brief §6 Task 1): `data/` (ví dụ `users.csv` thông tin đăng nhập, `products.csv` id / từ khóa tìm kiếm, `orders.csv` payload giao hàng).
- Các chỉ số (metrics) được báo cáo ([SLIDE] p. 9–10): theo từng label từ `.jtl` — số mẫu (samples), error rate, thời gian phản hồi (response time) avg / p90 / p95 / p99 / max, độ trễ (latency), thông lượng (throughput, req/s), băng thông (bandwidth, KB/s), số giao dịch đạt / lỗi (transactions passed / failed); từ công cụ giám sát — CPU và bộ nhớ của tiến trình `node` của backend. Tiêu chí thành công (success criteria) được đặt trước các lần chạy (PLAN.md T3, [SLIDE] p. 27).
- Kiểu xem báo cáo (report views): mỗi plan một listener khác nhau, không bao giờ lặp lại (brief §6 Task 1). Ghi lại plan nào dùng kiểu xem nào trong `HW05_Report.md` §3.
- Log thô: `results/<scenario>/<plan name>.jtl` (định dạng CSV, đầy đủ file). Dashboard HTML: `reports/<scenario>/` (`jmeter -g <jtl> -o reports/<scenario>`). Chạy ở chế độ CLI (`jmeter -n -t … -l … -e -o …`); GUI chỉ dùng để thiết kế và để quay khung hình video.
- Khởi động / dừng backend cho một lần chạy: `cd eshop-sut/backend && node server.js` (khởi động mới = DB được seed lại, không tài khoản bị khóa, giỏ hàng rỗng); dừng theo PID của nó, không bao giờ dùng mẫu `pkill` (máy này còn chạy các ứng dụng node khác). Log tài nguyên: `scripts/monitor-backend.sh evidence/<scenario>/resources.csv` (CPU %, RSS của backend mỗi giây; Ctrl+C khi kết thúc lần chạy).
- Bằng chứng (evidence): `evidence/hardware/` (ảnh chụp screenfetch / `inxi` + bảng thông số trong báo cáo), `evidence/<scenario>/` (ảnh chụp JMeter + `htop` trên tiến trình `node` của backend trong cùng một khung hình, mỗi lần chạy), `evidence/lockout/` (các bước reset).
- File làm việc cho mỗi kịch bản (scenario): `test-plans/design/<scenario>.md` (tham số do AI chọn, bảng review "AI làm sai / vì sao", các bản sửa).

## Báo cáo lỗi (bug reports)

- Báo cáo `bugs/BUG_REPORT.md`; ảnh chụp màn hình `bugs/screenshots/`.
- Issue tracker: **SV cần xác nhận** (PLAN.md S8) — brief §6 ghi "your GitHub Issues page" (repo cá nhân `thhuon/hcmus-software-testing-hw05`); các bài tập trước dùng repo nhóm (`angquoc/software-testing-2026-HW02-group`, `…-HW03-group`). Một lỗi chức năng đã có sẵn ở đó thì thêm comment, không tạo issue mới.
- Dòng người báo cáo: `HỒ THÙY HƯƠNG – 23120046`.

## Quy tắc cho bài tập này

- **Mỗi prompt một bước kỹ thuật, mỗi bước một commit**, push ngay (git-commit-conventions, chỉ áp dụng cho repo cá nhân). Brief §12: ít nhất một commit cho test plan của mỗi kịch bản, cho phần phân tích của AI và cho đề xuất kiểm thử liên tục (continuous testing). **Không có trailer `Co-Authored-By`**. Remote `git@github-home:thhuon/hcmus-software-testing-hw05.git` (SSH alias `github-home`), nhánh `master`.
- **SV quyết định** mọi tham số, kết luận, ngưỡng, mức độ nghiêm trọng (severity) và "vì sao AI bỏ sót"; các đề xuất của agent được đánh dấu `(proposed)` (`(đề xuất)` trong AI-02).
- **Ghi chú review ngay lúc sửa**: mọi chỉnh sửa đối với test plan do AI sinh ra đều được ghi vào bảng review trong file thiết kế của kịch bản trong cùng bước; mọi lần AI hiểu sai các chỉ số đều được ghi vào `analysis/ai_analysis_review.md` kèm giá trị đúng lấy từ `.jtl`.
- **Dòng AI-02 trong cùng lượt với mỗi artifact** (`AI-02_AI_Audit_Report.md` §3, tiếng Việt theo biểu mẫu môn học), commit riêng (`docs (ai): add AI-02 row for <artifact>`). Các cột và cách diễn đạt như HW04. Các thay đổi skill là `Artifact #Sn`.
- Prompt log: `prompt_log.md`, điền bằng skill `logging-ai-prompts` vào cuối mỗi phiên làm việc.
- **Trước khi nộp**: xóa các bản tiếng Việt và tài liệu môn học (brief `.md` / `.pdf`, slide `S11.2_Performance Testing.pdf`) khỏi repository và file zip, và gỡ các tham chiếu đến chúng (PLAN.md D5).
