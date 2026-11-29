# Workflow và các nhóm endpoint

> Bản đọc tiếng Việt tạm thời của `workflow.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

<!-- PLAN.md T1–T3. Một workflow end-to-end dùng chung cho các plan Load, Stress và Spike (brief §5, §6 Task 1). Các đề xuất của agent được đánh dấu (đề xuất); SV quyết định. Bài giảng: [SLIDE] = S11.2_Performance Testing.pdf. -->

**Workflow:** W6 "Quên mật khẩu rồi mua", do SV chọn trong bảng tính nhóm `HW05_Chon_workflow_Nhom.xlsx` (29/11/2026).

## 0. Kiểm tra workflow đã chọn so với brief

Agent kiểm tra ngày 29/11/2026, đối chiếu với brief, bảng tính nhóm và mã backend (`eshop-sut/backend/server.js`, `database.js`, commit `85af3ba`). Kết luận (đề xuất): **hợp lệ**.

| # | Yêu cầu | Nguồn | W6 | Kết quả |
| ---: | --- | --- | --- | --- |
| 1 | Nhóm auth-heavy, đăng nhập có tính đến khóa tài khoản (account lockout) | Brief §5 | `POST /api/forgot-password` → `POST /api/reset-password` → `POST /api/login`: 3 request xác thực mỗi vòng lặp; lockout bị kích hoạt khi đăng nhập thất bại (sai mật khẩu hoặc mật khẩu bị ghi đè) | Đạt |
| 2 | Nhóm read-heavy (danh sách / tìm kiếm sản phẩm, chi tiết sản phẩm) | Brief §5 | `GET /api/products?search=` + `GET /api/products/:id` | Đạt |
| 3 | Nhóm transactional (thêm vào giỏ hàng, thanh toán / tạo đơn hàng) | Brief §5 | `POST /api/cart` + `POST /api/checkout` (ghi một đơn hàng vào SQLite, trả về `orderId`) | Đạt |
| 4 | Cùng một workflow end-to-end cho Load, Stress và Spike | Brief §6 Task 1 | Một vòng lặp của một người dùng ảo (virtual user) chạy cả 7 request; 3 plan chỉ thay đổi thread group, timer và listener | Đạt |
| 5 | Điều khiển bằng dữ liệu (data-driven) với CSV | Brief §6 Task 1 | Tài khoản và mật khẩu mới, từ khóa tìm kiếm, id sản phẩm, payload đơn hàng | Đạt (các file ở T2) |
| 6 | Không trùng workflow với thành viên khác trong nhóm | Brief §5, quy tắc trong bảng tính "differs in ≥ 2 of 3 groups" | Dòng duy nhất khác đã được chọn: W3 (register → login → profile; chi tiết sản phẩm + chi tiết đơn hàng; cart + checkout). W6 khác ở auth-heavy (forgot / reset so với register / profile) và read-heavy (search so với chi tiết đơn hàng); transactional giống nhau. Cũng khác W1 (ví dụ trong brief) ở auth-heavy và read-heavy | Đạt |
| 7 | Nhiệm vụ không quá đơn giản | Policies "Task Complexity" | Được đánh giá "Nặng" trong bảng tính: 3 request xác thực phụ thuộc nhau, mật khẩu thay đổi mỗi vòng lặp | Đạt |
| 8 | Mọi endpoint đều tồn tại và hoạt động như bảng tính mô tả | `server.js` | Cả 7 route đều tồn tại; mã đặt lại được trả về trong response của forgot-password (`resetToken`, 4 chữ số); search ghép chuỗi để tạo câu SQL (`'` → 500) | Đạt |

**Những điểm bảng tính không nhắc đến** (từ mã nguồn, cần xử lý ở T1–T2):

