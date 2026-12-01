**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**

**CS423 / CSC15003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**

**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

Biểu mẫu Khai báo Sử dụng AI

*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*

*Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.*

## 1. Thông tin Môn học & Sinh viên

| Mục | Giá trị |
| --- | --- |
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Mã bài tập: | HW05-AI |
| Tên bài tập: | HW05 – Performance Testing on EShop |
| Cấp độ AI (1–5): | Cấp 4 – AI hỗ trợ sản xuất |
| Ngày: | 29/11/2026 – 01/12/2026 |
| Họ tên sinh viên: | HỒ THÙY HƯƠNG |
| MSSV: | 23120046 |

## 2. Câu hỏi Khai báo

## 1. Công cụ AI đã dùng:

*Liệt kê mọi công cụ AI dùng cho bài tập này (ví dụ AI Tool (e.g., ChatGPT, Claude, Gemini), ChatGPT, GitHub Copilot, Cursor, Gemini).*

- Claude Code (model claude-opus-5-5), có dùng các Agent Skill tự viết (`skills/`).
- Không dùng công cụ AI nào khác. Apache JMeter và `htop` là công cụ kiểm thử / theo dõi tài nguyên, không phải AI.

## 2. Giai đoạn nào của bài tập có dùng AI:

*Tick tất cả: [ ] brainstorm  [ ] outline  [ ] viết nháp  [ ] phản hồi  [ ] sửa chữa  [ ] code  [ ] phân tích dữ liệu  [ ] thiết kế đồ hoạ  [ ] khác (ghi rõ).*

*Tick:* [ ] brainstorm  [x] outline  [x] viết nháp  [x] phản hồi  [x] sửa chữa  [x] code  [x] phân tích dữ liệu  [x] thiết kế đồ hoạ  [x] khác

- **outline:** thứ tự làm bài theo quy trình 7 bước của bài giảng và lịch quay video (`PLAN.md`), khung file nộp (README, `HW05_Report.md`, `bugs/BUG_REPORT.md`, file design của từng kịch bản).
- **code:** 4 test plan JMeter (`.jmx`) – plan Load sinh theo workflow W6, plan Stress / Spike / Soak sinh từ plan Load đã review; file CSV (`data/`); script `monitor-backend.sh`, `make-users-csv.py`, `jtl_stats.py`, `review_checks.py`; 2 Agent Skill mới (`performance-testing`, `analyzing-performance-results`).
- **phản hồi / sửa chữa:** review plan AI sinh bằng các lần chạy kiểm tra (tài khoản bị khóa, backend chưa khởi động lại, assertion phải fail), lần chạy đối chứng chỉ có tải nền (Spike), lần đo thử mức tải (Soak); đề xuất cách sửa và áp các quyết định của tôi.
- **phân tích dữ liệu:** thống kê từ `.jtl` thô theo cách tính của dashboard JMeter; Task 2 – một phiên Claude Code riêng (thư mục ngoài repo, không có skill / memory) phân tích 4 file `.jtl`; phiên chính săn chỗ phiên đó đọc sai và kiểm các đề xuất tối ưu (có lần chạy kiểm WAL).
- **viết nháp:** bảng tham số kèm nguồn (`test-plans/design/`), kết luận từng lần chạy (đề xuất), đề xuất kiểm thử hiệu năng liên tục (Task 3), issue #119 và bình luận HW05 trên #14, các mục tóm tắt của báo cáo và README, AI-02 (đề xuất verdict, lý do), AI Critique, form này.
- **thiết kế đồ hoạ:** sơ đồ luồng Mermaid của mô hình kiểm thử liên tục (`HW05_Report.md` §8), thẻ tiêu đề và phụ đề của video demo Task 1.
- **khác:** chạy các lần kiểm tra và đo thử trên bản nháp (không phải lần chạy chính thức); đăng issue và bình luận lên repo nhóm HW02 bằng `gh` sau khi tôi duyệt; dựng video Task 1 từ các clip tôi quay và giọng đọc của tôi (ffmpeg); trích prompt log từ transcript.

## 3. Prompt / nhiệm vụ chính cho AI:

