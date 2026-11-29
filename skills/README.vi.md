# Skill kiểm thử – kiểm thử hiệu năng

> Bản đọc tiếng Việt tạm thời của `README.md` — chỉ để SV đọc duyệt, xóa sau khi duyệt. Nội dung chính thức là bản tiếng Anh.

Skill của Claude Code (định dạng Agent Skills: mỗi skill một thư mục, `SKILL.md` có frontmatter `name` / `description`). Mỗi chủ đề kiểm thử một skill; mỗi skill chứa toàn bộ kỹ thuật dưới dạng các bước đánh số, mỗi prompt chạy một bước. Skill không chứa giá trị riêng của dự án nên dùng lại được cho endpoint và dự án khác.

| Chủ đề | Skill | Các bước | File đi kèm |
| --- | --- | --- | --- |
| Kiểm thử hiệu năng | performance-testing (sẽ viết trong lúc làm kịch bản Load) | – | – |
| Video demo | [recording-test-demo-videos](recording-test-demo-videos/SKILL.md) | V1 yêu cầu → V2 shot list → V3 chuẩn bị → V4 quay (tester) → V5 cắt và kiểm | `templates/shot-list.md` |
| Quản lý phiên bản | [git-commit-conventions](git-commit-conventions/SKILL.md) | Repo nào → chia việc thành commit → định dạng message → commit và push (chỉ repo của mình; repo chung giữ quy ước riêng của nó) | – |

Dùng lại từ bài trước: recording-test-demo-videos và git-commit-conventions (chép nguyên từ bài kiểm thử tự động hóa), logging-ai-prompts (prompt log từ transcript của phiên làm việc).

## Dùng skill trong một dự án

Cài bằng symlink, hoặc theo dự án ở `<project>/.claude/skills/<name>`, hoặc cho mọi dự án ở `~/.claude/skills/<name>`, trỏ tới thư mục skill. Mỗi skill đọc "Project context" từ `CLAUDE.md` của dự án; giá trị nào thiếu thì hỏi một lần, và agent đề xuất thêm nó vào `CLAUDE.md`.

Mỗi skill có `review-rubric.md`: mỗi bước một bảng, tiêu chí đánh số 1, 2, 3 …, mỗi tiêu chí là M (bắt buộc) hoặc S (nên có) kèm cách kiểm. Cách chấm điểm, cổng (gate) và các tiêu chí quy trình dùng chung cho mọi skill nằm trong [review-rubric-shared.md](review-rubric-shared.md).

## Quy tắc chung của mọi skill

- **Mỗi prompt một bước kỹ thuật.** Đầu vào của mỗi bước là output đã review và commit của bước trước.
- **Con người quyết định** mọi tham số, kết luận, ngưỡng, mức độ nghiêm trọng và thao tác trên tracker. Agent viết đề xuất đánh dấu `(proposed)`.
- **Không bịa bằng chứng.** Lần chạy, log thô, báo cáo, ảnh chụp, bản quay và lời thuyết minh đều từ máy và giọng của tester.
- **Commit** theo git-commit-conventions.