- Seed chỉ có **2 user** (`admin@eshop.com`, `test@eshop.com`), nhưng hai thread không bao giờ được dùng một tài khoản cùng lúc (lần forgot-password thứ hai ghi đè mã của thread thứ nhất). → Đăng ký các tài khoản từ `data/users.csv` trong một setUp Thread Group sau mỗi lần khởi động backend. (Bản thân việc mật khẩu thay đổi không phải vấn đề: xem §2 "Tài khoản cho mỗi vòng lặp".)
- `users.email` **không UNIQUE**: đăng ký cùng một e-mail hai lần sẽ thêm dòng thứ hai với mật khẩu riêng (login và forgot-password chỉ đọc dòng đầu tiên có e-mail đó), nên chạy lại mà không khởi động lại sẽ trộn lẫn tài khoản cũ và mới. → Khởi động lại backend (seed lại) trước mỗi lần chạy; việc này cũng xóa các khóa tài khoản và giỏ hàng trong bộ nhớ.
- Một **tài khoản bị khóa trả về 403 kể cả khi đúng mật khẩu**, và việc đặt lại mật khẩu không mở khóa (khóa 180 s trong mã nguồn, 30 s trong SRS; `+2` mỗi lần sai, nên lần sai thứ 2 là bị khóa).
- `GET /api/products/:id` trả về `200 {}` với id không tồn tại và trả giá dạng chuỗi với id chẵn → assertion phải kiểm tra body, không chỉ status.
- Giỏ hàng nằm trong bộ nhớ server (`userCarts`) và không bao giờ bị xóa sau checkout (HW04 BUG-13) → nó lớn dần qua mỗi vòng lặp; theo dõi bộ nhớ backend trong lần chạy soak (bảng tính cũng ghi chú điều này cho W1, áp dụng cho cả W6).
- Request đọc chiếm 2 trong 7 request mỗi vòng lặp. Xem 1–2 chi tiết sản phẩm mỗi vòng lặp (như W1) sẽ làm nhóm read-heavy nặng hơn: SV quyết định ở T1.

## 1. Các nhóm endpoint

Thiết kế T1 do agent làm (29/11/2026), mọi giá trị đều là **(đề xuất)** cho đến khi SV xác nhận. Response mong đợi lấy từ `backend/server.js` (số dòng trong ngoặc), không lấy từ API spec, vì kiểm thử tải (load test) phải phân biệt được câu trả lời đúng với câu trả lời sai.

| Nhóm | Endpoint (method, path) | Xác thực | Dữ liệu request (cột CSV) | Assertion (đề xuất) | Vì sao thuộc nhóm này |
| --- | --- | --- | --- | --- | --- |
| Auth-heavy | `POST /api/forgot-password` | – | `email` | Status 200 **và** `$.resetToken` khớp `^[0-9]{4}$` (l. 77–80) | Khôi phục thông tin đăng nhập: một SELECT + một UPDATE trên `users` mỗi lần gọi |
| Auth-heavy | `POST /api/reset-password` | – | `email`, `resetToken` (được trích xuất), `newPassword` | Status 200 **và** `$.message` = `Password reset successfully` (l. 94–96; mã sai trả về 400 `Invalid token or email`) | Thay đổi thông tin đăng nhập: UPDATE `users` theo e-mail + mã |
| Auth-heavy | `POST /api/login` | – | `email`, `newPassword` | Status 200 **và** có `$.token`; 403 được báo là `LOCKED`, 401 là `WRONG PASSWORD` (l. 40–64) | Xác thực có bộ đếm khóa tài khoản (FR-02); cấp JWT |
| Read-heavy | `GET /api/products?search=` | – | `keyword` | Status 200, `Content-Type` JSON **và** có `$[0].id` (các từ khóa trong CSV luôn khớp một sản phẩm; lỗi SQL trả về 500 HTML, l. 145–151) | Tìm kiếm sản phẩm: `LIKE '%…%'` quét toàn bộ `products` |
| Read-heavy | `GET /api/products/:id` | – | `productId` | Status 200 **và** `$.id` = `${productId}` (id không tồn tại trả về `200 {}`, l. 159–164) | Chi tiết sản phẩm theo khóa chính |
| Transactional | `POST /api/cart` | Bearer token | `productId`, `name`, `price`, `quantity` | Status 200 **và** `$.message` = `Added to cart` (l. 290–295) | Ghi giỏ hàng của user (giữ trong bộ nhớ server) |
| Transactional | `POST /api/checkout` | Bearer token | `total_amount`, `shipping_address` | Status 200 **và** `$.orderId` > 0 (l. 297–309) | Tạo đơn hàng: INSERT vào `orders` |

