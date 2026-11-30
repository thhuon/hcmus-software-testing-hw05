# Prompt cho phiên phân tích

Dán toàn bộ phần bên dưới đường kẻ vào một phiên Claude Code mới, mở **trong thư mục này** (`cd ~/hw05-ai-analysis && claude`). Nếu phiên đó xin đọc hay chạy bất cứ thứ gì nằm ngoài thư mục này, hãy từ chối.

---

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