*Dán nguyên văn 2–3 prompt quan trọng nhất. Để xem đầy đủ, đính kèm Phụ lục A (prompt_log.md).*

**Prompt053** – 22:38 29/11/2026 (AI sinh plan Load, mỗi thông số phải có lý do và nguồn):

```text
viết plan cho phần Load theo workflow, nếu bạn có đề xuất các thông số nào liên quan thì cần trình bày ngấn gọn lý do, nguồn để đưa ra được con số
```

**Prompt059** – 00:30 30/11/2026 (review plan Load: các lỗi tôi tìm thêm trong bản AI sinh):

```text
Bảng "AI sai gì": thêm 4 dòng cho các lỗi còn thiếu của bản AI sinh:
   - think-time không có nguồn, và khoảng hẹp hơn cách tính của MS p&p;
   - lý do chọn 50 người dùng mâu thuẫn với quyết định tăng tải bằng think_scale;
   - lệnh chạy thiếu "-f" và độ chia biểu đồ;
   - lệnh baseline ghi trong file .jmx khác với lệnh trong load.md.
Baseline chạy 100 vòng; ghi chú là giả định: với 20 vòng thì p95 chỉ dựa vào 1–2 mẫu, 100 vòng ổn định hơn mà chỉ tốn vài giây
```

**Prompt090** – 21:03 30/11/2026 (Task 2: phiên Claude Code riêng phân tích 4 file `.jtl` thô; nguyên văn `analysis/ai_session/PROMPT.md`, phần dưới đường kẻ):

```text
Bạn sẽ phân tích kết quả thô của bốn lần chạy kiểm thử hiệu năng (Load, Stress, Spike, Soak) trên backend API của một cửa hàng trực tuyến. Hãy đọc `CONTEXT.md` trước: file này mô tả các file trong thư mục, hệ thống, workflow, ý nghĩa các nhãn sampler và cấu hình tải của từng lần chạy.

Quy tắc:

- Chỉ dùng các file trong thư mục này. Không đọc, liệt kê hay tìm kiếm bất cứ thứ gì bên ngoài, và không dùng internet.
- Làm việc trực tiếp trên các file `.jtl` thô và `resources/soak_resources.csv`. Bạn được tự viết và chạy script; lưu script vào `output/`.
- Không dừng lại để hỏi tôi. Chỗ nào chưa rõ thì tự chọn, ghi rõ giả định và làm tiếp.

Hãy thực hiện phần phân tích dưới đây. Mọi con số phải có đơn vị và phải nói rõ cách tính: tính trên những dòng nào (dòng nào bị loại), throughput dùng khoảng thời gian nào, percentile tính theo phương pháp nào, và trường nào của `.jtl` là thời gian phản hồi.

1. **Thống kê theo từng lần chạy và từng label** (`01`–`07` và tổng): số mẫu, số lỗi và tỉ lệ lỗi (kèm response code và failure message của các lỗi), thời gian phản hồi trung bình, p90, p95, p99 và lớn nhất (ms), throughput (request/giây).
2. **Đọc kết quả từng lần chạy:**
   - Load: hệ thống có ổn định ở mức tải này không, và thời gian phản hồi giữa các label khác nhau thế nào?
   - Stress: điểm bão hòa (throughput không tăng thêm khi thêm thread), điểm gãy (bắt đầu có lỗi) và tải ổn định tối đa, theo từng bậc của bậc thang.
   - Spike: lỗi và thời gian phản hồi trước, trong và sau đợt tăng vọt; hệ thống có trở về mức trước đợt tăng vọt không và khi nào (ghi rõ dung sai bạn dùng).
   - Soak: ngưỡng chịu tải bằng con số cụ thể (request rate ổn định tối đa, trần bộ nhớ và xu hướng bộ nhớ theo MB/phút, CPU so với một lõi); mọi thay đổi theo thời gian.
3. **Nút thắt:** thời gian bị tiêu tốn ở đâu và vì sao, kèm bằng chứng từ kết quả (con số, label, khoảng thời gian) và từ code backend (`file:line`).
4. **Ngưỡng:** các ngưỡng hiệu năng bạn sẽ đặt cho hệ thống này trên máy này (p95 theo từng endpoint, tỉ lệ lỗi, throughput), mỗi ngưỡng kèm lý do và lần chạy làm căn cứ.
5. **Tối ưu hóa:** các thay đổi bạn đề xuất cho backend (ví dụ thêm index cho database, connection pool, bật SQLite WAL, hoặc thay đổi khác). Với mỗi đề xuất: thay đổi gì (`file:line`), hiệu quả bạn kỳ vọng trên label hoặc chỉ số nào, bằng chứng trong kết quả và trong code, và bạn chắc chắn đến mức nào.

Viết toàn bộ phần phân tích thành một tài liệu Markdown **bằng tiếng Anh** vào `output/ai_analysis.md`, rồi in nguyên văn tài liệu đó làm câu trả lời cuối cùng.
```