Cố ý không assert (đề xuất): thời gian phản hồi (response time) (được đánh giá bằng tiêu chí p95 ở §5, để error rate chỉ tính các câu trả lời sai) và kiểu dữ liệu của giá ở id chẵn (một lỗi chức năng đã biết; assert nó sẽ biến 2 trong 5 sản phẩm thành "lỗi" không nói lên gì về hiệu năng).

## 2. Workflow của một người dùng ảo

Thiết lập thread group (đề xuất): *Action after a sampler error* = **Start Next Thread Loop**, để một bước thất bại không chạy tiếp các bước sau với mã hoặc token bị thiếu (nếu không, một lỗi sẽ thành một chuỗi lỗi 401 / 403 và error rate bị thổi phồng).

| # | Sampler (label trong `.jtl`) | Endpoint | Trích xuất / sử dụng | Thời gian suy nghĩ (think-time) trước bước tiếp theo (đề xuất) |
| ---: | --- | --- | --- | --- |
| 0 | `00 setUp register` (setUp Thread Group, không nằm trong kết quả được đo) | `POST /api/register` | mọi dòng của `users.csv` | – |
| 1 | `01 Forgot password` | `POST /api/forgot-password` | trích xuất `resetToken` (JSON Extractor `$.resetToken`, mặc định `NOT_FOUND`) | 3–6 s (người dùng mở mã) |
| 2 | `02 Reset password` | `POST /api/reset-password` | dùng `resetToken`, `newPassword` | 1–3 s |
| 3 | `03 Login` | `POST /api/login` | trích xuất `token` (`$.token`, mặc định `NOT_FOUND`) | 2–4 s |
| 4 | `04 Search products` | `GET /api/products?search=${keyword}` | – | 3–6 s (đọc danh sách kết quả) |
| 5 | `05 Product detail` | `GET /api/products/${productId}` | – | 3–6 s (đọc chi tiết) |
| 6 | `06 Add to cart` | `POST /api/cart` | `Authorization: Bearer ${token}` | 4–8 s (mở giỏ hàng, nhập địa chỉ) |
| 7 | `07 Checkout` | `POST /api/checkout` | `Authorization: Bearer ${token}`, trích xuất `orderId` | – (nhịp độ (pacing) của vòng lặp tiếp theo được đặt theo từng kịch bản) |

- Think-time = Uniform Random Timer, mỗi bước một timer, với độ trễ đọc từ properties (`${__P(think_scale,1)}` × giá trị gốc) để Load, Stress và Spike giữ **cùng một workflow** và chỉ thay đổi hình dạng tải (load profile) (brief §6 Task 1). Các giá trị gốc ở trên ≈ 20–40 s mỗi vòng lặp cho một user. Giá trị cuối cùng theo từng kịch bản: L1 / ST1 / SP1.
- `HTTP Header Manager`: `Content-Type: application/json` cho toàn bộ plan; `Authorization` chỉ đặt dưới sampler 6–7.
- Mỗi request có timeout kết nối 5 s / timeout phản hồi 30 s (đề xuất), để backend bị treo gây ra lỗi, chứ không làm thread bị kẹt.

**Tài khoản cho mỗi vòng lặp** (đính chính §0, từ mã nguồn): forgot-password và reset-password không cần mật khẩu cũ, và login dùng `newPassword` mà bước 2 vừa đặt. Vì vậy mật khẩu mà một thread đặt ở vòng lặp trước không bao giờ quan trọng, và không cần biến nào giữ nó. Quy tắc duy nhất là **hai thread không được dùng cùng một tài khoản cùng lúc** (lần forgot-password thứ hai sẽ ghi đè mã của thread thứ nhất). Chế độ chia sẻ CSV (sharing mode) và số dòng: T2.

## 3. Hành vi khóa tài khoản

| Nguồn | Quy tắc |
| --- | --- |
| SRS FR-02 (`eshop-sut/README.md` l. 42) | Sai mật khẩu 3 lần trở lên liên tiếp → tài khoản bị khóa **30 s** |
| Mã nguồn (`server.js` l. 40–62) | mỗi lần sai mật khẩu cộng **2** vào `login_attempts` → bị khóa ở lần sai thứ **2**, trong **180 000 ms (3 phút)**; tài khoản bị khóa trả về **403** kể cả khi đúng mật khẩu; đăng nhập thành công đặt lại bộ đếm; đặt lại mật khẩu **không** mở khóa |
| Lỗi đã biết (repo nhóm HW02) | [#90](https://github.com/angquoc/software-testing-2026-HW02-group/issues/90) ngưỡng lệch một đơn vị (off by one) · [#91](https://github.com/angquoc/software-testing-2026-HW02-group/issues/91) bị khóa khoảng 180 s thay vì 30 s |

**Khi nào W6 có thể kích hoạt nó:** không bao giờ với dữ liệu đúng, vì bước 3 luôn dùng mật khẩu bước 2 vừa đặt. Dưới áp lực (stress), nó xảy ra khi bước 2 thất bại mà không dừng vòng lặp (lỗi backend, hoặc hai thread trên một tài khoản): khi đó bước 3 gửi một mật khẩu mà tài khoản không có → 401, `+2`; lần thứ hai → bị khóa 3 phút → mọi lần đăng nhập sau đó của tài khoản đó nhận 403 cho đến khi hết khóa.

**Cách xử lý (đề xuất):**

1. **Ngăn chuỗi lỗi:** *Start Next Thread Loop* khi có lỗi (§2), để một lần reset thất bại không bao giờ đi tới bước login.
2. **Làm cho nó hiện ra:** assertion của login gọi tên lỗi (`LOCKED` cho 403, `WRONG PASSWORD` cho 401). Sau mỗi lần chạy, đếm các dòng `03 Login` có mã 403 trong `.jtl`; báo cáo số đếm theo từng kịch bản (mong đợi 0 với Load).
3. **Reset giữa các lần chạy** (brief §6 Task 1), ghi lại trong `evidence/lockout/`:
   1. trước khi reset, với quyền admin, `GET /api/admin/users` → lưu response (các tài khoản có `login_attempts` > 0 hoặc có đặt `locked_until`);
   2. dừng backend theo PID của nó, khởi động lại `node server.js` (cơ sở dữ liệu bị xóa và seed lại: không tài khoản nào bị khóa, giỏ hàng rỗng);
   3. `GET /api/admin/users` lần nữa → mọi `locked_until` đều là `null`;
   4. setUp Thread Group đăng ký lại các tài khoản kiểm thử khi bắt đầu lần chạy tiếp theo.
4. **Không cố ý nhập sai mật khẩu trong workflow được đo** (đề xuất): điều đó sẽ trộn các kiểm tra chức năng về khóa tài khoản vào số liệu hiệu năng. Nếu SV muốn thể hiện lockout dưới tải, thêm một thread group riêng 1 thread với 2 lần sai mật khẩu cho mỗi tài khoản từ một CSV riêng và báo cáo tách biệt (SV quyết định).

## 4. Các file dữ liệu CSV

| File | Cột | Số dòng | Nguồn | Chế độ chia sẻ (sharing mode) / tái sử dụng (recycle) |
| --- | --- | ---: | --- | --- |

## 5. Tiêu chí hiệu năng

<!-- PLAN.md T3, [SLIDE] p. 27: các chỉ số ([SLIDE] p. 9–10) và tiêu chí đạt theo từng kịch bản, đặt trước các lần chạy. -->

| Chỉ số | Load | Stress | Spike | Nguồn của giá trị |
| --- | --- | --- | --- | --- |
| Thời gian phản hồi (response time) p95 (ms) | | | | |
| Error rate (%) | | | | |
| Thông lượng (throughput) (req/s) | | | | |
| CPU / bộ nhớ của tiến trình `node` của backend | | | | |