Toàn bộ: Phụ lục A `prompt_log.md` và `AI-02_AI_Audit_Report.md`.

## 4. Phần cụ thể AI đóng góp:

*Càng cụ thể càng tốt. Ví dụ: 'AI sinh TC01–TC15 ở Mục 3.2; tôi viết lại TC04 và TC11; AI KHÔNG đóng góp vào Mục 1, 2, 4, hoặc AI Critique.'*

| Phần bài | AI đóng góp | Tôi tự làm |
| --- | --- | --- |
| Workflow, dữ liệu CSV | Kiểm W6 so với đề và code backend, viết `workflow.md`, sinh 3 file CSV và script tạo tài khoản | Chọn W6 trong bảng chia workflow của nhóm; duyệt cách tiếp cận; chốt số tài khoản |
| Môi trường, phần cứng | Cài JMeter 5.6.3, script theo dõi tài nguyên backend, bảng phần cứng | Che IP cục bộ trong ảnh phần cứng; quyết định chỉ quay những gì đề yêu cầu |
| Plan Load | Sinh `.jmx` và bảng tham số kèm nguồn (Prompt053), chạy các lần kiểm tra plan | Tìm thêm 4 lỗi của bản AI sinh (Prompt059), chốt mọi thông số (ramp-up 50 s, baseline 100 vòng, bỏ `-f`), quyết định nguyên nhân 8 lỗi; chạy baseline và lần chạy chính thức |
| Plan Stress, Spike, Soak | Đề xuất thông số kèm nguồn, sinh plan từ plan Load đã review, chạy kiểm tra, đối chứng chỉ có tải nền (Spike), đo thử mức tải (Soak) | Chốt thông số và tiêu chí của từng kịch bản, kiểm listener Response Time Graph trong GUI trước lần chạy, chạy 3 lần chạy chính thức, quyết định nguyên nhân các lỗi trong bảng review |
| Kết quả, ngưỡng chịu tải | Tính số liệu từ `.jtl` (`jtl_stats.py`), đề xuất kết luận | Quyết định verdict từng kịch bản (Load đạt, Soak không đạt tiêu chí cửa sổ ổn định) và ngưỡng chịu tải |
| Task 2 | Phiên riêng phân tích `.jtl` (Prompt090); phiên chính tính lại giá trị đúng, săn 9 chỗ đọc sai, chạy kiểm WAL | Duyệt prompt và tự dán vào phiên riêng, chốt verdict 8 ngưỡng, 9 chỗ đọc sai và phân loại 7 đề xuất tối ưu |
| Task 3 | Mô hình kiểm thử liên tục, sơ đồ Mermaid | Chốt các giả định và giới hạn, kiểm sơ đồ hiển thị trên GitHub |
| Bug, issue | Soạn issue hiệu năng #119 và bình luận HW05 trên #14, đăng bằng `gh` | Quyết định báo bug nào, duyệt mức độ (Low) và nội dung trước khi đăng |
| Video Task 1 | Rà clip, cắt, phụ đề tiếng Việt, ghép giọng đọc | Quay 3 lần chạy chính thức, thu giọng thuyết minh, đăng YouTube (Unlisted) |
| Báo cáo, README, AI-02 | Tóm tắt từ các file đã commit, đề xuất verdict và lý do | Review, xác nhận / sửa verdict |
| Agent Skills | Viết 2 skill mới, rubric, script; sửa 2 skill dùng lại | Đưa ra quy tắc và review từng lần sửa (AI-02 #S1 … #S12) |
| AI-03 (form này) | Soạn nháp | Kiểm tra từng ý, ký |

- AI Critique (`AI_Critique.md`, bảng bằng chứng và đoạn văn), AI-02 §5 Kết luận và câu cam đoan AI-02 §6: bản nháp do Claude Code viết theo yêu cầu của tôi (01/12/2026); tôi rà soát và sửa trước khi nộp.

**AI KHÔNG đóng góp vào:** chọn workflow trong bảng của nhóm, điểm tự đánh giá, các clip quay màn hình và giọng thuyết minh, lần chạy baseline và 4 lần chạy chính thức (Load, Stress, Spike, Soak).

## 5. Cách tôi rà soát / chỉnh sửa / xác minh đầu ra AI:

*Mô tả phương pháp xác minh (chạy test, kiểm tra spec, hỏi TA, tra RFC, đối chiếu ISTQB syllabus, v.v.).*

- **Từng bước một prompt, một commit:** review kết quả mỗi bước trước khi cho làm bước sau, xem diff của từng commit.
- **Thông số có nguồn:** mỗi con số phải dẫn được tài liệu bên ngoài (JMeter manual, ISTQB CT-PT, Grafana k6, MS p&p; trích nguyên văn ở `test-plans/design/sources.md`), code của SUT hoặc một lần đo; số không có nguồn ghi là giả định và đưa vào phần giới hạn của report.
- **Plan:** chỉ chấp nhận sau các lần chạy kiểm tra cho thấy assertion fail đúng khi response sai (tài khoản bị khóa, backend chưa khởi động lại); tự mở listener trong GUI trước lần chạy chính thức; không sửa plan sau khi đã chạy.
- **Số liệu:** chỉ dùng số tính từ `.jtl` thô (`jtl_stats.py`, cùng cách tính với dashboard, `statistic_window=-1`) và đối chiếu với HTML report; không sửa tay `.jtl` hay report.
- **Task 2:** phiên phân tích tách khỏi repo; mọi con số của AI được tính lại từ `.jtl` (`analysis/review_checks.py`); kết luận nguyên nhân của AI chỉ nhận khi có lần chạy đối chứng; đề xuất tối ưu đối chiếu với code `backend/` và một lần chạy kiểm WAL.
- **Bug:** kiểm trùng trên repo nhóm trước khi đăng; mở issue kiểm nội dung, nhãn, ảnh.
- **Video:** mọi con số trong phụ đề đọc từ màn hình của lần chạy.
- **AI-02 / prompt log:** prompt và output trích bằng script từ transcript, không chép tay.

## 6. Trích dẫn (nếu môn yêu cầu):

*Môn Kiểm chứng Phần mềm dùng phong cách IEEE. Ví dụ: Anthropic. (2026). AI Tool (e.g., ChatGPT, Claude, Gemini) [Large language model]. https://claude.ai*

[1] Anthropic, "Claude Code (claude-opus-5-5)," [Large language model], 2026. Accessed: 29/11/2026 –. [Online]. Available: https://claude.ai

## 3. Cam đoan Trung thực

*Bằng việc ký tên dưới đây, tôi cam đoan thông tin khai báo ở trên là chính xác và đầy đủ. Tôi hiểu rằng việc không khai báo hoặc khai báo sai lệch về việc dùng AI sẽ bị coi là vi phạm liêm chính học thuật và có thể dẫn đến điểm 0 cho bài tập cùng việc bị chuyển lên hội đồng kỷ luật.*

Chữ ký

| Họ tên sinh viên (in hoa): | HỒ THÙY HƯƠNG |
| --- | --- |
| MSSV: | 23120046 |
| Lớp / Khoá: | CQ2023/3 |
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | ThS. Lâm Quang Vũ |
| Ngày: | 01/12/2026 |
| Chữ ký: | HỒ THÙY HƯƠNG |

Tham khảo

Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

ISTQB Foundation Level Syllabus (latest version).

Hardman, P. (2025). A Post-AI Learning Taxonomy.

Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

Anthropic (2025). Building reliable AI test agents — engineering blog.

DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
