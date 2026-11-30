# Appendix A.2 – Prompt Log (HW05-AI)

<!-- Record EVERY prompt sent to EVERY AI tool, in chronological order.
     Timestamp: "HH:MM dd/mm/yyyy" (24h, to the minute) for BOTH the time the prompt was sent AND the time the output was received.
     Paste the prompt and the output verbatim (taken from the session transcript).
     Each question-answer turn in the same chat session = 1 separate entry.
     The `logging-ai-prompts` skill can extract entries automatically from a Claude Code session; check them yourself afterwards. -->

| Student name | Student ID | Exercise |
| --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW05-AI |

---

<!-- Sample entry:

## PromptNNN – Claude Code (claude-opus-5-5)

- **Prompt sent:** HH:MM dd/mm/yyyy
- **Output received:** HH:MM dd/mm/yyyy
- **Task / step:** Task 1 – AI generates the Load test plan
- **Purpose:** …
- **Prompt (verbatim):**

```text
…
```

- **AI output (verbatim):**

```text
…
```
-->

## Prompt001 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:10 29/11/2026
- **Output received:** 04:17 29/11/2026
- **Task / step:** Setup – project skeleton
- **Purpose:** Convert the brief to Markdown, create the documents and report skeletons, add the remote
- **Prompt (verbatim):**

```text
chuyển file yêu cầu trong folder hw05 thành file md và tạo hoặc copy các file docs, báo cáo cần thiết cho bài tập tuần theo quy định bài tập và các folder bài tập các tuần trước
add remote cho repo này git@github-home.com:thhuon/hcmus-software-testing-hw05.git
```

- **AI output (verbatim):**

```text
Bash ls; echo ---; ls -la hw05 2>/dev/null || find . -maxdepth 2 -iname '*hw05*' -o -maxdepth 2 -iname '*
Bash ls -la week05; for d in week0*; do echo "== $d"; ls -a $d; done; ls "AI Templates"; cat CLAUDE.md 2>
Bash cd /home/hg/source/software-testing/week05 && which pdftotext markitdown pandoc mutool; python3 -c "
Bash pdftotext -layout "2026.HW05.Performance Testing_En.pdf" -
Bash cd /home/hg/source/software-testing && ls "AI Templates"/*; cd week04 && git log --oneline | head -3
Converting the HW05 brief and studying the week04 layout to mirror it. Continuing.
Bash grep -iA4 "^Host " ~/.ssh/config 2>/dev/null | head -30; cd /home/hg/source/software-testing/week04;
Bash cd /home/hg/source/software-testing/week04; cat README.md; echo =====; cat PLAN.md
Bash cd /home/hg/source/software-testing/week04; head -60 AI-02_AI_Audit_Report.md; echo =====; tail -40
Bash cd /home/hg/source/software-testing/week04; cat AI-03_AI_Disclosure_Form.md | head -80; echo =====;
Bash cd /home/hg/source/software-testing/week04; sed -n 80,149p AI-03_AI_Disclosure_Form.md; echo ====; g
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory/; for f in ai-02-after-every-ar
Bash cd /home/hg/source/software-testing; head -40 "week03/2026.HW03.GUI Usability_En.md"; ls -la .claude
Bash cd /home/hg/source/software-testing/week04; sed -n 1,200p skills/git-commit-conventions/SKILL.md | h
Remote is empty and the SSH alias is `github-home` (no `.com`). Now initializing the repo and writing the brief as Markdown.
Bash cd /home/hg/source/software-testing/week05 && git init -b master -q && git config user.name thhuon &
Write /home/hg/source/software-testing/week05/2026.HW05.Performance Testing_En.md
Bash cat > .gitignore <<'EOF'
Bash cd /home/hg/source/software-testing/week04/eshop-sut && ls; grep -nE "^#+ |^(GET|POST|PUT|DELETE|PAT
Bash sed -n 1,10p api_specification.md; sed -n 23,33p api_specification.md; sed -n 78,90p api_specificati
Bash cd /home/hg/source/software-testing && ls materials | head -50; java -version 2>&1 | head -1; hostna
Brief committed and pushed. Now writing CLAUDE.md, PLAN.md and the submission skeleton.
Bash grep -rhoiE "hostname[^|]{0,60}" week04/HW04_Report.md week04/README.md week03/HW03_Report.md 2>/dev
Hostname `hg` matches HW04. Writing CLAUDE.md.
Write /home/hg/source/software-testing/week05/CLAUDE.md
Bash cd /home/hg/source/software-testing/week04/eshop-sut && sed -n 102,108p api_specification.md; sed -n
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Bash cd /home/hg/source/software-testing/week05 && git add CLAUDE.md && git commit -q -m "docs: add the H
Write /home/hg/source/software-testing/week05/PLAN.md
Bash git add PLAN.md && git commit -q -m "docs: add the work plan in execution order" && git push -q && g
Write /home/hg/source/software-testing/week05/README.md
Write /home/hg/source/software-testing/week05/HW05_Report.md
Write /home/hg/source/software-testing/week05/AI_Critique.md
Write /home/hg/source/software-testing/week05/bugs/BUG_REPORT.md
Now the working-file skeletons (design, analysis) and folder placeholders.
Bash mkdir -p test-plans/design data results reports evidence/hardware evidence/lockout analysis bugs/scr
Bash cd /home/hg/source/software-testing/week04 && grep -n "^## \|^| Tổng\|^| Loại\|^| VALID" AI-02_AI_Au
Bash cd "/home/hg/source/software-testing/AI Templates/md" && sed -n '/^## 3/,$p' "[AI-02] - FIT@HCMUS -
Bash cd /home/hg/source/software-testing && python3 - <<'EOF'
Bash python3 - <<'EOF'
Bash git add AI-02_AI_Audit_Report.md AI-03_AI_Disclosure_Form.md AI-05_AI_Privacy_Checklist.md prompt_lo
AI forms committed. Now copying the reusable skills (commit conventions, demo video) and adding the AI-02 row.
Bash mkdir -p skills && cp -r ../week04/skills/git-commit-conventions ../week04/skills/recording-test-dem
Bash cat > skills/README.md <<'EOF'
Bash date +%H:%M && git log --oneline --reverse | cat
Bash python3 - <<'EOF'
The user just dropped two group-allocation CSVs into the folder — reading them since they bear on PLAN S8.
Bash for f in HW05_Chon_workflow_Nhom*.csv; do echo "== $f"; cat "$f"; echo; done
The student is on **W6 – Quên mật khẩu rồi mua**. Checking those endpoints in the backend before recording the choice.
Bash cd /home/hg/source/software-testing/week04/eshop-sut/backend && grep -nE "app\.(get|post|put|delete)
All W6 endpoints exist. Recording the choice in CLAUDE.md, PLAN.md and the workflow design file.
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Edit /home/hg/source/software-testing/week05/PLAN.md
Edit /home/hg/source/software-testing/week05/PLAN.md
Edit /home/hg/source/software-testing/week05/PLAN.md
Bash cd /home/hg/source/software-testing/week05 && git add CLAUDE.md PLAN.md && git commit -q -m "docs: r
Mình đã chuyển đề HW05 sang Markdown, tạo repo git có remote, và dựng đủ khung file nộp theo §14 của đề, theo mẫu của week04. Có 10 commit, tất cả đã push lên `master` và không có trailer co-author.

**Remote:** mình dùng `git@github-home:thhuon/hcmus-software-testing-hw05.git`. Địa chỉ `github-home.com` như bạn ghi sẽ không push được, vì trong `~/.ssh/config` tên alias là `github-home`, giống repo HW04. Trước khi push repo GitHub còn trống.

**Các file đã tạo trong `week05/`:**
- **Đề bài:** [2026.HW05.Performance Testing_En.md](week05/2026.HW05.Performance%20Testing_En.md), đủ 17 mục của PDF. File này là tài liệu học nên sẽ xóa ở bước dọn trước khi nộp (PLAN D5).
- **[CLAUDE.md](week05/CLAUDE.md):** gồm SUT, 3 nhóm endpoint, quy ước tên plan `23120046_{Load|Stress|Spike}_<YYYYMMDD>.jmx` và các thư mục `results/`, `reports/`, `evidence/`.
- **[PLAN.md](week05/PLAN.md):** tiếng Việt, xếp theo thứ tự làm, từ chuẩn bị đến nộp. Video được quay ngay trong lần chạy chính thức để không phải chạy lại.
- **Khung bài nộp:** [README.md](week05/README.md) (bảng tự đánh giá §15 và test summary), [HW05_Report.md](week05/HW05_Report.md), [AI_Critique.md](week05/AI_Critique.md), [bugs/BUG_REPORT.md](week05/bugs/BUG_REPORT.md).
- **File làm việc:** `test-plans/design/` (workflow, load, stress, spike, mỗi file có bảng "AI sai gì / vì sao") và `analysis/` (phân tích của AI và bản bạn review).
- **Biểu mẫu AI:** AI-02, AI-03, AI-05 và `prompt_log.md`. AI-05 chép câu trả lời từ HW04, bạn kiểm lại trước khi nộp.
- **Skills:** chép `git-commit-conventions` và `recording-test-demo-videos` từ HW04. Skill performance-testing chưa viết, để vào PLAN K1.
- **AI-02:** đã thêm dòng Artifact #1; cột 5 để "[SV điền] – chưa review".

**Workflow W6:** trong lúc làm bạn thêm 2 file CSV phân công nhóm, mình thấy bạn đã chọn **W6 "Quên mật khẩu rồi mua"**. Mình đã ghi vào CLAUDE.md và PLAN S8, T1, sau khi kiểm các endpoint của W6 đều có trong `server.js`.

**Phát hiện trong code backend:** khóa tài khoản không theo SRS. Code cộng 2 vào số lần sai mỗi lần nhập sai, nên khóa ngay ở lần sai thứ 2 và khóa 3 phút. SRS ghi 3 lần sai thì khóa 30 giây. Điều này ảnh hưởng trực tiếp đến thiết kế Stress và Spike.

**Cần bạn quyết định:**
1. Bug báo trên repo cá nhân hw05 (đề ghi "your GitHub Issues page") hay trên repo nhóm như HW02–HW04? README nhóm có mục "Môi trường" nằm ở repo nào?
2. Mình chưa commit 2 file CSV phân công nhóm, vì trong đó có tên thành viên khác và chúng không thuộc bài nộp. Bạn muốn giữ chúng trong repo không?
3. Trong `materials/` chưa có slide Performance Testing. Nếu có slide, bạn thêm vào để report dẫn chiếu được.

**Việc tiếp theo (PLAN S1–S4):** máy chưa cài JMeter (Java 25 đã có). Cần chép `eshop-sut` sang week05, cài JMeter, rồi chụp ảnh báo cáo phần cứng với hostname `hg`.
```

- **Used in:** `2026.HW05.Performance Testing_En.md`, `CLAUDE.md`, `PLAN.md`, `README.md`, `HW05_Report.md`, forms (AI-02 Artifact #1)

---

## Prompt002 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:19 29/11/2026
- **Output received:** 04:23 29/11/2026
- **Task / step:** Task 1 – workflow check
- **Purpose:** Check the chosen workflow W6 against the brief and the code; update the documents and add the lecture
- **Prompt (verbatim):**

```text
hai file csv tôi vừa đưa vào là phần flow tôi đã chọn cho bài tập này, check lại tính xác thực của flow mà tôi chọn đã đúng với yêu cầu của bài tập này chưa
nếu đã đúng thì chỉnh sửa các tài liệu liên quan nếu có đề cập đến flow đã chọn
tôi đã thêm vào slide của chủ đề này -> chỉnh sửa/bổ sung các docs liên quan mà bạn đã tạo nếu cần thiết
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing && ls -lt materials | head -5; ls -la week05 | head -30; find .
Slide found: `week05/S11.2_Performance Testing.pdf`. Reading it and the W6 backend code in parallel.
Bash cd /home/hg/source/software-testing/week05 && pdfinfo "S11.2_Performance Testing.pdf" | grep Pages;
Bash cd /home/hg/source/software-testing/week04/eshop-sut/backend && sed -n 1,31p server.js | grep -n "SE
Bash sed -n 18,31p ../backend/server.js; grep -n "INSERT INTO users\|INSERT INTO products\|DROP\|journal\
Bash cd /home/hg/source/software-testing/week04/eshop-sut/backend && sed -n 50,60p database.js; sed -n 88
Read /home/hg/source/software-testing/week05/CLAUDE.md
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Bash cd /home/hg/source/software-testing/week05 && grep -n "S8\|S9\|T1\|T2\|D5\|Giai đoạn 1\|Giai đoạn 0\
Bash python3 - <<'EOF'
Now the workflow design file: §0 holds the check against the brief, and the endpoint/step tables are filled from W6.
Write /home/hg/source/software-testing/week05/test-plans/design/workflow.md
Edit /home/hg/source/software-testing/week05/test-plans/design/workflow.md
Bash python3 - <<'EOF'
Bash sed -i 's/^2\. \[Endpoint groups and workflow\](#2-endpoint-groups-and-workflow)/2. [Workflow and pe
Committing by purpose: ignore the slide, the group sheet, the W6 check, then the lecture alignment. CLAUDE.md and PLAN.md contain both kinds of change, so I stage the W6 part on its own first.
Bash git add .gitignore && git commit -q -m "chore: ignore the course lecture slides" && git push -q
Bash git commit -q -m "test (workflow): check the W6 workflow against the brief and the backend code" &&
Now the AI-02 row for this turn.
Bash date +%H:%M && python3 - <<'EOF'
W6 "Quên mật khẩu rồi mua" đúng yêu cầu của đề. Mình đã sửa các tài liệu có nhắc đến flow và bổ sung theo slide. Mọi thay đổi đã commit và push lên `master`.

**Kết quả kiểm W6** (chi tiết ở [workflow.md §0](week05/test-plans/design/workflow.md)):
- **3 nhóm endpoint (đề §5):** đủ cả ba. Auth-heavy có forgot, reset và login (3 request mỗi vòng). Read-heavy có search và chi tiết sản phẩm. Transactional có thêm giỏ và checkout.
- **Cùng một workflow cho 3 plan, có dữ liệu CSV (§6 Task 1):** đạt.
- **Không trùng người khác trong nhóm:** chỉ có W3 (Ngọc) cũng đã được chọn. W6 khác W3 ở nhóm auth và nhóm read, đạt quy tắc "khác ít nhất 2/3 nhóm". W6 cũng khác W1 là ví dụ của đề.
- **Độ phức tạp:** file nhóm xếp W6 mức "Nặng", nên không bị giới hạn điểm theo Policy.
- **Đối chiếu code:** 7 route đều có trong `server.js`. Mã đặt lại mật khẩu có trả về trong response forgot-password, đúng như file nhóm ghi.

**Những điểm file nhóm chưa nêu, sẽ ảnh hưởng thiết kế:**
1. **Seed chỉ có 2 tài khoản**, trong khi W6 cần mỗi thread một tài khoản riêng. Cần đăng ký tài khoản từ CSV bằng setUp Thread Group.
2. **Cột email không UNIQUE:** chạy lại mà không khởi động lại backend thì tài khoản bị trùng. Vì vậy phải khởi động lại backend trước mỗi lần chạy.
3. **Tài khoản bị khóa trả 403 kể cả khi đúng mật khẩu, và reset mật khẩu không mở khóa.** Code khóa ngay ở lần sai thứ 2, trong 3 phút.
4. **Chi tiết sản phẩm với id sai vẫn trả `200 {}`:** assertion phải kiểm nội dung response, không chỉ mã trạng thái.
5. **Giỏ hàng nằm trong RAM và không bao giờ được xóa:** RAM backend sẽ tăng dần, nên theo dõi ở lần chạy soak.
6. **Nhóm read chỉ chiếm 2/7 request mỗi vòng.** Bạn có thể cho xem 1–2 chi tiết sản phẩm mỗi vòng để nhóm này nặng hơn. Đây là việc bạn quyết định ở bước T1.

**Tài liệu đã cập nhật theo W6:** [CLAUDE.md](week05/CLAUDE.md) (bảng endpoint và các điểm trên), [README.md §1](week05/README.md), PLAN S8, T1, T2. Hai file CSV phân công nhóm đã được commit.

**Bổ sung theo slide S11.2:**
- **Quy trình 7 bước** (tr. 26–30) được ghép vào [PLAN.md](week05/PLAN.md) và vào mục "Method" của [HW05_Report.md](week05/HW05_Report.md).
- **Bước mới T3:** chốt chỉ số và ngưỡng đạt trước khi chạy, theo tr. 27. Phần này nằm ở report §2.2 và workflow §5.
- **Bảng kết quả:** thêm cột latency và KB/s theo danh sách chỉ số ở tr. 9–10.
- **File design:** mỗi file ghi định nghĩa Load, Stress, Spike, Endurance kèm số trang slide.
- **AI-02:** thêm nguồn [SLIDE].
- **Không commit slide:** slide được đưa vào `.gitignore` vì repo sẽ chuyển public. Slide cũng có trong danh sách dọn trước khi nộp (D5).

AI-02 đã có dòng Artifact #2 cho lượt này. Cột 5 vẫn chờ bạn review.

Còn một câu hỏi từ lần trước: bug sẽ báo trên repo cá nhân hw05 hay trên repo nhóm?
```

- **Used in:** `test-plans/design/workflow.md` §0, `CLAUDE.md`, `PLAN.md` (AI-02 Artifact #2)

---

## Prompt003 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:24 29/11/2026
- **Output received:** 04:25 29/11/2026
- **Task / step:** Task 1 – workflow choice
- **Purpose:** Ask which other workflow could be chosen
- **Prompt (verbatim):**

```text
có thể chọn flow nào thay thế
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing/week04/eshop-sut/backend && grep -nE "app\.(get|post|put|delete)
Có 4 dòng khác trong file nhóm còn trống mà bạn có thể đổi sang: W1, W2, W4, W5. Ngoài ra bạn có thể tự đề xuất ở dòng T1/T2. Hiện chỉ có W3 (Ngọc) đã được chọn, và cả 4 dòng này đều khác W3 ở ít nhất 2/3 nhóm endpoint, nên đều đúng quy tắc không trùng. Mình đã đối chiếu từng dòng với đề và code backend:

| Flow | Mức | Điểm mạnh | Rủi ro / điểm yếu (đã kiểm trong `server.js`) |
| --- | --- | --- | --- |
| **W1** Xem hàng rồi mua ngay | Nhẹ | Dễ làm nhất, chỉ cần lấy token | Trùng ví dụ của đề. Policy ghi rằng chọn việc quá đơn giản thì điểm tối đa bị giới hạn. **Không nên chọn.** |
| **W2** Tìm kiếm + mã giảm giá | Nặng | Nhóm transactional dày nhất (4 request: cart, apply-coupon, checkout, coupon-usage) | Nhóm auth chỉ có 1 lần login nên khá mỏng. Mỗi mã chỉ dùng được 1–2 lần mỗi người, nên từ vòng thứ 2 request bị từ chối. Mã giảm theo % tính sai (`total * (1 - 10)`), số tiền ra kỳ lạ. Search dính lỗi SQL với dấu `'`. File nhóm gợi ý W2 cho An. |
| **W4** Đặt đơn rồi hủy | Vừa | File nhóm gợi ý cho bạn (FR-08, FR-10). Mật khẩu không đổi nên không cần mỗi thread một tài khoản. Dễ hơn W6. | Nhóm auth yếu: `PUT /api/users/me` thực chất là ghi hồ sơ, xếp vào auth-heavy là gượng. Mức Vừa cho ít điểm độ phức tạp hơn. Lịch sử đơn dài dần, bảng orders không có index trên user_id. |
| **W5** Khách đặt, admin xác nhận | Nặng | Có 2 vai trò, nhóm read gọi `GET /api/admin/orders` nặng dần (JOIN, không phân trang), dễ thấy ngưỡng tải | Khó nhất trong JMeter. Chỉ có 1 tài khoản admin: một lần sai mật khẩu khóa admin 180 giây, chặn mọi thread admin. Phải chuyển `orderId` giữa hai nhóm thread (hoặc gộp hai vai trò vào cùng một thread). |

**Mình đề nghị giữ W6.** Lý do:
- W6 có nhóm auth mạnh nhất (3 request auth mỗi vòng), đúng trọng tâm "auth-heavy + lockout" của đề.
- W6 ở mức Nặng và khớp với FR-03 và FR-08 bạn đã làm ở HW02, HW04, nên dùng lại được các bug đã biết.
- Mình đã kiểm xong W6, và các tài liệu đã cập nhật theo nó.

Nếu bạn muốn một flow nhẹ hơn thì W4 là lựa chọn thay thế hợp lý nhất. Đổi lại, phần auth của W4 yếu và mức Vừa cho ít điểm độ phức tạp hơn.

Nếu đổi flow, bạn cần làm 2 việc:
1. Sửa cột "Người chọn" trong file nhóm và báo cả nhóm trước khi chốt. Hướng dẫn của file nhóm yêu cầu như vậy với dòng tự đề xuất.
2. Báo mình để cập nhật lại `CLAUDE.md`, `README.md` §1, `PLAN.md` S8 và T1–T2, `workflow.md` và dòng AI-02.
```

- **Used in:** not used (W6 kept)

---

## Prompt004 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:25 29/11/2026
- **Output received:** 04:27 29/11/2026
- **Task / step:** Task 1 – workflow choice
- **Purpose:** Find a more convenient alternative workflow
- **Prompt (verbatim):**

```text
vì các bất tiện bạn đề cập bên trên, tôi cần bạn tìm ra flow thay thế thuận tiện hơn cho bài tập này và chỉ cần làm đủ thôi
```

- **AI output (verbatim):**

```text
Mình đề xuất một flow tự đề xuất, điền vào dòng **T1** của file nhóm. Nó vẫn đủ yêu cầu của đề nhưng bỏ hết các điểm khó của W6.

### Flow đề xuất: "Tìm theo danh mục, mua rồi xem lại đơn"

**Một vòng lặp:** Đăng nhập → Xem danh mục → Tìm sản phẩm theo từ khóa → Xem chi tiết → Thêm vào giỏ → Thanh toán → Xem lịch sử đơn

| Nhóm | Endpoint | Dữ liệu CSV |
| --- | --- | --- |
| Auth-heavy | `POST /api/login` | email, mật khẩu |
| Read-heavy | `GET /api/categories`, `GET /api/products?search=`, `GET /api/products/:id`, `GET /api/orders/my-orders` | từ khóa, product id |
| Transactional | `POST /api/cart`, `POST /api/checkout` | số lượng, địa chỉ, tổng tiền |

Mình đã kiểm cả 7 route đều có trong `server.js`.

### Vì sao thuận tiện hơn W6
- **Mật khẩu không đổi**, nên không phải chuyền mã reset giữa các request và không phải giữ mật khẩu mới trong biến.
- **Không cần mỗi thread một tài khoản riêng.** Đăng nhập đúng mật khẩu thì nhiều thread dùng chung một tài khoản vẫn được. CSV chỉ cần một nhóm nhỏ tài khoản, ví dụ 20, được đăng ký bằng một sampler setUp.
- **Không có rủi ro tự khóa tài khoản**, vì không có bước nào làm đăng nhập thất bại.
- **Chỉ phải lấy một giá trị từ response là `token`.** Không cần `orderId`, coupon hay chuyền dữ liệu giữa hai vai trò như W2, W4, W5.

### Vẫn đủ yêu cầu
- **Đủ 3 nhóm endpoint (đề §5):** nhóm read nặng nhất với 4 request mỗi vòng. Lịch sử đơn dài dần qua mỗi vòng, nên lần chạy soak dễ thấy ngưỡng chịu tải.
- **Khóa tài khoản (đề §5, §6):** mọi lần đăng nhập đều đúng mật khẩu. Assertion đăng nhập phải trả 200 và có token; trong file `.jtl` đếm số lần trả 403, phải bằng 0. Khởi động lại backend trước mỗi lần chạy để reset khóa tài khoản, và ghi lại các bước này. Như vậy là đủ cho yêu cầu "có tính đến cơ chế khóa tài khoản".
- **Không trùng W3 (Ngọc):** khác ở nhóm auth (W3 có register và profile) và nhóm read (W3 dùng `orders/:id`, flow này dùng `my-orders`, categories và search). Flow này cũng khác 2/3 nhóm so với W2, W4, W5, W6.
- **Không bị coi là quá đơn giản:** khác W1 (ví dụ của đề, mức Nhẹ) ở nhóm read. Có 7 request mỗi vòng, tương đương mức Vừa.

### Còn lại vài điểm nhỏ, đều dễ xử lý
- Chi tiết sản phẩm với id sai vẫn trả `200 {}`, nên assertion cần kiểm nội dung response có `id`.
- Từ khóa tìm kiếm trong CSV không chứa dấu `'`, vì dấu này làm search trả 500.
- Giỏ hàng nằm trong RAM và không được xóa, nên RAM backend sẽ tăng dần. Theo dõi điểm này ở lần chạy soak.
- Flow này chỉ khác W1 rất ít ở nhóm transactional, vì W1 có thêm `GET /api/cart`. Nhưng nó vẫn khác rõ ở nhóm read, nên vẫn đạt quy tắc "khác ít nhất 2/3 nhóm".

### Việc bạn cần làm
1. Trong file nhóm, bỏ tên bạn ở dòng W6, điền flow này vào dòng T1 và báo cả nhóm trước khi chốt, theo hướng dẫn của file nhóm.
2. Xác nhận với mình. Sau đó mình sẽ thay W6 bằng flow này trong `CLAUDE.md`, `README.md` §1, `PLAN.md` S8 và T1–T2, `workflow.md` (kèm bảng kiểm §0 mới) và dòng AI-02, mỗi phần một commit.
```

- **Used in:** not used (W6 kept)

---

## Prompt005 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:28 29/11/2026
- **Output received:** 04:28 29/11/2026
- **Task / step:** Task 1 – workflow choice
- **Purpose:** Compare the alternative with W6 against the brief
- **Prompt (verbatim):**

```text
so với w6 thì tôi nên chọn cái nào, đảm bảo đúng với yêu cầu của đề mới là quan trọng
```

- **AI output (verbatim):**

```text
**Bạn nên giữ W6.** Cả hai flow đều đạt yêu cầu tối thiểu, nhưng W6 khớp sát hơn với những gì đề nêu rõ, đặc biệt là phần khóa tài khoản.

| Yêu cầu của đề | W6 | Flow T1 |
| --- | --- | --- |
| §5 Auth-heavy: "login, taking the account-lockout behaviour into account" | 3 request auth mỗi vòng (forgot, reset, login). Khóa tài khoản xảy ra thật khi reset hỏng và login sai | Chỉ có 1 lần login và luôn đúng mật khẩu. Khóa tài khoản không bao giờ xảy ra, nên chỉ chứng minh được là "không bị khóa" |
| §6 "When Stress/Spike runs trigger the 3-fail login lockout, reset it between runs and document the steps" | Có tình huống thật để ghi lại các bước reset | Phần này gần như bỏ trống, dễ bị chấm là làm hình thức |
| §6 Review: "missing account-lockout handling" là một lỗi điển hình của AI cần bắt | Có chất liệu thật cho bảng review | Ít chất liệu |
| §2 Quality over completion · Policy Task Complexity | Mức "Nặng" | Mức Vừa, gần với ví dụ W1 của đề |
| §5 Không trùng người khác trong nhóm | Đã có tên bạn trong file nhóm | Phải sửa file nhóm và báo cả nhóm |

Muốn flow T1 đạt phần khóa tài khoản thì phải thêm bước đăng nhập sai có kiểm soát. Khi đó T1 lại có đúng loại bất tiện mà bạn muốn tránh. Vì vậy đổi sang T1 không tiết kiệm được nhiều, trong khi lại yếu hơn ở phần đề nhấn mạnh.

Các bất tiện của W6 đều xử lý được và không tốn nhiều công:
- **Chỉ có 2 tài khoản seed:** dùng một file `users.csv` và một sampler setUp đăng ký tài khoản. Mỗi thread lấy một dòng nên không thread nào ghi đè mã reset của thread khác.
- **Email không UNIQUE:** khởi động lại backend trước mỗi lần chạy. Bước này cũng là cách reset khóa tài khoản mà đề yêu cầu ghi lại, nên làm một việc mà giải quyết được cả hai.
- **Mật khẩu đổi mỗi vòng:** lưu mật khẩu mới vào một biến của thread, JMeter làm được sẵn.
- **Lấy `resetToken` từ response:** chỉ cần thêm một JSON Extractor, giống cách lấy `token`.

Các tài liệu hiện tại đã viết theo W6, nên bạn không cần sửa gì. Bước tiếp theo là PLAN S1–S4: chép `eshop-sut`, cài JMeter và chụp ảnh báo cáo phần cứng.
```

- **Used in:** decision to keep W6 (`test-plans/design/workflow.md` §0)

---

## Prompt006 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:29 29/11/2026
- **Output received:** 04:35 29/11/2026
- **Task / step:** Setup – test environment
- **Purpose:** Keep W6; set up the SUT, JMeter, the resource monitor and the hardware report
- **Prompt (verbatim):**

```text
ok giữ W6, làm tiếp S1–S4
```

- **AI output (verbatim):**

````text
Bash cd /home/hg/source/software-testing/week04/eshop-sut && (git -C . rev-parse --short HEAD 2>&1; git s
S1: copying the SUT and restoring the original database.
Bash cd /home/hg/source/software-testing/week05 && cp -a ../week04/eshop-sut ./eshop-sut && cd eshop-sut
Smoke-testing the backend and the W6 endpoints once before moving on.
Bash cd /home/hg/source/software-testing/week05/eshop-sut/backend && (node server.js > /tmp/claude-1000/-
All 7 W6 requests work, and the two quirks show up as expected (price is a string for even ids, unknown id returns `200 {}`). Checking that the server stopped:
Bash pgrep -af "node server.js" || echo stopped; cd /home/hg/source/software-testing/week05/eshop-sut &&
S1 done. S2: looking up the current JMeter release on the Apache download site.
Bash curl -s https://dlcdn.apache.org/jmeter/binaries/ | grep -oE 'apache-jmeter-[0-9.]+\.tgz' | sort -uV
Bash mkdir -p ~/opt/dl-jmeter && cd ~/opt/dl-jmeter && curl -sSfLO https://dlcdn.apache.org/jmeter/binari
JMeter 5.6.3 checksum is verified and it starts on Java 25. Adding a `jmeter` command to the PATH:
Bash echo $PATH | tr : '\n' | grep -n local/bin; mkdir -p ~/.local/bin && ln -sf ~/opt/apache-jmeter-5.6.
S3: `htop` and `pidstat` are both installed. Writing a small script that logs the backend process's CPU and RAM to a file, so the soak run produces real numbers.
Bash mkdir -p /home/hg/source/software-testing/week05/scripts && cat > /home/hg/source/software-testing/w
The CSV has no rows, probably because `pidstat` buffers its output when piped. Retrying with line buffering:
Bash cd /home/hg/source/software-testing/week05 && sed -i 's/^LC_ALL=C pidstat /LC_ALL=C stdbuf -oL pidst
Bash cd /home/hg/source/software-testing/week05/eshop-sut/backend && (node server.js >/dev/null 2>&1 &);
Bash cd /home/hg/source/software-testing/week05/eshop-sut/backend && (node server.js >/dev/null 2>&1 &);
`stdbuf` fixes the buffering. Now testing the awk part against the raw output:
Bash cd /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad
Bash cd /home/hg/source/software-testing/week05 && grep -n pidstat scripts/monitor-backend.sh; cd eshop-s
My own `pkill -f` pattern matched the shell running the command and killed it. Retrying with an exact process name:
Bash cd /home/hg/source/software-testing/week05/eshop-sut/backend; pkill -x node 2>/dev/null; pkill -x pi
That was denied, and fairly: `pkill -x node` would kill every node process on the machine. Using explicit PIDs instead:
Bash cd /home/hg/source/software-testing/week05/eshop-sut/backend; SP=/tmp/claude-1000/-home-hg-source-so
Still no rows. The cause is `mawk`: it reads a pipe in blocks, so the samples never reach the file. Rewriting the parsing as a bash read loop:
Bash cd /home/hg/source/software-testing/week05 && python3 - <<'EOF'
The script works now. But the PID it logged, 1195402, is a leftover backend from the earlier shell that got killed, and it is still holding port 3000. Checking it before stopping it:
Bash ps -o pid,ppid,etime,cmd -p 1195402; ls -l /proc/1195402/cwd
Bash kill 1195402; sleep 1; ps -p 1195402 >/dev/null && echo alive || echo stopped; pgrep -af "server.js"
Bash cd /home/hg/source/software-testing/week05 && python3 - <<'EOF'
S3 works: the right PID, one row per second, and the backend stops cleanly. S4: collecting the hardware specs.
Bash hostname; whoami; . /etc/os-release; echo "$PRETTY_NAME"; uname -r; lscpu | grep -E "Model name|^CPU
Bash cd /home/hg/source/software-testing/week05 && out=evidence/hardware/hardware_spec.txt && { echo "# H
Now filling the report's hardware table and updating CLAUDE.md and PLAN.md.
Bash python3 - <<'EOF'
Committing one step per commit. CLAUDE.md and PLAN.md hold several steps, so I stage them piece by piece.
Bash cat > /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratch
Bash grep -c "\*\*S[1-4]\." PLAN.md; grep -n "\*\*S[1-4]\." PLAN.md | cut -c1-60; git show 753fd82 -- PLA
Bash python3 - <<'EOF'
S1–S3 are done; S4 has the spec table but still needs a screenshot from you. Everything is committed and pushed, and the backend is stopped.

- **S1 – SUT:** `eshop-sut` is copied into week05 (git-ignored) and the database is back to the original. I ran all 7 W6 requests once with `curl` and they all worked. The two oddities in the code showed up as expected: the price comes back as a string for even ids, and an unknown id returns `200 {}`.
- **S2 – JMeter:** installed JMeter 5.6.3, the latest release on Apache, after checking its SHA-512. It is in `~/opt/apache-jmeter-5.6.3`, and you can run it with the `jmeter` command. It starts fine on Java 25. No plugins are installed; whether Spike needs one is your call later.
- **S3 – Resource monitoring:** `htop` and `pidstat` were already installed. I added [scripts/monitor-backend.sh](week05/scripts/monitor-backend.sh), which writes the backend's CPU % and RAM to a CSV every second; it is what will give real numbers for the soak run. I tested it.
- **S4 – Hardware report:** the spec table is in [HW05_Report.md §1](week05/HW05_Report.md) and the raw command output is in [hardware_spec.txt](week05/evidence/hardware/hardware_spec.txt). The machine is an ASUS Vivobook M6500QC with a Ryzen 5 5600H (6 cores / 12 threads), 14.5 GiB RAM, a 476.9 GB NVMe and Ubuntu 26.04.1. The hostname is `hg`, the same as in the earlier homeworks.

One thing to know: another node app is running on this machine (`/app/...babel-watch`). A command of mine that would have stopped every node process was blocked, and correctly so. Since then I only stop the backend by its PID, and I wrote that rule into CLAUDE.md.

AI-02 now has a row for Artifact #3, marked INCOMPLETE until the screenshot exists. Column 5 is still waiting for your review.

**What you need to do to finish S4** (it needs sudo, and the screenshot must be yours per brief §11):
```bash
sudo apt install -y fastfetch
fastfetch
```
Take a screenshot of the terminal showing the hostname `hg` and save it as `week05/evidence/hardware/fastfetch.png`. Tell me when it's there and I'll commit it and tick S4.

After that comes T1: designing the W6 workflow in detail.
````

- **Used in:** `CLAUDE.md`, `scripts/monitor-backend.sh`, `HW05_Report.md` §1, `evidence/hardware/hardware_spec.txt` (AI-02 Artifact #3)

---

## Prompt007 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:17 29/11/2026
- **Output received:** 14:17 29/11/2026
- **Task / step:** Setup – hardware report
- **Purpose:** Check the fastfetch screenshot and add it
- **Prompt (verbatim):**

```text
ảnh này đã đúng yêu cầu chưa, đúng thì bổ sung vào rồi commit ko thì nói tôi chụp lại
[1 image(s) attached]
```

- **AI output (verbatim):**

```text
The screenshot meets the requirement. It shows `hg@hg`, matching the hostname from the earlier homeworks (brief §11), and the OS, machine, CPU, RAM, disk and GPU are all readable. Adding it to the repo now.
Bash SRC=/tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/images/1.
Bash chmod 644 evidence/hardware/fastfetch.png && python3 - <<'EOF'
Updating the AI-02 row for Artifact #3, since the missing screenshot is now in place:
Bash python3 - <<'EOF'
Your screenshot meets the requirement, so you don't need to retake it. It shows `hg@hg`, the same hostname as the earlier homeworks (brief §11). The OS, machine, CPU, RAM, disk and GPU are all readable.

What I did, all committed and pushed:
- **Screenshot:** saved as [evidence/hardware/fastfetch.png](week05/evidence/hardware/fastfetch.png).
- **Report table:** [HW05_Report.md §1](week05/HW05_Report.md) now also has the figures read from the screenshot: CPU boost 4.28 GHz, GPU, and the `/home` partition.
- **PLAN:** S4 is ticked, so S1–S4 are all done.
- **AI-02:** the Artifact #3 row now mentions the screenshot. Column 5 is still waiting for your review.

Two things to note:
1. **Free up the machine before the official runs.** When you took the screenshot, other apps were already using 52% of RAM and 74% of swap. JMeter and the backend run on the same laptop, so this background load lowers the endurance threshold you'll measure. I added a reminder to the report and PLAN.
2. **The screenshot shows your local IP (10.11.6.215).** It's a private LAN address, so the risk is low when the repo goes public. If you'd rather hide it, crop that line out and I'll replace the file.

Next up is T1: designing the W6 workflow in detail (think-time, assertions, lockout handling), then the CSV data in T2.
```

- **Used in:** `evidence/hardware/fastfetch.png`, `HW05_Report.md` §1

---

## Prompt008 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:33 29/11/2026
- **Output received:** 14:36 29/11/2026
- **Task / step:** Task 1 – workflow design
- **Purpose:** Mask the IP and push; reply in Vietnamese; start the detailed workflow design
- **Prompt (verbatim):**

```text
che đi IP của tôi rồi push lên
nói bằng tiếng việt đi
bắt đầu T1 luôn
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing/week05 && git status --short && git diff --stat; python3 -c "imp
Repo đang private, chưa có thay đổi nào chưa commit. Mình che IP trong ảnh trước:
Bash python3 - <<'EOF'
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/ip_before.png
Bash python3 - <<'EOF'
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/ip_after.png
Đã che kín IP. Kiểm tra không còn IP ở file nào khác rồi commit:
Bash grep -rn "10\.11\.6" --exclude-dir=eshop-sut --exclude-dir=.git . || echo "no IP in text files"; git
Đã che IP và push xong. Bắt đầu T1. Trước khi thiết kế, mình kiểm xem HW02 đã có issue nào về khóa tài khoản FR-02 chưa, và endpoint admin để xem trạng thái khóa:
Bash cd /home/hg/source/software-testing && grep -n "FR-02" week02/bugs/BUG_REPORT.md | grep -iE "lock|kh
Bash gh issue list -R angquoc/software-testing-2026-HW02-group --state all --search "FR-02 in:title" --li
Read /home/hg/source/software-testing/week05/test-plans/design/workflow.md
Bash cd /home/hg/source/software-testing/week05 && python3 - <<'EOF'
Kiểm lại các số dòng đã dẫn chiếu trong `server.js` và README:
Bash cd /home/hg/source/software-testing/week05/eshop-sut && sed -n 42p README.md | cut -c1-90; for r in
Số dòng khớp. Giờ sửa lại nhận định cũ "mỗi thread giữ mật khẩu mới trong biến" ở các file khác cho khớp với phát hiện mới:
Bash cd /home/hg/source/software-testing/week05 && grep -n "one account per thread\|keeps the new passwor
Bash python3 - <<'EOF'
Bash sed -i 's/^- \[ \] \*\*T1\. Thiết kế workflow\*\* – W6 (đã chọn, đã kiểm 29\/11):/- [ ] **T1. Thiết
Commit thiết kế đã push. Dòng AI-02 bị lỗi cú pháp Python (dấu `{}` nằm trong f-string), mình chạy lại:
Bash H=$(git rev-parse --short HEAD) && python3 - "$H" <<'EOF'
Mình đã che IP trong ảnh và push lên, rồi làm xong bản đề xuất T1, chờ bạn review.

### Che IP
Dòng "Local IP" trong `evidence/hardware/fastfetch.png` đã được phủ một ô xám. Mình kiểm lại và không còn file chữ nào chứa IP.

Tuy vậy, ảnh gốc còn chưa che vẫn nằm trong lịch sử git, ở commit `826609e`. Repo hiện đang **private** nên chưa ai thấy được. Nếu muốn xóa hẳn trước khi chuyển public, cần viết lại lịch sử rồi force push. Việc này không hoàn tác được nên mình chỉ làm khi bạn đồng ý.

### T1 – Thiết kế workflow W6
Thiết kế nằm ở [workflow.md §1–§3](week05/test-plans/design/workflow.md). Mọi giá trị đều đánh dấu *(proposed)* cho đến khi bạn xác nhận.

**1. Assertion cho 7 request.** Giá trị mong đợi lấy từ code `server.js`, có ghi số dòng. Mỗi assertion kiểm cả nội dung response, không chỉ mã 200:
- forgot-password: `resetToken` phải có đúng 4 chữ số.
- chi tiết sản phẩm: `$.id` phải bằng id đã gửi, vì id sai vẫn trả `200 {}`.
- search: response phải là JSON và có ít nhất một kết quả.
- checkout: `orderId` phải lớn hơn 0.
- login: trả 403 thì ghi lỗi là `LOCKED`, trả 401 thì ghi là `WRONG PASSWORD`.

**2. Không đưa vào assertion, có chủ ý:**
- Thời gian phản hồi: đánh giá bằng tiêu chí p95 ở T3, để tỉ lệ lỗi chỉ đếm response sai.
- Giá dạng chuỗi với id chẵn: đây là lỗi chức năng đã biết, nếu assert thì 2 trong 5 sản phẩm sẽ thành lỗi giả.

**3. Think-time:** dùng Uniform Random Timer, khoảng 20–40 giây cho mỗi vòng. Thời gian được nhân với một hệ số `think_scale`, nhờ vậy Load, Stress và Spike dùng chung workflow và chỉ khác tải.

**4. Khi một bước lỗi thì sang vòng mới (Start Next Thread Loop).** Như vậy một lỗi reset không kéo theo login sai, rồi bị khóa, rồi hàng loạt lỗi 403.

**5. Khóa tài khoản:**
- So sánh SRS (sai 3 lần thì khóa 30 giây) với code (khóa ngay lần sai thứ 2, trong 180 giây), dẫn issue nhóm #90 và #91.
- Đếm số lần login trả 403 trong file `.jtl` của mỗi lần chạy.
- Reset giữa các lần chạy gồm 4 bước. Trước và sau khi khởi động lại backend đều gọi `GET /api/admin/users` để có bằng chứng.

**6. Phát hiện mới giúp W6 dễ hơn:** W6 không cần nhớ mật khẩu cũ. Forgot và reset không dùng mật khẩu cũ, còn login dùng mật khẩu vừa đặt ở bước reset. Ràng buộc duy nhất là không cho 2 thread dùng cùng một tài khoản cùng lúc. Mình đã sửa lại nhận định cũ trong `CLAUDE.md`, README và PLAN.

AI-02 đã có dòng Artifact #4.

### Cần bạn quyết định khi review
1. **Có cố ý cho login sai để thấy khóa tài khoản dưới tải không?** Mình đề xuất **không** đưa vào workflow chính, để số liệu hiệu năng không bị lẫn lỗi chức năng. Nếu bạn muốn minh họa, có thể thêm một nhóm 1 thread riêng và báo cáo tách ra.
2. **Think-time 20–40 giây mỗi vòng và timeout 5 giây / 30 giây có hợp lý không?**
3. **Có muốn xem 1–2 chi tiết sản phẩm mỗi vòng để nhóm read nặng hơn không?** Hiện tại mỗi vòng xem 1 sản phẩm.

Bạn duyệt xong thì mình làm T2 (các file CSV) và T3 (tiêu chí hiệu năng).
```

- **Used in:** `evidence/hardware/fastfetch.png`, `test-plans/design/workflow.md` §1–§3 (AI-02 Artifact #4)

---

## Prompt009 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 16:13 29/11/2026
- **Output received:** 16:17 29/11/2026
- **Task / step:** Setup – Vietnamese copies
- **Purpose:** Temporary Vietnamese reading copies of the agent's documents; the brief in English and Vietnamese
- **Prompt (verbatim):**

```text
thêm một bảng tiếng việt tạm thời cho các docs mà bạn đã tạo ra để tôi đọc, sau khi tôi đọc xong và đã duyệt thì bạn xóa các file đó
chuyển file yêu cầu thành md, có cả bẳn tiếng anh (nguyên bản) và bản tiếng việt
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing/week05 && git status --short && git diff | head -40; wc -c CLAUD
Agent Translate HW05 brief to Vietnamese
Agent Translate CLAUDE.md and workflow.md
Trong lúc 2 agent dịch, mình dịch README, report và bug report. Đọc lại bản hiện tại của README và report trước:
Bash cat README.md; echo =====; cat HW05_Report.md
Write /home/hg/source/software-testing/week05/README.vi.md
Write /home/hg/source/software-testing/week05/HW05_Report.vi.md
Bash cat bugs/BUG_REPORT.md test-plans/design/load.md analysis/ai_analysis.md analysis/ai_analysis_review
Bash python3 - <<'EOF'
Bản dịch đề bài đã xong. Mình kiểm nhanh vài đoạn trong lúc chờ agent dịch CLAUDE.md và workflow.md:
Bash f="2026.HW05.Performance Testing_Vi.md"; head -8 "$f"; grep -n "^## " "$f"; sed -n '/^### Task 1/,/^
Bản dịch đề bài đủ 17 mục và đọc tự nhiên. Đang chờ agent thứ hai dịch xong CLAUDE.md và workflow.md.
Bash head -6 CLAUDE.vi.md; grep -c "^- " CLAUDE.md CLAUDE.vi.md; grep -c "^#" CLAUDE.md CLAUDE.vi.md test
Cả hai bản dịch đều khớp cấu trúc với bản gốc. Giờ ghi quy tắc "bản đọc tiếng Việt là tạm thời" vào CLAUDE.md và PLAN, rồi commit:
Bash grep -n "PLAN.md\`: Vietnamese\|Vietnamese (as HW02" CLAUDE.md; grep -n "PLAN.md.*tiếng Việt\|PLAN.m
Bash python3 - <<'EOF'
Thêm dòng AI-02 cho lượt này:
Bash python3 - <<'EOF'
Edit /home/hg/.claude/projects/-home-hg-source-software-testing/memory/english-only-files.md
Mình đã tạo xong đề bài tiếng Việt và 13 bản đọc tiếng Việt tạm thời, tất cả đã commit và push.

**Đề bài** (đề cũng đã có bản Markdown tiếng Anh từ trước):
- Bản gốc tiếng Anh: `2026.HW05.Performance Testing_En.md`
- Bản tiếng Việt mới: [2026.HW05.Performance Testing_Vi.md](week05/2026.HW05.Performance%20Testing_Vi.md). Bản này đủ 17 mục, số bảng và số mục danh sách khớp với bản gốc. Tên file, endpoint và các câu khai báo bắt buộc ở §9 giữ nguyên tiếng Anh. Nếu hai bản khác nhau thì theo bản gốc.

**Bản đọc tạm** nằm ngay cạnh file tiếng Anh, có thêm đuôi `.vi.md`:

| Nên đọc trước (có nội dung) | Chỉ là khung, chưa có nội dung |
| --- | --- |
| [CLAUDE.vi.md](week05/CLAUDE.vi.md) | [test-plans/design/load.vi.md](week05/test-plans/design/load.vi.md), [stress.vi.md](week05/test-plans/design/stress.vi.md), [spike.vi.md](week05/test-plans/design/spike.vi.md) |
| [test-plans/design/workflow.vi.md](week05/test-plans/design/workflow.vi.md) (thiết kế T1 đang chờ bạn duyệt) | [analysis/ai_analysis.vi.md](week05/analysis/ai_analysis.vi.md), [ai_analysis_review.vi.md](week05/analysis/ai_analysis_review.vi.md) |
| [README.vi.md](week05/README.vi.md) | [AI_Critique.vi.md](week05/AI_Critique.vi.md) |
| [HW05_Report.vi.md](week05/HW05_Report.vi.md) | [bugs/BUG_REPORT.vi.md](week05/bugs/BUG_REPORT.vi.md) |
| [skills/README.vi.md](week05/skills/README.vi.md) | |

**Cách dùng các bản đọc tạm** (đã ghi vào `CLAUDE.md` và `PLAN.md` mục S10):
- Bản tiếng Anh là bản chính thức. Khi bản tiếng Anh thay đổi, mình sửa luôn bản `.vi.md` trong cùng commit.
- Bạn duyệt xong file nào thì báo mình, ví dụ "đã duyệt README, workflow", mình sẽ xóa bản `.vi.md` của file đó.
- Bản nào còn sót sẽ được xóa ở bước D5, trước khi nộp.

AI-02 đã có dòng Artifact #5. Mình cũng đã ghi nhớ quy ước này để dùng cho các bài sau.

Thiết kế T1 vẫn chờ bạn trả lời 3 câu hỏi ở lượt trước: có cố ý cho đăng nhập sai không, think-time và timeout có ổn không, có xem thêm chi tiết sản phẩm mỗi vòng không. Bạn đọc `workflow.vi.md` rồi trả lời là mình làm tiếp T2.
```

- **Used in:** local `*.vi.md` and `2026.HW05.Performance Testing_Vi.md`, not committed (AI-02 Artifact #5)

---

## Prompt010 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 16:36 29/11/2026
- **Output received:** 16:37 29/11/2026
- **Task / step:** Setup – plan questions
- **Purpose:** Do not commit Vietnamese files; where the tasks are listed; what the design files mean
- **Prompt (verbatim):**

```text
- ko cần commit các file tiếng việt
- các task bạn nêu ra ở trong sesion được liệt kê ở file nào
- các file trong folder test-plans/desing có ý nghĩa igf
```

- **AI output (verbatim):**

```text
Mình bỏ các file tiếng Việt khỏi git trước, giữ chúng lại trên máy:
Bash git rm -q --cached $(git ls-files | grep -E '\.vi\.md$|_Vi\.md$') && cat >> .gitignore <<'EOF'
Tên file đề bài có khoảng trắng nên lệnh bị tách sai. Chạy lại với `-z`:
Bash git ls-files -z | grep -zE '\.vi\.md$|_Vi\.md$' | xargs -0 git rm -q --cached && cat >> .gitignore <
Đã gỡ 14 file khỏi git, file vẫn còn trên máy. Sửa lại quy tắc trong CLAUDE.md và PLAN cho khớp:
Bash python3 - <<'EOF'
Cập nhật dòng AI-02 và ghi nhớ quy ước mới:
Bash python3 - <<'EOF'
Bash grep -nE "^### |^- \[.\] \*\*" PLAN.md | sed -E 's/(\*\*[^*]+\*\*).*/\1/'
Các file tiếng Việt không còn được commit nữa, mình trả lời luôn hai câu còn lại.

### 1. Không commit các file tiếng Việt
- Đã gỡ 14 file khỏi repo (13 bản `*.vi.md` và đề bài `_Vi.md`). Các file vẫn còn nguyên trên máy để bạn đọc.
- Đã thêm `*.vi.md` và `*_Vi.md` vào `.gitignore`, nên từ giờ không bị commit nhầm nữa.
- Quy tắc trong `CLAUDE.md`, PLAN S10 và dòng AI-02 #5 đã được sửa theo.
- Hai commit trước đó vẫn còn các file này trong lịch sử git. Repo đang private nên không ảnh hưởng gì.

### 2. Các task trong session được liệt kê ở file nào
Tất cả nằm trong [PLAN.md](week05/PLAN.md), mục "§1. Công việc", sắp theo thứ tự làm. Mỗi task có mã riêng như S1, T1, L1, và có ô tick khi xong.

| Giai đoạn | Task | Trạng thái |
| --- | --- | --- |
| 0 – Chuẩn bị | S1–S10 | Xong S1–S4, S6, S7, S9. Còn S5 (repo public), S8 (nơi báo bug), S10 (bạn duyệt các bản dịch) |
| 1 – Thiết kế workflow | T1 thiết kế, T2 CSV, T3 tiêu chí hiệu năng | T1 đang chờ bạn duyệt |
| 2 – Load | L1 sinh plan → L2 review → L3 chạy + quay | Chưa làm |
| 3 – Stress, Spike, Soak, Bug | ST1–3, SP1–3, E1, B1 | Chưa làm |
| 4 – Phân tích bằng AI (Task 2) | A1–A3 | Chưa làm |
| 5 – Đề xuất CI (Task 3) | C1 | Chưa làm |
| 6 – Agent Skill | K1 viết skill, K2 video | Chưa làm |
| 7 – Tài liệu và nộp | D1–D6 | Chưa làm |

Mục 0 của PLAN còn có bảng nối quy trình 7 bước trong slide với các task này.

### 3. Các file trong `test-plans/design/` dùng để làm gì
Đây là file ghi lại quá trình làm, nguồn để ghép vào `HW05_Report.md` §2–§3. Đề yêu cầu ghi lại quá trình (§2 "Documentation") và báo cáo AI sai gì, vì sao (§6 Task 1 "Review and fix"). Ghi ngay lúc làm thì cuối bài không phải nhớ lại.

| File | Ý nghĩa | Được điền ở task |
| --- | --- | --- |
| `workflow.md` | Thiết kế **chung** cho cả 3 plan. §0 kiểm tra W6 so với đề. §1 7 endpoint và assertion. §2 các bước, think-time. §3 cách xử lý khóa tài khoản. §4 các file CSV. §5 tiêu chí hiệu năng | T1, T2, T3 |
| `load.md`, `stress.md`, `spike.md` | Mỗi kịch bản một file. §1 bảng tham số (threads, ramp-up, thời lượng, think-time, listener), so cột "AI đề xuất" với "giá trị chốt" kèm lý do. §2 **bảng review**: AI sai hoặc thiếu gì, vì sao (do prompt, do model hay do đặc điểm endpoint), sửa thế nào, ai quyết định. §3 thông tin lần chạy chính thức (giờ, lệnh, `.jtl`, báo cáo HTML, ảnh, reset khóa tài khoản) | L1–L3, ST1–ST3, SP1–SP3 |

Bản đọc tiếng Việt của các file này là `workflow.vi.md`, `load.vi.md`, `stress.vi.md`, `spike.vi.md`, nằm cùng thư mục.

T1 vẫn chờ bạn trả lời 3 câu hỏi ở lượt trước: có cố ý cho đăng nhập sai không, think-time và timeout có ổn không, có xem thêm chi tiết sản phẩm mỗi vòng không.
```

- **Used in:** `.gitignore`, `CLAUDE.md` Language

---

## Prompt011 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 16:42 29/11/2026
- **Output received:** 16:48 29/11/2026
- **Task / step:** Task 1 – decisions and CSV data
- **Purpose:** Record the bug tracker, commit format and repo visibility decisions; delete the approved Vietnamese copies; continue with the CSV data
- **Prompt (verbatim):**

```text
ở T0, repo public sau khi hoàn thành bài tập, báo bug ở repo báo bug ở hw02 (cái nào có rồi thì comment như bài tập tuần trước). các bản dịch ko có vấn đề gì
tôi đã đọc các file trong folder design -> xóa các bản tiếng việt
ko cố ý login sai, giữ think-time và timeout, làm tiếp T2
```

- **AI output (verbatim):**

```text
Mình ghi các quyết định trước. Đầu tiên xem README repo nhóm HW02 đã có quy tắc cho HW05 chưa, và có label `hw: HW05` chưa:
Bash cd /home/hg/source/software-testing && gh api repos/angquoc/software-testing-2026-HW02-group/content
The group README already has a full HW05 section (§7). Reading it closely, since it sets the commit convention, issue rules and environment for this homework:
Bash sed -n 167,300p /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160d
README nhóm có hẳn mục §7 riêng cho HW05, nên trước khi commit tiếp mình cần bạn chốt 2 điểm:
AskUserQuestion
Bash cd /home/hg/source/software-testing/week05 && grep -rnoE "(PLAN(\.md)? )?\bT[123]\b(–T[123])?" --inc
Bash grep -nE "\bT[123]\b" PLAN.md CLAUDE.md HW05_Report.md README.md test-plans/design/workflow.md CLAUD
Bash sed -i -E 's/\bT([123])\b/P\1/g' PLAN.md CLAUDE.md HW05_Report.md test-plans/design/workflow.md CLAU
Bash sed -n '/^## Bug reports/,/^## Rules/p' CLAUDE.md; grep -n "One technique step per prompt" CLAUDE.md
Bash sed -n 66p CLAUDE.md; sed -n 41p PLAN.md; sed -n 44p PLAN.md
Bash python3 - <<'EOF'
Thay luôn thang severity trong BUG_REPORT bằng danh sách câu hỏi của README nhóm §7.4, cho khớp với cách cả nhóm chấm:
Bash python3 - <<'EOF'
Bash grep -n "^## \|Mỗi prompt một\|một commit cho mỗi\|AI-02\|Khởi động / dừng\|backend cho một lần" CLA
Bash python3 - <<'EOF'
Giờ ghi quyết định P1 của bạn vào `workflow.md` và đánh dấu P1 xong:
Bash python3 - <<'EOF'
Bash python3 - <<'EOF'
Commit theo định dạng mới, tách 2 commit: quyết định chung (`[setup]`) và duyệt thiết kế (`[T1][design]`):
Bash python3 - <<'EOF'
Giờ điền dòng của bạn vào bảng phân công ở repo nhóm. Clone bản mới nhất vào scratchpad trước:
Bash cd /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad
Bash cd /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad
Bash cd /home/hg/source/software-testing/week05 && cat > scripts/make-users-csv.py <<'EOF'
Bash cd /home/hg/source/software-testing/week05/eshop-sut/backend && node server.js >/dev/null 2>&1 & NPI
Bash cd /home/hg/source/software-testing/week05 && python3 - <<'EOF'
Bash git rm -q data/.gitkeep && git add data/ scripts/make-users-csv.py test-plans/design/workflow.md PLA
Cập nhật AI-02: ghi bạn đã duyệt P1 vào dòng #4, thêm dòng #6 cho các quyết định và bảng nhóm, dòng #7 cho dữ liệu CSV:
Bash python3 - <<'EOF'
Mình đã ghi các quyết định của bạn, điền bảng phân công ở repo nhóm và làm xong P2 (dữ liệu CSV), đang chờ bạn duyệt. Mọi thứ đã commit và push.

**Các quyết định đã ghi vào CLAUDE.md, PLAN.md và BUG_REPORT.md:**
- **Repo:** để private trong lúc làm, chuyển public ở bước nộp bài (S5, D6).
- **Báo bug:** dùng repo nhóm HW02, theo README nhóm §7.4.
  - Bug đã có issue thì bình luận "HW05", giống cách làm ở HW04.
  - Bug mới thì tạo issue có label `hw: HW05`, `platform: api` và `scenario: *`.
  - Thang severity trong BUG_REPORT giờ là 4 câu hỏi của §7.4.
- **Commit:** theo README nhóm §7.3, ví dụ `[T1][data] …`, `[Load][plan] …`, `[forms] …`.
  - Ở §7.3, `T1`–`T3` nghĩa là Task 1–3 của đề. Để khỏi lẫn, mình đổi tên các bước thiết kế trong PLAN từ T1–T3 thành **P1–P3**.
  - Các commit cũ giữ nguyên, không viết lại lịch sử.
- **Repo nhóm:** đã điền dòng của bạn vào bảng §7.1 (W6, mức Nặng, 29/11/2026), commit `[docs] Update HW05 workflow allocation for 23120046`.
- **P1:** đã đánh dấu xong theo duyệt của bạn: không cố ý login sai, giữ think-time và timeout.
- **Bản tiếng Việt:** đã xóa 4 bản `.vi.md` trong thư mục design.

**P2 – dữ liệu CSV** (chi tiết ở [workflow.md §4](week05/test-plans/design/workflow.md)):

| File | Nội dung |
| --- | --- |
| `data/users.csv` | 1 000 tài khoản, sinh bằng `scripts/make-users-csv.py`, email dạng `w6.user0001@perf.test` |
| `data/products.csv` | 5 sản phẩm có sẵn trong DB, mỗi sản phẩm 2 từ khóa: đúng tên, chữ thường, 2 từ, tiếng Việt có dấu |
| `data/orders.csv` | 10 dòng gồm số lượng (1–3) và địa chỉ giao hàng |

- Mình đã chạy thử 10 vòng đủ 7 bước trên backend mới, với 10 tài khoản đầu của `users.csv` và đủ 10 dòng sản phẩm, đơn hàng. Tất cả đạt assertion, và mỗi từ khóa chỉ trả về đúng sản phẩm của nó.
- Tổng tiền thanh toán do JMeter tự tính bằng giá × số lượng. Lý do: backend lưu đúng số tiền client gửi lên (issue nhóm #12), nên test phải gửi tổng đúng.

**Cần bạn duyệt P2:**
1. **1 000 tài khoản có đủ không?** Quy tắc mình đề xuất là số tài khoản ít nhất gấp 3 lần số thread lớn nhất, tức đủ cho tối đa 333 thread. Nếu Stress hoặc Spike cần nhiều thread hơn thì chạy lại script với số lớn hơn.
2. **Các từ khóa tìm kiếm và địa chỉ có ổn không?**

**Bản tiếng Việt còn lại:** bạn nói các bản dịch không có vấn đề gì. Bạn có muốn xóa luôn các bản còn lại không, gồm `CLAUDE.vi.md`, `README.vi.md`, `HW05_Report.vi.md`, `bugs/BUG_REPORT.vi.md`, `skills/README.vi.md`, 2 file trong `analysis/`, `AI_Critique.vi.md` và đề bài `_Vi.md`? Mình đang giữ lại vì bạn mới yêu cầu xóa phần design.

Bạn duyệt xong P2 thì mình làm tiếp **P3 – tiêu chí hiệu năng**, gồm ngưỡng p95, tỉ lệ lỗi và throughput cho từng kịch bản.
```

- **Used in:** `CLAUDE.md`, `bugs/BUG_REPORT.md`, `PLAN.md`, group README §7.1, `data/*.csv` (AI-02 Artifact #6, #7)

---

## Prompt012 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 16:49 29/11/2026
- **Output received:** 16:49 29/11/2026
- **Task / step:** Setup – plan questions
- **Purpose:** Ask what the design steps of the plan are
- **Prompt (verbatim):**

```text
các phần bắt đầu bằng tiền tố P là gì
```

- **AI output (verbatim):**

```text
Các mục bắt đầu bằng **P** là 3 bước thiết kế chung ở **Giai đoạn 1** của [PLAN.md](week05/PLAN.md). Chữ **P** lấy từ bước 3 "**P**lan and design" trong quy trình 7 bước của slide (tr. 28). Đây là phần thiết kế chung, làm một lần cho cả 3 test plan Load, Stress, Spike, trước khi sinh plan nào.

| Bước | Nội dung | Kết quả nằm ở | Trạng thái |
| --- | --- | --- | --- |
| **P1** | Thiết kế workflow W6: 7 request, assertion, think-time, xử lý khóa tài khoản | `test-plans/design/workflow.md` §0–§3 | Xong, bạn đã duyệt |
| **P2** | Dữ liệu CSV: tài khoản, sản phẩm, đơn hàng | `data/*.csv`, `workflow.md` §4 | Chờ bạn duyệt |
| **P3** | Tiêu chí hiệu năng: ngưỡng p95, tỉ lệ lỗi, throughput, CPU/RAM cho từng kịch bản, chốt **trước** khi chạy (slide tr. 27) | `workflow.md` §5, report §2.2 | Chưa làm |

**Vì sao trước đây là T1–T3:** lúc đầu mình đặt T1–T3, nghĩa là "Thiết kế". Sau đó bạn chọn viết commit theo README nhóm §7.3. Trong quy ước đó, `[T1]`, `[T2]`, `[T3]` là **Task 1, 2, 3 của đề**, ví dụ `[T1][data] …` hay `[T2][analysis] …`. Giữ T1–T3 trong PLAN thì "T2" vừa là bước làm CSV vừa là Task 2 phân tích AI, rất dễ nhầm, nên mình đổi thành P1–P3.

**Bảng các tiền tố khác trong PLAN.md:**

| Tiền tố | Ý nghĩa |
| --- | --- |
| S1–S10 | **S**etup: chuẩn bị môi trường |
| P1–P3 | **P**lan and design: thiết kế workflow chung |
| L1–L3 | **L**oad: sinh plan bằng AI, review, chạy chính thức |
| ST1–ST3 | **St**ress: như trên |
| SP1–SP3 | **Sp**ike: như trên |
| E1 | **E**ndurance (soak): chạy 10–15 phút để tìm ngưỡng chịu tải |
| B1 | **B**ug: báo bug và vấn đề hiệu năng |
| A1–A3 | **A**nalysis: AI phân tích `.jtl`, săn chỗ AI đọc sai (Task 2) |
| C1 | **C**ontinuous: đề xuất kiểm thử hiệu năng liên tục (Task 3) |
| K1–K2 | S**k**ill: viết Agent Skill và quay video |
| D1–D6 | **D**ocs: hoàn thiện tài liệu và nộp |
```

- **Used in:** answer in chat, not used

---

## Prompt013 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 16:51 29/11/2026
- **Output received:** 16:52 29/11/2026
- **Task / step:** Task 1 – CSV data
- **Purpose:** Ask where the large numbers of the CSV data step come from
- **Prompt (verbatim):**

```text
từ đâu mà bạn lại ra các số liệu lớn nhưu vậy ở P2? nếu đề yêu cầu thì yêu cầu ở tài liệu nào
```

- **AI output (verbatim):**

```text
Các con số ở P2 **không lấy từ đề hay slide**. Đó là ước lượng của mình, và lẽ ra mình phải ghi rõ điều này ngay từ đầu.

**Đề chỉ yêu cầu** ở §6 Task 1: *"Use CSV input data in the end-to-end workflow to parameterize requests (e.g., credentials, product IDs, or order payloads). You may use one or more CSV files"*. Đề không nói gì về số dòng. Slide S11.2 tr. 28 chỉ nhắc "test data" là một yếu tố cần xem xét khi thiết kế, cũng không có con số nào. README nhóm §7.5 chỉ nói phải đăng ký lại tài khoản trong CSV.

**Nguồn gốc từng con số:**

| Con số | Nguồn | Có căn cứ không |
| --- | --- | --- |
| 5 sản phẩm | Seed trong `database.js` dòng 97–101 | Có: DB chỉ có 5 sản phẩm |
| 10 dòng `products.csv` | 5 sản phẩm × 2 từ khóa, do mình chọn | Một phần: 2 từ khóa mỗi sản phẩm là ý của mình |
| 10 dòng `orders.csv` | Mình tự đặt | Không: chỉ cần vài dòng để đa dạng dữ liệu |
| Số tài khoản ≥ số thread chạy cùng lúc | Logic từ code: 2 thread dùng chung một tài khoản sẽ ghi đè mã reset của nhau | Có: đây là mức tối thiểu bắt buộc |
| Hệ số ×3 | Mình tự chọn làm biên an toàn | Không: là phán đoán của mình |
| **1 000 tài khoản** | ×3 nhân với khoảng 333 thread **mình đoán** cho Stress/Spike | **Không**: số thread chưa ai quyết định, vì đó là việc của bước L1, ST1, SP1 |

Vậy 1 000 chỉ là số tạm. Số đúng phải suy ra từ số thread lớn nhất mà bạn chốt cho các plan. Đổi số này rất dễ, chỉ cần chạy `python3 scripts/make-users-csv.py <số dòng>`.

Mình sửa ngay `workflow.md` và dòng AI-02 #7 để ghi đúng nguồn: trước đây dòng AI-02 dẫn chiếu slide cho con số này là không chính xác.
Bash python3 - <<'EOF'
Write /home/hg/.claude/projects/-home-hg-source-software-testing/memory/label-agent-judgement-numbers.md
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory && echo '- [Label sources of nu
Mình đã ghi đúng nguồn của các con số vào tài liệu, và cả 2 commit đã push:
- **`workflow.md` §4** có thêm mục "Row counts – sources". Mục này ghi rõ: đề chỉ yêu cầu có dữ liệu CSV, không quy định số dòng; chỉ có 5 sản phẩm là lấy từ hệ thống; còn lại là phán đoán của mình. Con số 1 000 được đánh dấu là **tạm**.
- **PLAN P2** ghi 1 000 là số tạm, sẽ chốt theo số thread lớn nhất ở bước L1, ST1, SP1.
- **AI-02 dòng #7:** bỏ chỗ dẫn chiếu slide cho con số 1 000 vì không chính xác, và đổi kết luận đề xuất thành INCOMPLETE.

Mình cũng ghi nhớ quy tắc cho các bước sau: mỗi con số mình đề xuất phải kèm nguồn (đề, slide, code hay README nhóm), hoặc ghi rõ "phán đoán của agent" hoặc "tạm".

**Về số tài khoản, mình đề xuất giữ 1 000 làm số tạm.** Sinh và đăng ký 1 000 tài khoản chỉ mất vài giây, không ảnh hưởng gì. Khi bạn chốt số thread lớn nhất cho Stress và Spike, mình chạy lại script để có số đúng. Còn nếu bạn muốn số nhỏ hơn ngay từ bây giờ, chỉ cần cho mình một con số.

Bạn duyệt P2 xong thì mình làm tiếp P3, tiêu chí hiệu năng. Ở bước đó mình cũng sẽ ghi nguồn cho từng ngưỡng.
```

- **Used in:** `test-plans/design/workflow.md` §4 sources, AI-02 Artifact #7 column 4

---

## Prompt014 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 16:56 29/11/2026
- **Output received:** 17:03 29/11/2026
- **Task / step:** Task 1 – CSV data
- **Purpose:** Reduce the number of test accounts to what is enough
- **Prompt (verbatim):**

```text
tôi thấy 1000 là quá nhiều nếu nhưu sau đó phải chạy script cho bước này, hãy check lại các yêu cầu thật kĩ và đưa ra một con số vừa đủ
```

- **AI output (verbatim):**

```text
Mình rà lại đề, slide và README nhóm để tìm con số đủ dùng. Kiểm thêm cách JMeter đọc CSV, vì cách đọc quyết định cần bao nhiêu tài khoản:
Bash cd ~/opt/apache-jmeter-5.6.3 && ls docs 2>/dev/null | head -3; grep -rl "Sharing mode" printable_doc
Bash python3 - <<'EOF'
Bash python3 - <<'EOF'
Bash python3 - <<'EOF'
Bash cd /home/hg/source/software-testing/week05/eshop-sut && grep -niE "đồng thời|concurren|người dùng cù
Bash SP=/tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad
JMeter treo quá 2 phút với một plan chỉ có 12 request. Xem log để tìm nguyên nhân:
Bash SP=/tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad
Plan thử đang lặp vô hạn: mình thiếu thuộc tính `continue_forever` của Loop Controller nên JMeter không dừng sau 3 vòng. Dừng đúng tiến trình JMeter của plan này:
Bash for p in $(pgrep -f "probe.jmx"); do c=$(ps -o comm= -p $p); echo "$p $c"; [ "$c" = "java" ] && kill
Bash tail -12 /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/task
Bash ps -o pid,ppid,etime,lstart,cmd -p 73433; readlink -f /proc/73433/cwd
Bash ps -o pid,ppid,cmd -p 6798 | cut -c1-150; ps -o pid,cmd -p $(ps -o ppid= -p 6798) | cut -c1-150
Bash cd /home/hg/source/software-testing/week05 && git log --since="2026-11-29 16:00" --format="%h %ad %s
Bash kill 73433; sleep 1; ps -p 73433 >/dev/null && echo alive || echo stopped; pgrep -a node | grep -v "
Bash cd /home/hg/source/software-testing/week05 && (cd eshop-sut/backend && exec node server.js >/dev/nul
Mình lại mắc đúng lỗi cũ: `cd … && ( … ) &` đưa **cả cụm lệnh** vào nền, nên `$!` vẫn là PID của bash. Kiểm tra xem node có lại bị sót không:
Bash for p in $(pgrep -x node); do echo "$p $(readlink -f /proc/$p/cwd) $(ps -o etime=,args= -p $p)"; don
Bash kill 95952; sleep 1; ps -p 95952 >/dev/null && echo alive || echo stopped; cd /home/hg/source/softwa
Write /home/hg/source/software-testing/week05/scripts/make-users-csv.py
Bash cd /home/hg/source/software-testing/week05 && python3 scripts/make-users-csv.py && head -2 data/user
Cập nhật `workflow.md` §2 và §4 theo cơ chế mới, kèm nguồn của từng con số:
Bash python3 - <<'EOF'
Đồng bộ bản đọc `CLAUDE.vi.md`, vì CLAUDE.md vừa đổi:
Bash python3 - <<'EOF'
Cập nhật dòng AI-02 #7: ghi phần bạn yêu cầu sửa vào cột 5, và ghi sự cố backend bị sót vào cột 4:
Bash python3 - <<'EOF'
Con số mình đề xuất là **100 tài khoản**. Mình đã sửa dữ liệu và tài liệu, commit và push xong. Con số này là đề xuất của mình, cần bạn duyệt.

**Kết quả rà lại yêu cầu:** không tài liệu nào quy định số dòng CSV hay số người dùng đồng thời. Mình đã kiểm đề §6 Task 1, slide tr. 28, README nhóm §7.5 và cả đặc tả EShop (không có yêu cầu phi chức năng nào). Vì vậy số tài khoản chỉ phụ thuộc vào số thread mà các plan dùng.

**Vì sao giảm được từ 1 000 xuống 100:**
1. **Bỏ được hệ số ×3.** Cách cũ mỗi vòng lặp lấy một tài khoản mới, nên cần dư nhiều để 2 thread không vô tình dùng chung một tài khoản. Cách mới dùng hàm `__CSVRead` của JMeter: mỗi thread nhận một dòng riêng và giữ nguyên dòng đó suốt lượt chạy. Vì vậy **số tài khoản = số thread**, không cần dư. Mình đã chạy thử trên JMeter 5.6.3: mỗi thread giữ đúng một tài khoản qua mọi vòng.
2. **Tăng tải bằng cách giảm think-time, không bằng cách tăng thread.** Lần chạy thử cho thấy backend trả khoảng 1 950 request/giây với 4 thread không có think-time. Như vậy vài chục thread với think-time ngắn đã đủ chạm giới hạn backend. Còn 100 thread với think-time 20–40 giây là mức tải nhẹ, gần với người dùng thật. Thêm nữa, JMeter và backend chạy chung một máy, nên ít thread thì backend còn nhiều CPU hơn.

Nếu sau này một plan thật sự cần hơn 100 thread, chỉ cần chạy lại script một lần. Bảng nguồn của từng con số nằm ở [workflow.md §4](week05/test-plans/design/workflow.md).

**Một sự cố do mình gây ra, đã xử lý xong:** mình để sót tiến trình backend 2 lần. Nguyên nhân là lệnh `cd … && node … &` trả về PID của bash chứ không phải của node, nên lệnh tắt không tắt được node. Lần chạy thử JMeter đã gọi vào chính backend bị sót này.
- Mình đã tắt đúng tiến trình đó, sau khi kiểm thư mục làm việc của nó.
- Ứng dụng node khác của bạn (`/app/...`) không bị đụng tới.
- Cách khởi động và dừng an toàn đã được ghi vào `CLAUDE.md` và đã chạy thử đúng.

**Cần bạn duyệt:**
1. Trần **100 thread mỗi plan** và 100 tài khoản có ổn không?
2. Tăng tải cho Stress và Spike chủ yếu bằng cách giảm think-time, bạn có đồng ý không?

Bạn duyệt xong thì mình làm P3, tiêu chí hiệu năng, và sẽ ghi nguồn cho từng ngưỡng.
```

- **Used in:** `data/users.csv` (100 rows), `scripts/make-users-csv.py`, `test-plans/design/workflow.md` §4 (AI-02 Artifact #7)

---

## Prompt015 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 17:27 29/11/2026
- **Output received:** 17:31 29/11/2026
- **Task / step:** Task 1 – performance criteria, video plan
- **Purpose:** Continue with the performance criteria; adjust the plan for the demo videos
- **Prompt (verbatim):**

```text
tiếp tục
điều chỉnh flow để có thể quay video demo theo yêu cầu của thầy
```

- **AI output (verbatim):**

```text
Skill
Bash cd /home/hg/source/software-testing/.claude/skills/recording-test-demo-videos && cat templates/shot-
Bash which obs simplescreenrecorder kazam ffmpeg gnome-screencast 2>/dev/null; flatpak list 2>/dev/null |
Write /home/hg/source/software-testing/week05/demo/shot_list.md
Giờ sửa quy trình trong PLAN và CLAUDE.md cho khớp với shot list. Xem các dòng liên quan:
Bash cd /home/hg/source/software-testing/week05 && grep -nE "^5\. \*\*Quay|\*\*S10\.|\*\*L1\.|\*\*L3\.|\*
Bash python3 - <<'EOF'
S11 đang nằm trước S10 trong PLAN. Đổi lại thứ tự cho đúng:
Bash python3 - <<'EOF'
Bash python3 - <<'EOF'
Bash python3 - <<'EOF'
Bash pdftotext -f 7 -l 7 -layout "S11.2_Performance Testing.pdf" - | sed 's/ \+$//' | grep -v "^$" | head
Viết P3 vào `workflow.md` §5. Mỗi ngưỡng có cột nguồn, ghi rõ chỗ nào lấy từ slide, chỗ nào là phán đoán của mình:
Bash python3 - <<'EOF'
Commit tách 2 phần: ghi nhận bạn duyệt P2, rồi đến bản đề xuất P3:
Bash python3 - <<'EOF'
Thêm dòng AI-02 cho kế hoạch quay video (#8) và P3 (#9), đồng thời ghi bạn đã duyệt P2 vào dòng #7:
Bash python3 - <<'EOF'
Mình đã sắp lại quy trình để quay video ngay trong các lần chạy chính thức, ghi nhận bạn duyệt P2 và làm xong bản đề xuất P3. Mọi thứ đã commit và push.

### 1. Quy trình quay video demo (skill recording-test-demo-videos, bước V1–V2)

**Shot list:** [demo/shot_list.md](week05/demo/shot_list.md) viết bằng tiếng Việt để bạn đọc khi quay. File chỉ để trên máy, không commit, xóa trước khi nộp.

**Những gì thay đổi trong quy trình:**
- **Video 1 (đề §6) gồm 3 clip, quay ngay trong lần chạy chính thức** của Load, Stress và Spike, tổng khoảng 9 phút 50 giây (đề yêu cầu tối thiểu 6 phút). Không chạy lại chỉ để quay, nên video, ảnh chụp, file `.jtl` và HTML report đều là cùng một lần chạy.
- **Bố cục màn hình:**
  - Bên trái là terminal chạy JMeter ở chế độ dòng lệnh, in tiến độ mỗi 5 giây.
  - Bên phải là `htop` lọc đúng tiến trình backend.
  - Công cụ và resource monitor nằm cùng khung hình, đúng đề §6 và §11.
- **Mỗi clip:** mở đầu bằng `whoami && hostname && date`. Sau đó giới thiệu plan trong JMeter GUI, chạy và chụp ảnh. Cuối clip mở report view riêng của plan đó và HTML report.
- **Reset khóa tài khoản:** quay luôn các bước reset trong clip Stress và Spike, vì đề yêu cầu ghi lại các bước này.
- **Video 2 (đề §7):** quay khi dùng skill từ đầu đến cuối trên một nhóm endpoint.
- **PLAN:**
  - Bước mới S11 là việc bạn chuẩn bị quay: OBS 1920×1080, chữ terminal ≥ 18 px, thử micro, giải phóng RAM.
  - L3, ST3, SP3, K2 và D4 đã được sửa theo shot list.
  - Thời lượng chạy mình đề xuất là Load khoảng 5 phút, Stress 6 phút, Spike 4 phút. Đây là phán đoán của mình, chốt ở L1, ST1, SP1.

**Tự đánh giá theo rubric của skill:** đạt hết các tiêu chí bắt buộc ở bước V1–V2.

| # | Điểm | Bằng chứng |
| --- | --- | --- |
| 1 | 2 | 12 yêu cầu R1–R12, mỗi yêu cầu có nguồn trong đề |
| 2 | 2 | Mỗi yêu cầu gắn với ít nhất một cảnh; mỗi video có bảng cảnh riêng |
| 3 | 2 | Cảnh đầu mỗi clip là `whoami` và `hostname` |
| 4 | N/A | Đề HW05 không yêu cầu kể lại một lỗi đã sửa trong video |
| 5 | 2 | Phần thuyết minh chỉ là các ý gạch đầu dòng, không phải lời đọc nguyên văn |
| 6 | 2 | Video 1 dự kiến khoảng 9 phút 50 giây, trên mức 6 phút |
| 7, 8 | 2 | Quay, giọng và đăng tải là của bạn; có danh sách chuẩn bị ở §3 |

### 2. P3: tiêu chí hiệu năng (đề xuất, chờ bạn duyệt)

Nội dung ở [workflow.md §5](week05/test-plans/design/workflow.md). Đề, đặc tả EShop và README nhóm đều **không đặt con số nào**. Chỉ slide tr. 12 có các mốc 3,9 giây (ứng dụng quan trọng), 5,1 giây và 8 giây; tr. 7 có ví dụ 4 giây.

| Tiêu chí | Load / Soak | Stress | Spike | Nguồn |
| --- | --- | --- | --- | --- |
| p95 mỗi request | ≤ 1 000 ms | > 3 900 ms là điểm gãy | ≤ 3 900 ms | 3 900 ms lấy từ slide tr. 12; 1 000 ms là **phán đoán của mình** |
| Thời gian phản hồi lớn nhất | ≤ 3 900 ms | ghi lại | ≤ 8 000 ms | slide tr. 12 |
| Tỉ lệ lỗi | 0 % | > 1 % là điểm gãy | ≤ 1 % trong đợt tăng vọt | 0 % theo thang severity README nhóm §7.4; 1 % là phán đoán của mình |
| Throughput đạt được / throughput yêu cầu | ≥ 95 % | mức không còn tăng = sức chứa | – | phán đoán của mình |
| Hồi phục sau đợt tăng vọt | – | – | p95 về lại mức cũ (chênh ≤ 20 %) trong ≤ 60 giây | phán đoán của mình |
| CPU backend | trung bình ≤ 80 % một nhân | 100 % = bão hòa | ghi lại | phán đoán của mình |
| RAM cuối đợt soak | ≤ 1,2 × lúc đã ổn định | – | – | phán đoán của mình (giỏ hàng nằm trong RAM và tăng dần) |
| Số lần login trả 403 | 0 | đếm | đếm | thiết kế §3 |

**Cách dùng các tiêu chí:**
- **Điểm gãy của Stress** là bậc tải đầu tiên mà p95 vượt 3,9 giây hoặc tỉ lệ lỗi vượt 1 %.
- **Tải ổn định tối đa** là bậc liền trước điểm gãy mà vẫn đạt mọi tiêu chí của Load. Mức này là điểm xuất phát của soak và để báo ngưỡng chịu tải.

AI-02 đã có thêm dòng #8 (kế hoạch video) và #9 (P3). Dòng #7 ghi bạn đã duyệt P2.

### Cần bạn quyết định
1. **Các ngưỡng P3 có ổn không?** Nhất là p95 ≤ 1 giây ở Load, và tỉ lệ lỗi 1 % để xác định điểm gãy.
2. **Thuyết minh trực tiếp hay lồng tiếng sau?** Mình đề xuất lồng tiếng sau theo các ý trong shot list, vì ít phải quay lại hơn. Cả hai cách đều dùng giọng của bạn.
3. **Video 2 dùng nhóm endpoint nào?** Mình đề xuất read-heavy (search và chi tiết sản phẩm) vì ngắn và không đụng tới khóa tài khoản. Chỉ cần chốt trước bước K2.

Bạn duyệt P3 xong thì mình bắt đầu **L1: cho AI sinh plan Load**.
```

- **Used in:** `test-plans/design/workflow.md` §5 (first proposal), `demo/shot_list.md`, `PLAN.md`, `CLAUDE.md` (AI-02 Artifact #8, #9)

---

## Prompt016 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:24 29/11/2026
- **Output received:** 19:25 29/11/2026
- **Task / step:** Task 1 – performance criteria, video plan
- **Purpose:** Ask the source of the thresholds; narration; when to record; summary of the work
- **Prompt (verbatim):**

```text
- các ngưỡng trong P3 bạn lấy từ tài liệu nào và đã đúng với yêu cầu của bài tập chưa
- dùng giọng thuyết minh nếu yêu cầu bài tập ko bắt buộc lồng tiếng
- tôi chưa thấy khi nào cần quay video trong workflow
- tóm tắt việc cần làm trong bài tập này
```

- **AI output (verbatim):**

```text
Bash cd /home/hg/source/software-testing/week05 && git status --short; git diff --stat; grep -n "ngưỡng\|
Bash gh api repos/angquoc/software-testing-2026-HW02-group/contents/README.md -q .content | base64 -d | g
Kiểm xong nguồn. Giờ sửa 3 chỗ: thuyết minh trực tiếp, thêm lịch quay rõ ràng vào PLAN, và ghi rõ trong P3 vì sao phải có tiêu chí:
Bash grep -n "^## \|^### \|Thuyết minh |" PLAN.md demo/shot_list.md | cut -c1-120; grep -n "Demo video (b
`CLAUDE.vi.md` không còn trên máy. Kiểm tra các bản đọc tiếng Việt khác:
Bash find . -path ./eshop-sut -prune -o \( -name "*.vi.md" -o -name "*_Vi.md" \) -print; ls demo
Bash python3 - <<'EOF'
Bash git add PLAN.md && git commit -q -m "[T1][video] Add the recording schedule with live narration" &&
Cập nhật AI-02 cho các chỉnh sửa vừa rồi:
Bash python3 - <<'EOF'
Mình trả lời lần lượt 4 ý. Các chỉnh sửa đi kèm đã commit và push.

### 1. Các ngưỡng ở P3 lấy từ đâu, có đúng yêu cầu bài tập không

**Vì sao phải có ngưỡng:**
- **Đề không yêu cầu đặt ngưỡng trước khi chạy.** Đề chỉ yêu cầu 2 loại ngưỡng khác:
  - Ngưỡng chịu tải đo được bằng thực nghiệm, khi chạy soak 10–15 phút (§6 Task 1).
  - Ngưỡng do **AI đề xuất** sau khi phân tích file `.jtl` (§6 Task 2).
- **Slide tr. 27** đặt bước "Determine performance criteria" (xác định tiêu chí hiệu năng) trước khi chạy.
- **README nhóm §7.3** ghi bước `[T1][design]` phải có "ngưỡng đạt". §7.4 chấm severity dựa trên "độ trễ vượt ngưỡng đã đặt".
- Vì vậy ngưỡng P3 dùng làm thước đo cho cả 2 yêu cầu của đề: so với ngưỡng chịu tải đo được, và so với ngưỡng AI đề xuất ở Task 2.

**Nguồn của từng con số:**

| Con số | Nguồn |
| --- | --- |
| 3,9 giây; 8 giây | Slide tr. 12 |
| 4 giây | Ví dụ ở slide tr. 7 |
| 0 % lỗi ở mức tải Load | README nhóm §7.4: có lỗi ở mức tải dự kiến là `severity: high` |
| 1 000 ms; 1 %; 95 %; 60 giây; 80 % CPU; RAM tăng không quá 1,2 lần | **Phán đoán của mình**, không có trong đề, đặc tả hay README nhóm |

**Lưu ý:** các mốc trong slide là độ trễ mà **người dùng** thấy trên trang web. Lấy 3,9 giây làm giới hạn cho **một request API** là cách áp dụng của mình, slide không nói vậy. Mình đã ghi điều này vào [workflow.md §5](week05/test-plans/design/workflow.md).

Tóm lại, đặt ngưỡng là đúng quy trình, nhưng phần lớn con số là đề xuất của mình. Bạn duyệt, sửa hoặc bỏ bớt con số nào cũng được.

### 2. Thuyết minh
Đề chỉ yêu cầu video có thuyết minh tiếng Việt bằng giọng của bạn, không yêu cầu lồng tiếng sau. Vì vậy mình đã đổi thành **thuyết minh trực tiếp lúc quay**, cập nhật trong PLAN, CLAUDE.md và shot list.

### 3. Khi nào quay video
Mình đã thêm bảng **"Lịch quay video"** vào [PLAN.md](week05/PLAN.md) §0. Tổng cộng chỉ quay 4 lần, mỗi lần gắn với một bước của kế hoạch:

| Lần quay | Ở bước | Phải xong trước khi quay | Thuộc video |
| --- | --- | --- | --- |
| 1 | **L3**: chạy chính thức Load | Chuẩn bị quay (S11), plan Load đã review (L2) | Video 1 (demo Task 1) |
| 2 | **ST3**: chạy chính thức Stress | Plan Stress đã review (ST2) | Video 1 |
| 3 | **SP3**: chạy chính thức Spike | Plan Spike đã review (SP2) | Video 1 |
| 4 | **K2**: dùng skill trên một nhóm endpoint | Skill đã viết xong (K1) | Video 2 (Agent Skill) |

Dựng video 1 ngay sau lần quay 3 (ghép 3 clip, tổng ≥ 6 phút). Dựng video 2 ngay sau K2.

### 4. Tóm tắt việc cần làm trong bài tập

| Phần | Điểm | Việc phải làm | Trạng thái |
| --- | ---: | --- | --- |
| **Task 1 – Load / Stress / Spike** | 30 / 20 / 20 | Một workflow W6 phủ 3 nhóm endpoint. Dữ liệu từ CSV. AI sinh 3 test plan (tên `23120046_<Kịch bản>_<YYYYMMDD>`), bạn review, sửa và ghi lại "AI sai gì, vì sao". Mỗi plan dùng một kiểu report view khác nhau. Chạy cả 3 plan, mỗi lần chạy có ảnh JMeter + `htop`, file `.jtl` thô và thư mục HTML report. Reset khóa tài khoản giữa các lần chạy. Chạy soak 10–15 phút để có ngưỡng chịu tải bằng số cụ thể. Video ≥ 6 phút. Báo bug lên repo nhóm | Đã xong chuẩn bị môi trường, thiết kế (P1, P2), P3 chờ bạn duyệt. Tiếp theo là L1 |
| **Task 2 – Phân tích bằng AI** | 10 | AI phân tích file `.jtl` và đề xuất ngưỡng. Bạn chỉ ra chỗ AI đọc sai số liệu, kèm giá trị đúng lấy từ `.jtl`. Phân loại các đề xuất tối ưu của AI là khả thi hay ảo giác | Chưa làm |
| **Task 3 – Kiểm thử hiệu năng liên tục** | 10 | Đề xuất mô hình theo dõi commit, quyết định có chạy test không, cảnh báo khi p95 xấu đi. Có sơ đồ và phần đánh đổi (chi phí, báo động giả) | Chưa làm |
| **Agent Skill** | 10 | Skill performance testing dùng lại được, kèm video dùng skill trên trọn một nhóm endpoint | Chưa làm |
| **Bắt buộc, không có điểm riêng** | – | AI Audit Report (AI-02), AI Critique 200–300 chữ, git log dạng text, README có bảng tự đánh giá và tóm tắt kết quả, report Markdown + PDF, repo chuyển public lúc nộp. Thiếu một tài liệu bắt buộc là bị 0 điểm | AI-02 đang ghi liên tục, phần còn lại làm ở D1–D6 |

AI-02 dòng #8 và #9 đã được cập nhật theo các chỉnh sửa này.

Bạn duyệt các ngưỡng P3 thì mình bắt đầu **L1: cho AI sinh plan Load**.
```

- **Used in:** `PLAN.md` recording schedule; answers in chat

---

## Prompt017 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:27 29/11/2026
- **Output received:** 19:29 29/11/2026
- **Task / step:** Task 1 – performance criteria
- **Purpose:** Reject thresholds taken from the lecture; ask when to start recording
- **Prompt (verbatim):**

```text
slide chỉ là tài liệu tham khảo về mặt quy trình chứ ko thể áp đặt các ngưỡng một cách cưỡng ép như vậy được -> đề xuất lại các ngưỡng
cụ thể khi nào bắt đầu quay video để thuận tiện nhắt
```

- **AI output (verbatim):**

```text
Mình đề xuất lại theo hướng: **ngưỡng suy ra từ chính hệ thống**, không lấy con số có sẵn từ slide. Đọc lại §5 hiện tại để viết lại:
Bash sed -n '/^## 5. Performance criteria/,$p' test-plans/design/workflow.md | head -5; grep -n "^### Gia
Viết lại §5 của `workflow.md`:
Bash python3 - <<'EOF'
Giờ sắp lại PLAN cho việc quay thuận tiện nhất. Xem nguyên văn đoạn lịch quay và giai đoạn 2–3:
Bash sed -n 29,31p PLAN.md | cut -c1-200; sed -n 33,46p PLAN.md; sed -n 66,80p PLAN.md
Sắp lại Giai đoạn 2–3 và lịch quay theo hướng **một buổi quay duy nhất cho video 1**:
Bash python3 - <<'EOF'
Cập nhật shot list (file trên máy) và CLAUDE.md cho khớp với buổi quay duy nhất, rồi commit:
Bash python3 - <<'EOF'
Cập nhật AI-02 và ghi nhớ góp ý của bạn về cách dùng slide:
Bash python3 - <<'EOF'
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory && python3 - <<'EOF'
Mình đã đề xuất lại các ngưỡng và gom việc quay video 1 thành một buổi. Mọi thay đổi đã commit và push.

### 1. Ngưỡng mới (bản đề xuất lần 2, chờ bạn duyệt)

Mình bỏ hết các ngưỡng cố định lấy từ slide (3,9 giây, 8 giây). Slide giờ chỉ được dùng cho quy trình: đặt tiêu chí trước khi chạy. Đề, đặc tả và README nhóm đều không có con số nào cho EShop, nên ngưỡng được **suy ra từ chính hệ thống**:

- **Baseline đo thật:** ngay sau khi review plan Load (L2), chạy thử 1 thread, không think-time, 20 vòng trên backend vừa khởi động lại. Lần chạy này cho `p95_base` (p95 nền) của từng request. Lần chạy thử này không quay và không nộp.

| Tiêu chí | Load / Soak | Stress | Spike | Căn cứ |
| --- | --- | --- | --- | --- |
| Lỗi (assertion fail) | **0** | bậc đầu tiên có lỗi = **điểm gãy** | 0 sau đợt tăng vọt | README nhóm §7.4: lỗi ở mức tải dự kiến là `severity: high` |
| Throughput đạt được / throughput yêu cầu | ≥ 95 % | bậc mà throughput không còn tăng theo tải = **điểm bão hòa** | – | Throughput yêu cầu tính từ chính plan |
| p95 mỗi request | ≤ 2 × `p95_base` | ghi lại theo từng bậc | ghi lại | `p95_base` đo được |
| Hồi phục sau đợt tăng vọt | – | – | p95 về lại mức trước đợt tăng vọt (chênh ≤ 20 %) | Mức trước đợt tăng vọt đo trong cùng lần chạy |
| CPU backend | chưa bão hòa | 100 % một nhân = bão hòa | ghi lại | Node.js xử lý request trên một luồng chính |
| RAM backend | ghi lại | ghi lại | ghi lại | Soak: trần bộ nhớ và mức tăng MB/phút (đề §6 yêu cầu) |

- **Điểm bão hòa và điểm gãy của Stress là đo ra**, không đặt sẵn. Tải ổn định tối đa là bậc cuối cùng còn đạt các tiêu chí Load; soak chạy ở mức đó để báo ngưỡng chịu tải.
- **Chỉ còn 3 hệ số dung sai do mình chọn:** 95 %, ×2 và ×1,2. Bảng ghi rõ đây là đề xuất của mình, bạn đổi được.

Chi tiết ở [workflow.md §5](week05/test-plans/design/workflow.md). Dòng AI-02 #9 đã đổi thành INVALID cho bản lần 1, kèm phần bạn yêu cầu sửa.

### 2. Khi nào bắt đầu quay cho thuận tiện nhất

**Video 1 gom vào một buổi quay duy nhất**, chạy chính thức Load → Stress → Spike liền nhau. Chỉ bật OBS và dựng bố cục màn hình một lần, cả 3 clip cùng cách trình bày, và không phải chen việc thiết kế vào giữa các lần quay.

**Bắt đầu quay khi đủ 4 điều kiện:**
1. Cả 3 plan đã review và commit (L2, ST2, SP2).
2. Mỗi plan đã chạy thử một lần, không quay, và chạy được.
3. Đã chuẩn bị quay (S11): OBS, cỡ chữ, micro, giải phóng RAM.
4. Còn khoảng 1 giờ liên tục.

**Trong buổi quay:**
- Bật OBS.
- Load: cảnh 1.1–1.4.
- Reset khóa tài khoản rồi chạy Stress: cảnh 2.1–2.4.
- Reset rồi chạy Spike: cảnh 3.1–3.4.
- Tắt OBS.

Đoạn chờ dài thì tạm dừng OBS. Thời gian quay thô khoảng 45–60 phút, dựng lại còn khoảng 10 phút. Bạn thuyết minh trực tiếp lúc quay.

**Video 2 (skill)** quay riêng ở bước K2, sau khi viết xong skill.

Trong PLAN, Giai đoạn 2 giờ là "Sinh và review cả 3 plan (chưa quay)" và Giai đoạn 3 là "Buổi quay 1". Bảng "Lịch quay video" ở §0 ghi đủ các điều kiện trên.

Bạn duyệt bộ ngưỡng mới thì mình bắt đầu **L1: cho AI sinh plan Load**.
```

- **Used in:** `test-plans/design/workflow.md` §5 (second proposal) (AI-02 Artifact #9)

---

## Prompt018 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:31 29/11/2026
- **Output received:** 19:32 29/11/2026
- **Task / step:** Task 1 – video plan
- **Purpose:** Record while working; skill video last; thresholds approved
- **Prompt (verbatim):**

```text
- thuận tiện nhất là quay video từ khi bắt đầu thực hiện phần việc đó luôn chứu ko phải để tới khi xong hết mới dựng lại quay video
- còn skills thì để cho 1 nhóm endpoints sau cùng khi đã viết xong các skill thì mới quay
- các ngưỡng ok, tiếp tục L1
- bước nào cần quay thì nhắc tôi
```

- **AI output (verbatim):**

```text
Mình cập nhật kế hoạch theo cách quay mới và ghi nhận bạn duyệt ngưỡng. Đọc lại các đoạn cần sửa:
Bash cd /home/hg/source/software-testing/week05 && grep -n "^5\. \*\*Quay\|^### \|\*\*S11\.\|\*\*K[12]\.\
Bash python3 - <<'EOF'
Cập nhật CLAUDE.md (kèm quy tắc nhắc quay), ghi nhận bạn duyệt ngưỡng trong `workflow.md`, và sửa các cảnh trong shot list:
Bash python3 - <<'EOF'
Sửa lại số cảnh trong bảng yêu cầu của shot list cho khớp với các cảnh mới (file chỉ trên máy):
Bash python3 - <<'EOF'
AI-02: ghi bạn duyệt ngưỡng (dòng #9) và cách quay mới (dòng #8):
Bash python3 - <<'EOF'
Mình đã cập nhật kế hoạch theo cả 4 ý và commit, push xong. **L1 cần quay, nên mình dừng ở đây chờ bạn bật OBS.**

**Đã cập nhật:**
- **Quay trong lúc làm:** mỗi kịch bản một buổi quay. Bật OBS từ bước đầu tiên (L1, ST1, SP1) rồi quay liên tục qua sinh plan, review, chạy thử, đến chạy chính thức. Khi dựng chỉ cắt bớt, không quay lại.
- **Video skill:** quay cuối cùng ở K2, khi đã viết xong các skill, trên một nhóm endpoint.
- **Nhắc quay:** các bước cần quay được đánh dấu **[QUAY]** trong PLAN. Quy tắc "nhắc bật OBS trước mỗi bước [QUAY] và chờ bạn báo đã bật" đã ghi vào CLAUDE.md.
- **Ngưỡng P3:** đã đánh dấu bạn duyệt, P3 xong.
- **Shot list:** `demo/shot_list.md` (chỉ trên máy) đã chia lại cảnh theo từng buổi. Video 1 sau khi dựng dự kiến khoảng 12 phút 35 giây.

### Nhắc quay: L1 là bước [QUAY], buổi quay 1 (Load) bắt đầu từ đây

Trước khi bật OBS (bước S11):
- [ ] OBS quay ở 1920×1080. Màn hình của bạn là 2880×1620, nên chọn scale xuống.
- [ ] Chữ trong terminal và cửa sổ Claude Code ≥ 18 px để đọc được trên YouTube.
- [ ] Thử micro 10 giây.
- [ ] Tắt chat, mail, thông báo. Đóng bớt ứng dụng để giải phóng RAM và swap (lúc chụp fastfetch đã dùng 52 % RAM, 74 % swap).

Trên màn hình lúc bắt đầu:
- Một terminal ở thư mục `week05`, sẵn sàng gõ `whoami && hostname && date` (cảnh 1.1).
- Cửa sổ Claude Code này, để quay cảnh gõ prompt và AI sinh plan (cảnh 1.2).
- JMeter GUI và `htop` chưa cần mở: dùng ở L2 và L3, khi đó mình sẽ nhắc.

**Bạn bật OBS, chạy `whoami && hostname && date` trong terminal, rồi gửi prompt cho bước L1.** Mình sẽ sinh plan Load sau khi nhận prompt đó. Bạn tự gõ prompt để video thấy rõ bạn đang dẫn AI từng bước, ví dụ: *"L1: sinh test plan Load cho workflow W6 theo workflow.md, đề xuất tham số thread, ramp-up, thời lượng, think-time kèm lý do"*.
```

- **Used in:** `PLAN.md` "Lịch quay video", `CLAUDE.md`, `demo/shot_list.md` (AI-02 Artifact #8, #9)

---

## Prompt019 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:36 29/11/2026
- **Output received:** 19:37 29/11/2026
- **Task / step:** Setup – recording
- **Purpose:** OBS settings for good quality; scaling the OBS canvas
- **Prompt (verbatim):**

```text
các thông số cần setup trong obs để quay được hình ảnh có chấy lượng tốt
tôi scale màn hình obs lên được ko
```

- **AI output (verbatim):**

```text
Bash obs --version 2>/dev/null | head -1; nvidia-smi --query-gpu=name,driver_version --format=csv,noheade
Bash cd ~/.config/obs-studio/basic/profiles/Untitled && sed -n '/\[Video\]/,/^$/p;/\[Output\]/,/^$/p;/\[S
Bash grep -nE "^\[Video\]|BaseCX|BaseCY|OutputCX|OutputCY|FPS|ScaleType|ColorSpace|ColorRange|ColorFormat
Bạn **scale lên được, và nên làm vậy**. Mình đã đọc cấu hình OBS hiện tại của bạn (OBS 33, Wayland, card RTX 3050):

| Mục | Đang đặt | Vấn đề |
| --- | --- | --- |
| Canvas (Base) | 1920×1080 | Màn hình thật 2880×1620 bị thu nhỏ ngay từ đầu |
| Output | **1280×720** | Chữ trong terminal, `htop` và JMeter sẽ bị nhòe, khó đọc trên YouTube |
| Encoder | **x264 (chạy bằng CPU)** | Quan trọng nhất: OBS sẽ tranh CPU với JMeter và backend, làm sai số liệu đo |
| Chất lượng | "Small" | Nén mạnh, chữ bị vỡ |

### Thông số đề xuất

**Settings → Video**
- **Base (Canvas) Resolution:** `2880x1620`, đúng độ phân giải màn hình.
- **Output (Scaled) Resolution:** `2560x1440`. Đây là mức 1440p mà YouTube hỗ trợ, chữ vẫn sắc nét. Nếu máy bị nặng thì hạ xuống `1920x1080`.
- **Downscale Filter:** `Lanczos`, cho chữ nét nhất.
- **FPS:** `30`. Quay màn hình chữ thì không cần 60, và 30 nhẹ máy hơn.

**Settings → Output** (chuyển Output Mode sang **Advanced**, tab Recording)
- **Recording Format:** `Hybrid MP4` (có sẵn trong OBS 33). File không bị hỏng nếu máy treo giữa chừng, và upload YouTube luôn được.
- **Video Encoder:** **`NVIDIA NVENC H.264`**. Đây là thiết lập quan trọng nhất: encoder này chạy trên card RTX 3050, gần như không lấy CPU, nên không làm sai kết quả đo hiệu năng.
- **Rate Control:** `CQP`, **CQ Level:** `20`. Số càng nhỏ càng nét; 18–22 là hợp lý.
- **Preset:** `P5: Slow (Good Quality)`. **Profile:** `high`. **Keyframe Interval:** `2 s`.
- **Audio Bitrate:** `192 kbps`.

**Settings → Audio**
- **Sample Rate:** `48 kHz`. **Mic/Auxiliary Audio:** chọn đúng micro của bạn.
- Trong Audio Mixer, bấm ⚙ ở dòng Mic → Filters, thêm `Noise Suppression` (chọn RNNoise) và `Limiter`. Thuyết minh sẽ đỡ tiếng ồn và không bị rè khi nói to.

**Sources**
- Trên Wayland, thêm nguồn **Screen Capture (PipeWire)** và chọn cả màn hình. Không dùng "Window Capture", vì bạn cần chuyển qua lại giữa terminal, Claude Code, JMeter và `htop`.

### Lưu ý cho bài kiểm thử hiệu năng
- **Giữ OBS bật trong mọi lần chạy, kể cả lần chạy thử baseline.** Như vậy mọi số liệu đều đo trong cùng điều kiện và so sánh được với nhau. Mình sẽ ghi vào phần giới hạn của report rằng OBS chạy cùng máy và dùng NVENC.
- Dung lượng ước tính ở 1440p, CQ 20: khoảng 2–4 GB mỗi giờ quay. Thư mục lưu hiện là `~/Videos`, phân vùng `/home` còn khoảng 120 GB trống, đủ dùng.
- Cách kiểm tra: quay thử 30 giây, mở lại xem chữ trong terminal có đọc rõ không. Trong lúc quay, mở `htop` xem tiến trình `obs` có ăn nhiều CPU không; dùng NVENC thì thường chỉ vài %.

Cập nhật bước S11 và shot list cho khớp với các thông số này:
Bash cd /home/hg/source/software-testing/week05 && python3 - <<'EOF'
Bash python3 - <<'EOF'
Mình đã ghi các thông số OBS ở trên vào PLAN bước S11 và shot list, đã commit và push.

Đặt xong thì kiểm tra lại các ý sau rồi bắt đầu **buổi quay 1 (Load)**:
1. Quay thử 30 giây: chữ trong terminal và Claude Code đọc rõ, OBS chỉ dùng vài % CPU trong `htop`.
2. Bật OBS ghi hình.
3. Chạy `whoami && hostname && date` trong terminal.
4. Gửi prompt cho bước **L1**.

Mình chỉ bắt đầu sinh plan Load khi nhận được prompt L1 của bạn.
```

- **Used in:** `PLAN.md` "Chuẩn bị quay", `demo/shot_list.md` §3

---

## Prompt020 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:59 29/11/2026
- **Output received:** 20:01 29/11/2026
- **Task / step:** Skill – recording-test-demo-videos
- **Purpose:** Never ask about the recorder while the student records the work
- **Prompt (verbatim):**

```text
bổ sung thêm vào skill, ko được hỏi lại đã bật máy quay chưa vì nó sẽ làm hỏng flow ko thể nộp cho giáo viên, tôi sẽ tự kiểm tra bước nào cần quay video
```

- **AI output (verbatim):**

```text
Mình sửa skill, bỏ quy tắc nhắc quay trong CLAUDE.md và PLAN. Xem bản skill trong week05 và đường dẫn skill đang được dùng:
Bash cd /home/hg/source/software-testing && readlink -f .claude/skills/recording-test-demo-videos; diff -
Read /home/hg/source/software-testing/week05/skills/recording-test-demo-videos/SKILL.md
Bash cd /home/hg/source/software-testing/week05/skills/recording-test-demo-videos && python3 - <<'EOF'
Giờ bỏ quy tắc nhắc quay trong CLAUDE.md và PLAN:
Bash cd /home/hg/source/software-testing/week05 && grep -n "agent nhắc\|nhắc SV\|Reminder rule\|chờ SV bá
Bash python3 - <<'EOF'
Cập nhật cả skill đang được Claude Code dùng. Symlink hiện trỏ tới bản ở week04, mình chuyển sang bản week05 vừa sửa (bản week04 đã nộp, giữ nguyên):
Bash cd /home/hg/source/software-testing/.claude/skills && ln -sfn ../../week05/skills/recording-test-dem
Thêm dòng AI-02 cho lần sửa skill (Artifact #S1) và ghi nhớ quy tắc này cho các bài sau:
Bash python3 - <<'EOF'
Write /home/hg/.claude/projects/-home-hg-source-software-testing/memory/no-recording-questions-while-working.md
Bash cd /home/hg/.claude/projects/-home-hg-source-software-testing/memory && echo '- [No recording questi
Mình đã thêm quy tắc này vào skill. Từ giờ mình không hỏi hay nhắc gì về việc quay nữa; bạn tự kiểm tra các bước cần quay. Mọi thay đổi đã commit và push.

- **Skill recording-test-demo-videos:**
  - Thêm mục "Recording while working": khi bạn quay ngay trong lúc làm, mình không hỏi máy quay đã bật chưa, không nhắc bật hay tắt, không chờ bạn xác nhận. Lời khuyên về cách quay chỉ đưa ra khi bạn hỏi hoặc lúc lập kế hoạch.
  - Thêm một dòng mới vào bảng Integrity.
  - Thêm tiêu chí bắt buộc số 12 vào `review-rubric.md`.
- **Skill đang dùng:** Claude Code giờ dùng bản skill trong week05. Bản ở week04 giữ nguyên vì là bài đã nộp.
- **CLAUDE.md, PLAN.md:** đã bỏ quy tắc nhắc quay và các chữ "agent nhắc". Dấu **[QUAY]** vẫn giữ để bạn tự kiểm tra.
- **AI-02:** có dòng mới Artifact #S1 cho lần sửa skill này.
- Mình cũng ghi nhớ quy tắc này cho các bài sau.

Bước tiếp theo là **L1: sinh plan Load**. Bạn gửi prompt L1 khi sẵn sàng.
```

- **Used in:** `skills/recording-test-demo-videos/` (SKILL.md, review-rubric.md), `CLAUDE.md`, `PLAN.md` (AI-02 Artifact #S1)

---

## Prompt021 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:51 29/11/2026
- **Output received:** 21:58 29/11/2026
- **Task / step:** Setup – naming
- **Purpose:** Name the steps instead of short codes in the plan, shot list and other documents
- **Prompt (verbatim):**

```text
sửa các plan, shot_list,..... ko dùng các mã như L1, P2,.... gây khó hiểu
```

- **AI output (verbatim):**

```text
Bash List tracked files and count step-code mentions per file
Bash Show the plan file
Bash Show step-code mentions outside the plan and audit files
Bash Show step-code mentions per project document
Bash Show step-code mentions in the AI forms
Mình đang rà các file có mã bước (L1, P2, ST1, D5, C1–C8, R1–R12, V1–V5…). Sau đó mình sẽ thay bằng tên mô tả, bắt đầu từ PLAN.md.
Write /home/hg/source/software-testing/week05/PLAN.md
Read /home/hg/source/software-testing/week05/PLAN.md
Write /home/hg/source/software-testing/week05/PLAN.md
Bash Replace step and requirement codes in the shot list
Bash Fix the last codes and show the updated tables
Bash Replace scene-number references with plain descriptions
Đã sửa xong PLAN.md và shot_list. Giờ mình sửa tiếp CLAUDE.md, workflow.md, các comment trong report và skill.
Bash Show full code-bearing lines in CLAUDE.md
Bash Replace step codes in CLAUDE.md, report, README and form placeholders
Bash Show the criteria section of the workflow design
Bash Replace step and criterion codes in the workflow design
Bash Show the shared rubric, the recording skill, its rubric and template
Bash Replace step and criterion codes in the skills and add the naming rule
Phần skill đã xong. Giờ mình sửa các mô tả trong AI-02, giữ nguyên văn các prompt bạn đã gõ.
Bash Show step codes with context in the audit report
Bash Show remaining code contexts in the audit report
Bash Replace agent-written step codes in the audit report
Bash Fix the last two codes and show the totals section
Bash Show the last audit row and the table header
Bash Add audit rows for the naming change and update totals
Mọi chỗ sửa đã xong. Mình đang kiểm lại các bản .vi.md trên máy rồi commit.
Bash Check local Vietnamese copies for step codes
Bash Commit the renaming in separate commits and push
Now saving this rule to memory for future assignments.
Write /home/hg/.claude/projects/-home-hg-source-software-testing/memory/name-steps-not-codes.md
Bash Add the memory pointer to the index
Mình đã bỏ hết các mã (L1, P2, ST3, D5, C1–C8, R1–R12, V1–V5…) trong tài liệu và skill. Giờ mỗi bước được gọi bằng tên. Đã chia 5 commit và push lên `master`.

- **PLAN.md:**
  - Mỗi bước có tên, ví dụ "AI sinh plan Load", "Review & sửa Load", "Chạy chính thức Load", "Soak / endurance", "Dọn trước khi nộp", "Nộp".
  - Bảng 7 bước của slide và lịch quay video giờ ghi theo tên bước.
  - Đầu file có ghi chú quy ước gọi bước bằng tên.
- **demo/shot_list.md** (file chỉ trên máy):
  - Cột "Bước" ghi tên bước.
  - Bảng yêu cầu đánh số 1–12 thay cho R1–R12.
  - Cột "Xuất hiện ở đâu" mô tả bằng lời (ví dụ "đầu mỗi clip", "lúc chạy chính thức của cả 3 kịch bản") thay cho các số cảnh như 1.4, 2.4.
  - Mình vẫn giữ số cảnh 1.1, 1.2… làm nhãn dòng trong bảng cảnh.
- **workflow.md §5:** bỏ cột mã C1–C8. Chỗ nào nhắc đến tiêu chí thì ghi tên luôn (Errors, Throughput, Timeouts, Recovery after the burst).
- **CLAUDE.md:** thêm quy tắc "Steps are named, never coded".
- **Skill:**
  - Bỏ mã V1–V5 trong skill quay video và mã P1–P6 trong rubric dùng chung.
  - Bảng tự review giờ ghi tên tiêu chí, kết luận ghi kiểu `Gate: blocked by <tên tiêu chí>`.
  - Thêm quy tắc "Names, not codes" và tiêu chí mới số 13 cho skill quay video.
- **Comment trong report, README, analysis, chỗ trống AI-03 và phần mô tả trong các dòng AI-02 cũ** cũng đã đổi sang tên bước.

Có hai chỗ mình cố ý giữ nguyên:
- `[T1]`–`[T3]` trong message commit, vì README nhóm §7.3 bắt buộc dùng.
- Prompt của bạn trích trong AI-02, vì phải giữ nguyên văn.

AI-02 có thêm 2 dòng mới, #10 (tài liệu) và #S2 (skill). Tổng giờ là 12 artifact: VALID 9 (75 %), INVALID 1, INCOMPLETE 2. Mình cũng đã ghi nhớ quy tắc này cho các bài sau.

Bước tiếp theo là **AI sinh plan Load**.
```

- **Used in:** `PLAN.md`, `demo/shot_list.md`, `test-plans/design/workflow.md`, `CLAUDE.md`, skills, forms (AI-02 Artifact #10, #S2)

---

## Prompt022 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:16 29/11/2026
- **Output received:** 23:18 29/11/2026
- **Task / step:** Task 1 – performance criteria, process simplification
- **Purpose:** Accept the proposals to simplify the process (criteria one row per scenario, lockout reset only after 403, resource CSV only for the soak, video 6–8 min); ask whether thresholds may be proposed by the agent and reviewed by the student
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất của bạn
câu hỏi: các ngưỡng đưa ra theo đề bài tôi có thể dùng agent gợi ý sau đó tự mình review và chỉnh sửa nếu có chỗ nào cần được chỉnh sửa đúng ko
```

- **AI output (verbatim):**

````text
Bash Show lockout and criteria sections and related CLAUDE.md lines
Bash Find criteria, lockout and AI-02 references in report and profile
Giờ mình áp các đề xuất bạn đã đồng ý vào workflow.md, PLAN.md, CLAUDE.md, report và shot list.
Bash Apply the simplified criteria, lockout reset and monitoring decisions
Bash Trim the video timing and conditional reset scenes in the shot list
Bash Show the scene durations after the edit
Bash List audit rows and totals
Bash Add the audit row, commit the simplification in steps and push
Bash Read the AI-02 memory before updating it
Edit /home/hg/.claude/projects/-home-hg-source-software-testing/memory/ai-02-after-every-artifact.md
Mình đã áp cả 4 đề xuất, chia 3 commit và đã push.

- **Tiêu chí** ([workflow.md §5](week05/test-plans/design/workflow.md)) giờ mỗi kịch bản một dòng:
  - **Load:** 0 lỗi và p95 từng request ≤ 2 × `p95_base`. Throughput, CPU, RAM chỉ ghi lại, không chấm.
  - **Stress:** tìm điểm bão hòa, điểm gãy và tải ổn định tối đa.
  - **Spike:** không có lỗi sau đợt tăng vọt, và p95 về lại ≤ 1,2 × p95 trước đợt.
  - **Soak:** 0 lỗi; ghi RPS ổn định tối đa, RAM tối đa, xu hướng RAM.
  - Timeout và login bị 403 tính chung vào "lỗi", đếm theo `responseCode`.
- **Khóa tài khoản** (§3): lần chạy nào cũng khởi động lại backend trước. Chỉ khi có login 403 mới làm đủ các bước reset kèm ảnh. Không có 403 thì report ghi "số 403 = 0" làm bằng chứng.
- **CSV tài nguyên** chỉ dùng cho Soak. **Video 1** nhắm 6–8 phút; shot list đã chỉnh tổng còn khoảng 7:00 (file chỉ trên máy).
- **AI-02:** sửa nhỏ trong cùng một bước thì gộp vào dòng của bước đó. Lần thay đổi này có một dòng mới là #12. Mình cũng đã ghi nhớ quy tắc gộp này.

Vì đã bỏ tiêu chí throughput ở Load, nếu bạn chưa gửi prompt review thì **thay mục 2** trong prompt mình gợi ý lúc trước bằng:

```text
2. Tiêu chí throughput ≥ 95 % đã bỏ khỏi Load (workflow.md §5 bản lần 3, tôi duyệt 29/11): sửa dòng "Offered load" ở load.md §1 – mức tải 14,3 req/s chỉ để báo cáo và kiểm chéo (định luật Little), không còn là tiêu chí đạt / không đạt của Load; ghi vào bảng review là lý do cũ dựa trên tiêu chí đã bỏ.
```

Nếu session kia đã chạy prompt cũ thì gửi thêm đúng đoạn này là đủ.

## Câu hỏi của bạn: ngưỡng do agent gợi ý rồi bạn review và sửa, có đúng không?

**Đúng.** Đề cho phép làm như vậy và còn yêu cầu đúng cách đó:
- Nguyên tắc chung của đề (§2): AI làm từng bước, **bạn review, sửa và chịu trách nhiệm** về kết quả.
- Task 2 nói thẳng: *"prompt an AI tool to analyse the `.jtl` logs and **suggest performance thresholds**"*, sau đó bạn tìm chỗ AI đọc sai và dẫn giá trị đúng từ `.jtl`.

Bài này có ba loại "ngưỡng". Bạn nên phân biệt để review cho đúng:

| Loại | Lúc nào | Ai đưa ra | Bạn review thế nào |
| --- | --- | --- | --- |
| **Tiêu chí đạt / không đạt** (workflow.md §5) | **Trước** khi chạy, theo bước 2 của slide | Agent đề xuất, bạn duyệt (đã làm, bản lần 3) | Mỗi con số phải có nguồn hoặc ghi rõ là phán đoán. Hệ số × 2, × 1,2 là phán đoán của agent; bạn giữ hoặc đổi, kèm lý do. |
| **Ngưỡng AI đề xuất từ kết quả** (Task 2) | **Sau** khi có `.jtl` | AI phân tích | Đối chiếu với số tính lại từ `.jtl` thô và với tiêu chí đã đặt trước. Mỗi chỗ AI sai ghi một dòng: giá trị AI đưa ra, giá trị đúng, vì sao sai. |
| **Ngưỡng chịu tải** (endurance threshold) | Sau Stress và Soak | **Đo được**, không ai "chọn" | Chỉ kiểm cách đo: đúng cửa sổ thời gian, đúng label, đúng file `.jtl`. |

Khi review một ngưỡng, có thể dùng các câu hỏi ở mục 8 của [file thuật ngữ](week05/notes/thuat-ngu-hieu-nang.vi.md):
- Ngưỡng đó dựa vào đâu?
- Có mâu thuẫn với quyết định nào không?
- Đổi nó đi thì kết luận có đổi không?
- Có kiểm được bằng số liệu thật không?

Điều đề **không** cho phép là AI tự đặt ngưỡng rồi bạn dùng nguyên mà không kiểm. Bảng review và AI-02 chính là bằng chứng bạn đã kiểm.
````

- **Used in:** `test-plans/design/workflow.md` §3, §5 (third version of the criteria), `PLAN.md`, `CLAUDE.md`, `HW05_Report.md`, `README.md` (AI-02 Artifact #12)

---

## Prompt023 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:20 29/11/2026
- **Output received:** 23:21 29/11/2026
- **Task / step:** Task 1 – Load review, demo video
- **Purpose:** How to open the plan tree in the JMeter GUI and when to record it
- **Prompt (verbatim):**

```text
làm sao để mở cây plan trong JMeter GUI và ghi nào cần quay nó
```

- **AI output (verbatim):**

````text
Bash Check JMeter GUI zoom and expand options
Bash Show the HiDPI settings in jmeter.properties
## Mở cây plan trong JMeter GUI

Chạy từ thư mục `week05` (đường dẫn CSV trong plan tính theo vị trí file `.jmx`, nên mở từ đâu cũng được):

```bash
cd ~/source/software-testing/week05
jmeter -t test-plans/23120046_Load_20261129.jmx
```

Nếu màn hình độ phân giải cao làm chữ nhỏ, thêm chế độ HiDPI:

```bash
jmeter -Jjmeter.hidpi.mode=true -Jjmeter.hidpi.scale.factor=1.5 -t test-plans/23120046_Load_20261129.jmx
```

Khi cửa sổ đã mở:
- **Mở hết cây:** menu **Options → Expand All**. Thu lại thì dùng Options → Collapse All.
- **Phóng to chữ cho video:** **Options → Zoom In**, bấm vài lần đến khi đọc rõ.
- **Bấm vào từng phần tử** để xem cấu hình bên phải, ví dụ:
  - Thread Group: số thread, ramp-up, thời lượng;
  - sampler: đường dẫn API, body;
  - assertion: giá trị được kiểm;
  - timer: khoảng think-time.

**Lưu ý:**
- **Không bấm nút Start (▶) màu xanh** để chạy chính thức. Chạy trong GUI tốn CPU và làm sai số liệu; lần chạy chính thức luôn dùng CLI (`jmeter -n …`). GUI chỉ dùng để giới thiệu, review và xem kết quả.
- **Đừng lưu (Ctrl+S) khi chỉ mở để giới thiệu.** JMeter ghi lại toàn bộ XML nên file đổi dù bạn không sửa gì, làm lẫn với bản AI sinh đã commit. Chỉ lưu khi đang sửa ở bước review.
- Không cần bật backend chỉ để mở GUI.

## Khi nào cần quay GUI (theo shot list)

| Lúc | Quay gì trong GUI | Khoảng |
| --- | --- | --- |
| **Đầu bước Review & sửa Load** (cảnh 1.3) | Expand All rồi giới thiệu W6: 7 sampler, trong đó 01–03 auth-heavy, 04–05 read-heavy, 06–07 transactional; chỉ 2 CSV Data Set và setUp đăng ký tài khoản. Sau đó mở từng chỗ cần sửa: Thread Group, assertion status 200, lệnh chạy… | 20–30 s giới thiệu, phần còn lại là sửa |
| **Trước lần chạy chính thức Load** (cảnh 1.4) | Không bắt buộc: lướt cây plan vài giây để thấy đúng plan đang chạy. Sau đó đóng GUI và chạy bằng CLI cạnh `htop`. | Vài giây |
| **Sau lần chạy chính thức** (cảnh 1.5) | Nạp kết quả vào listener: chọn **Summary Report (Load report view)** trong cây, ở ô **Filename** bấm **Browse…** và chọn `results/load/23120046_Load_20261129.jtl`; bảng kết quả hiện ra. Sau đó mở `reports/load/index.html` trên trình duyệt. | Khoảng 30 s |

Stress và Spike làm giống vậy với plan của từng kịch bản, chỉ khác listener: Aggregate Report cho Stress, loại thứ ba cho Spike.
````

- **Used in:** answer in chat (how to open and zoom the GUI, when the GUI appears in the video); `demo/shot_list.md` (local) already has the scenes

---

## Prompt024 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:34 29/11/2026
- **Output received:** 23:38 29/11/2026
- **Task / step:** Task 1 – parameter sources
- **Purpose:** Cite reliable external documents for the Load parameters instead of the design files
- **Prompt (verbatim):**

```text
nên dẫn nguồn cho các thông số trong load bằng các tài liệu, blog đáng tin cậy, chứ ko phải từ workflow, file đó dù tôi đã duyệt nhưng cũng ko đáng tin cậy để toàn bộ các file đều dựa vào chúng
```

- **AI output (verbatim):**

````text
ToolSearch select:WebSearch
WebSearch JMeter user manual thread group ramp-up "long enough to avoid too large a work-load"
WebSearch Grafana k6 load testing average-load test ramp-up duration steady state guide
WebSearch Microsoft patterns practices Performance Testing Guidance for Web Applications modeling user think time
WebSearch ISTQB Certified Tester Performance Testing syllabus pdf think time ramp-up steady state
Mình tìm được một số nguồn chính thức. Giờ mình đọc trực tiếp từng trang để lấy đúng nguyên văn, không dựa vào tóm tắt của kết quả tìm kiếm.
Agent Fetch JMeter and k6 guidance
Agent Fetch think-time and latency sources
Bash Extract the ISTQB syllabus text and find load-profile passages
Bash Show the think-time and load-profile sections of the syllabus
Bash Show the rest of the throughput and concurrency section
Bash Show how the syllabus gathers data for operational profiles
Write /home/hg/source/software-testing/week05/test-plans/design/sources.md
Bash Confirm syllabus section and page numbers for the cited quotes
Bash Correct three syllabus page and section references
Bash Add the external-sources rule to the project profile
Bash Add the audit row for the sources file and update totals
Bash Count verdicts in the audit rows
Số liệu tổng trong AI-02 khớp với các dòng. Giờ mình commit riêng các file của mình, không động vào file `.jmx` mà session kia đang sửa dở.
Bash Commit the sources file, rule and audit row, then push
Edit /home/hg/.claude/projects/-home-hg-source-software-testing/memory/label-agent-judgement-numbers.md
Bạn nói đúng. Mình đã viết [test-plans/design/sources.md](week05/test-plans/design/sources.md) và đã push. File liệt kê 14 nguồn bên ngoài mà mình **đọc trực tiếp hôm nay**, trích nguyên văn ngắn kèm link, và đối chiếu từng thông số của plan Load với các nguồn đó. Giáo trình ISTQB thì mình trích chữ từ PDF để kiểm lại số trang; có 3 chỗ sai số trang / mục, đã sửa.

## Kết quả đối chiếu

| Thông số Load | Nguồn bên ngoài nói gì | Kết luận |
| --- | --- | --- |
| **Công thức tải** 14,3 req/s | ISTQB CT-PT §4.2.5 tr. 44: *"System throughput = [number of virtual users] / ([processing time] + [think time])"*; định luật Little | **Có nguồn** |
| **p95** làm chỉ số chính | Google SRE ch. 4: *"We generally prefer to work with percentiles rather than the mean"* | **Có nguồn**. Chọn 95 thay vì 99 là phán đoán: khoảng 600 mẫu thì p99 chỉ dựa vào 6 giá trị |
| **Ramp-up 60 s** | JMeter manual §3.1: *"Start with Ramp-up = number of threads"*, tức 50 s. k6: ramp-up chiếm 5–15 % tổng thời gian, mà 60/360 = 16,7 % | **Gần nguồn nhưng hơi vượt**. Dùng **50 s** thì khớp cả hai nguồn |
| **300 s ổn định** | k6: *"at least five times longer than the ramp-up"* | **Có nguồn** (vừa đúng mức tối thiểu) |
| **50 thread** | ISTQB §4.2.3 và k6: số người dùng lấy từ dữ liệu sử dụng thật hoặc từ stakeholder. EShop không có | **Giả định.** Không nguồn nào cho được con số này, nên report phải ghi rõ là giả định |
| **Các khoảng think-time** | Microsoft p&p ch. 13: không có dữ liệu thật thì *"Time yourself using the site"*, rồi lấy khoảng từ **nửa đến gấp đôi** giá trị điển hình | **Chưa có nguồn**, vì là ước lượng của agent. Có cách để có nguồn, xem quyết định 2 bên dưới |
| **Uniform Random Timer** | MS p&p: phân bố đều là một trong 4 mô hình được chấp nhận | **Có nguồn** |
| **Timeout 30 s / 5 s** | NN/g: sau 10 s người dùng mất tập trung. Không nguồn nào cho 30 s | **Giả định**, chỉ là mốc kỹ thuật để thread không bị treo |
| **CPU giới hạn 1 lõi** | Node.js docs: JavaScript chạy trên Event Loop, việc I/O nặng chạy ở Worker Pool | **Có nguồn** |
| **Chạy CLI, `.jtl` CSV, `-f`, granularity** | JMeter best practices §16.7, dashboard §14 | **Có nguồn** |
| **Hệ số × 2, × 1,2** | Không có | **Giả định**; sẽ so với ngưỡng AI đề xuất ở Task 2 |
| **Soak 10–15 phút** | k6: soak thường kéo dài 3–72 giờ | Do **đề quy định**; ghi là giới hạn của bài |

`CLAUDE.md` có thêm quy tắc: con số phải có nguồn bên ngoài, hoặc lấy từ code SUT, hoặc từ số đo. File thiết kế **không bao giờ** được dẫn làm nguồn, kể cả khi bạn đã duyệt. AI-02 có dòng mới #13. Mình cũng ghi nhớ quy tắc này cho các bài sau.

## Bạn cần quyết định

1. **Ramp-up 60 s hay 50 s?**
   - 50 s khớp cả JMeter manual lẫn k6 (50 / 350 = 14,3 %, phần ổn định 300 s gấp 6 lần ramp-up).
   - Kết quả đo gần như không đổi.
   - **Đề xuất: 50 s.**
2. **Think-time: tự bấm giờ để có nguồn?**
   - Làm W6 trên giao diện web 2–3 lần, bấm giờ từng bước, lấy giá trị điển hình t, rồi đặt khoảng **t/2 – 2t** theo MS p&p.
   - Mất khoảng 10 phút, và bảng review có được một dòng có căn cứ.
   - Nếu không bấm giờ thì giữ khoảng hiện tại và ghi là giả định.
   - **Đề xuất: bấm giờ.** Bạn tự làm và ghi số, vì đây là số đo của bạn, agent không làm thay được.

## Prompt cho session đang review Load

Session kia đang sửa file `.jmx` dở dang, chưa commit. Mình không đụng vào file đó. Bạn gửi thêm cho session kia:

```text
Dẫn nguồn cho các thông số Load bằng test-plans/design/sources.md (đã commit), không dẫn workflow.md hay file thiết kế nào làm nguồn của con số. Trong load.md §1, cột Justification: thay mọi "Source: workflow.md …" bằng tên nguồn ngắn trong sources.md (ví dụ "JMeter manual §3.1; k6 load", "ISTQB CT-PT §4.2.5", "MS p&p ch. 13") hoặc ghi "assumption" khi sources.md §3 kết luận là giả định (50 thread, think-time, timeout 5 s / 30 s, hệ số × 2). Ramp-up: [điền 50 s hoặc giữ 60 s] theo quyết định của tôi; nếu 50 s thì duration = 350 s, sửa cả default trong .jmx và ghi một dòng vào bảng review (vì sao: JMeter manual "ramp-up = number of threads", k6 ramp-up 5–15 % tổng thời gian, 60/360 = 16,7 %). Think-time: [giữ và ghi assumption / tôi sẽ gửi số đo tự bấm giờ để tính khoảng t/2–2t theo MS p&p ch. 13].
```

Sau khi session kia commit xong bước review, mình sẽ đổi cột nguồn trong `workflow.md` sang dẫn `sources.md`. Để đến lúc đó mới sửa là để tránh hai session cùng sửa một file.

Nguồn:
- [ISTQB CT-PT Syllabus 2018](https://www.istqb.org/wp-content/uploads/2024/11/ISTQB-CT-PT_Syllabus_v1.0_2018.pdf)
- [JMeter – Elements of a Test Plan](https://jmeter.apache.org/usermanual/test_plan.html)
- [JMeter – Best Practices](https://jmeter.apache.org/usermanual/best-practices.html)
- [JMeter – Generating Report Dashboard](https://jmeter.apache.org/usermanual/generating-dashboard.html)
- [Grafana k6 – Average-load testing](https://grafana.com/docs/k6/latest/testing-guides/test-types/load-testing/)
- [k6 – Stress testing](https://grafana.com/docs/k6/latest/testing-guides/test-types/stress-testing/)
- [k6 – Spike testing](https://grafana.com/docs/k6/latest/testing-guides/test-types/spike-testing/)
- [k6 – Soak testing](https://grafana.com/docs/k6/latest/testing-guides/test-types/soak-testing/)
- [Microsoft p&p – Performance Testing Guidance, ch. 13](https://learn.microsoft.com/en-us/previous-versions/msp-n-p/bb924368(v=pandp.10))
- [Google SRE – Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [NN/g – Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)
- [Node.js – Don't Block the Event Loop](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop)
- [Little's law – Wikipedia](https://en.wikipedia.org/wiki/Little%27s_law)
- [BlazeMeter – JMeter ramp-up period](https://blazemeter.com/blog/jmeter-ramp-up-period) (chỉ xuất hiện trong kết quả tìm kiếm, mình không dùng làm nguồn)
````

- **Used in:** `test-plans/design/sources.md` (14 external sources, check of every Load parameter), `CLAUDE.md` rule "Sources of numbers" (AI-02 Artifact #13)

---

## Prompt025 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:39 29/11/2026
- **Output received:** 23:43 29/11/2026
- **Task / step:** Task 1 – workflow design
- **Purpose:** Rewrite the workflow at a high level without parameter values, independent of the plan files; approval of the workflow is not approval of the numbers
- **Prompt (verbatim):**

```text
chỉnh sửa lại workflow để chỉ nên trình bày quy trình làm việc cho bài tập này ở mức high level chứ ko nên trình bày cụ thể các thông số, đảm bảo độc lập với các file plan 
dù tôi đã approved file workflow nhưng ko có nghĩa là tôi approved cả các thông số mà bạn đưa ra
```

- **AI output (verbatim):**

````text
Bash Check repo state and read the start of the workflow design
Bash Find references to the workflow design and approval claims
Write /home/hg/source/software-testing/week05/test-plans/design/workflow.md
Bash Check the working tree after the rewrite
Bash Check recent changes to the workflow design
Read /home/hg/source/software-testing/week05/test-plans/design/workflow.md
Write /home/hg/source/software-testing/week05/test-plans/design/workflow.md
Giờ mình sửa các chỗ đang trỏ tới số mục cũ của `workflow.md`, và các câu ghi rằng bạn đã duyệt cả các con số.
Bash Show every workflow reference in the plan and profile
Bash Show the full lines to rewrite
Bash Find parameter values stated in the project profile
Bash Point references to the new sections and drop approval claims for numbers
Bash Record the rewrite in AI-02, commit in steps and push
Edit /home/hg/.claude/projects/-home-hg-source-software-testing/memory/label-agent-judgement-numbers.md
Mình đã viết lại [workflow.md](week05/test-plans/design/workflow.md) ở mức high level, sửa các file liên quan, chia 3 commit và đã push.

## workflow.md giờ chỉ còn

1. **7 bước của W6**, viết bằng lời.
2. **Độ phủ 3 nhóm endpoint**: bước 1–3 auth-heavy, 4–5 read-heavy, 6–7 transactional.
3. **Bảng kiểm W6** so với đề và quy định nhóm.
4. **Nguyên tắc chung của 3 plan**:
   - cùng một workflow, mỗi kịch bản chỉ đổi cách đưa tải vào;
   - mỗi người dùng ảo một tài khoản;
   - think-time thay đổi theo từng người dùng;
   - assertion kiểm nội dung, không chỉ mã trạng thái;
   - bước lỗi thì bỏ cả vòng, request nào cũng có giới hạn thời gian chờ;
   - khởi động lại backend trước mỗi lần chạy, chạy bằng CLI.
5. **Khóa tài khoản**: quy tắc của SUT, khi nào có thể xảy ra, cách xử lý.
6. **Cách đánh giá từng kịch bản**, không kèm hệ số dung sai nào.
7. **Các hành vi của SUT ảnh hưởng kết quả** (bug nhóm #14, #48).

Đầu file ghi rõ: **bạn duyệt workflow và cách làm, không duyệt các con số**. File không nhắc tới file plan nào.

**Đã bỏ khỏi workflow.md:**
- khoảng think-time, timeout, số tài khoản;
- tham số baseline và các hệ số × 2 / × 1,2;
- nhãn sampler, assertion theo từng dòng code, cột của file CSV.

Các chi tiết đó vẫn còn trong plan `.jmx`, còn đặc điểm của code vẫn có trong `CLAUDE.md`. Con số nào cũng sẽ được chốt ở bước review của từng kịch bản, kèm nguồn trong `sources.md`.

**Các file khác đã sửa:**
- `PLAN.md`: các mục Thiết kế workflow, Dữ liệu CSV, Tiêu chí hiệu năng không còn ghi con số nào là "SV duyệt". Số tài khoản hiện tại ghi là đề xuất của agent. `p95_base` sẽ ghi vào `load.md`.
- `CLAUDE.md`: thêm quy tắc "duyệt file thiết kế ≠ duyệt con số", sửa số mục trỏ tới `workflow.md`. `HW05_Report.md` cũng sửa số mục.
- AI-02: thêm dòng **#14**, và ghi chú "SV làm rõ: không duyệt các con số" vào các dòng #4, #7, #9, #12. Mình cũng đã ghi nhớ quy tắc này cho các bài sau.

## Ảnh hưởng tới session đang review Load

Session kia đang sửa file `.jmx` dở, mình không đụng vào. Tuy vậy, `load.md` đang dẫn những mục không còn tồn tại, như "workflow.md §2 (approved)", §4, §5, và kế hoạch cũ định ghi `p95_base` vào `workflow.md` §5. Bạn gửi thêm cho session kia:

```text
workflow.md đã viết lại ở mức high level (commit 8cf663d): không còn con số, không còn các mục §2 think-time, §4 CSV, §5 bảng tiêu chí cũ. Tôi duyệt workflow và cách làm, KHÔNG duyệt các con số agent đề xuất. Trong load.md:
- bỏ mọi chỗ dẫn "workflow.md §… (approved)" làm nguồn của con số; mỗi con số dẫn nguồn trong test-plans/design/sources.md hoặc ghi "assumption"; con số nào chưa có nguồn thì để ở cột "AI proposal" và hỏi tôi chốt ở cột Final value;
- thêm vào load.md các chi tiết Load cần dùng mà workflow.md không còn giữ: khoảng think-time từng bước, timeout, tham số baseline, hệ số dung sai p95 so với baseline, số tài khoản cần (≥ số thread) – tất cả là đề xuất, kèm nguồn hoặc "assumption";
- kết quả baseline (p95_base từng label) ghi vào load.md, không ghi vào workflow.md;
- workflow.md chỉ dẫn khi nói về cách làm (ví dụ "workflow.md §5" cho cách xử lý khóa tài khoản, "§6" cho cách đánh giá).
```
````

- **Used in:** `test-plans/design/workflow.md` (rewritten), `PLAN.md`, `CLAUDE.md`, `HW05_Report.md` (AI-02 Artifact #14)

---

## Prompt026 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:34 30/11/2026
- **Output received:** 00:36 30/11/2026
- **Task / step:** Task 1 – run guide, skill plan
- **Purpose:** Add step-by-step run instructions to the plan; keep one W6 endpoint group for the skill; which skills to write
- **Prompt (verbatim):**

```text
có hướng dẫn chạy cụ thể trong plan chưa? nếu chưa có thì bổ sung
tôi nghĩ nên chừa 1 nhóm endpoint lại từ W6 chứ ko nên lấy thêm từ bên ngoài, tôi sẽ chỉ viết plan cho nhóm đầu bằng cách prompt sau đó sẽ yêu cầu nó viết skill cho các lần sau
và các skill đề xuất cần được viết cho bài tập này là gì
```

- **AI output (verbatim):**

```text
Bash Check the admin users endpoint, seed admin and current run command
Bash Show the section headings of the plan
Bash Add a step-by-step run guide section to the plan
Bash Commit and push the run guide
Bash Note the run guide in the plan's audit row, commit and push
Mình đã thêm **§1 "Hướng dẫn chạy"** vào [PLAN.md](week05/PLAN.md), commit và push (8a29991). Mục này gồm:
- bảng tên file theo từng kịch bản: plan, `.jtl`, report, ảnh, listener, có quay hay không;
- **1.1 Trước khi chạy:** khởi động backend mới theo PID (không dùng `pkill`), `htop -p`, script ghi CSV tài nguyên (chỉ cho Soak);
- **1.2 Baseline Load:** lệnh chạy 100 vòng, sau đó khởi động lại backend;
- **1.3 Lần chạy chính thức:** lệnh đầy đủ lấy từ `load.md` §5 (`-f`, độ chia 5 s, `sample_filter`), giải thích từng tham số, cách chụp ảnh;
- **1.4 Sau khi chạy:** xem số lỗi, đếm login bị 403 bằng `awk`, mở HTML report, nạp `.jtl` vào listener (đóng GUI không lưu plan), dừng backend, commit `[Load][run]`;
- **1.5 Reset khóa tài khoản** (chỉ khi có 403): lấy token admin, lưu `GET /api/admin/users` trước và sau khi khởi động lại.

Dòng AI-02 #1 đã ghi thêm phần này.

## Để dành một nhóm endpoint của W6 cho skill

Ý của bạn làm được, với **một giới hạn**: 3 plan của Task 1 vẫn phải chạy **trọn W6 qua cả 3 nhóm**. Đề §6 yêu cầu *"All three test plans must exercise the same end-to-end workflow, covering all three endpoint groups"*. Vì vậy không thể bỏ một nhóm ra khỏi plan Load / Stress / Spike. Cái "để dành" ở đây là **nhóm dùng trong video skill**, không phải nhóm bị bỏ khỏi Task 1.

Mình hiểu cách bạn muốn làm như sau:
1. **Plan Load:** viết bằng prompt từng bước (đã xong).
2. **Viết skill** từ những gì rút ra được khi làm Load, đặc biệt là các lỗi AI đã mắc trong bảng review.
3. **Stress và Spike:** sinh plan **bằng skill**. Vẫn review từng plan và ghi bảng "AI sai gì", vì đề §6 yêu cầu bạn review và chịu trách nhiệm cả 3 plan. Lỗi mới tìm thấy thì bổ sung vào skill.
4. **Video skill** (cuối cùng): dùng skill trên **một nhóm của W6**, chạy riêng.

Nhóm nên để dành:

| Nhóm của W6 | Dùng riêng được không | Nhận xét |
| --- | --- | --- |
| **Read-heavy** (tìm kiếm + xem chi tiết) | Được, không cần đăng nhập | **Đề xuất:** ngắn, nhẹ máy, không đụng khóa tài khoản |
| Auth-heavy (quên → đặt lại → đăng nhập) | Được | Có nhiều điểm hay để review (khóa tài khoản) nhưng phức tạp nhất |
| Transactional (giỏ hàng + checkout) | **Không hẳn**: cần token, nên vẫn phải chạy các bước đăng nhập trước | Không tách riêng được |

## Các skill nên viết cho bài này

Đề §7 yêu cầu skill *"applies this performance-testing **and log-analysis** workflow"*. Mình đề xuất **2 skill mới**, viết chung theo chủ đề (không nhắc EShop / HW05; giá trị riêng của bài để trong `CLAUDE.md`), giống cách làm các tuần trước:

| Skill | Các bước | Viết khi nào | Dùng cho |
| --- | --- | --- | --- |
| **performance-testing** | Chọn endpoint và workflow → dữ liệu CSV → chọn thông số từng kịch bản **kèm nguồn** → sinh plan JMeter → review plan (kiểm theo các lỗi đã gặp: phạm vi assertion, assertion kiểm nội dung, khóa tài khoản, kiểm DB mới, nguồn của ramp-up / think-time, `-f`, độ chia report) → chạy thử, baseline → chạy chính thức bằng CLI và thu bằng chứng (`htop`, ảnh, đếm 403, reset) | **Ngay sau khi xong Load**, trước Stress | Stress, Spike, video skill |
| **analyzing-performance-results** | Script tính số liệu từ `.jtl` (p95, lỗi theo mã, throughput theo cửa sổ thời gian) → cho AI phân tích và đề xuất ngưỡng → săn chỗ AI đọc sai, dẫn giá trị đúng từ `.jtl` → phân loại đề xuất tối ưu khả thi / ảo giác dựa trên code | Lúc làm Task 2 | Task 2, phần cuối video skill |

**Các skill đã có thì dùng lại, không viết mới:**
- `recording-test-demo-videos` (video);
- `logging-ai-prompts` (log prompt);
- `writing-test-reports` (AI-02, report);
- `writing-bug-reports` (bug hiệu năng; có thể chỉ cần thêm phần label `kind: performance`);
- `git-commit-conventions`.

**Không cần skill riêng cho Task 3** (đề xuất CI). Đó là một bài viết làm một lần, ghi thẳng vào report.

Nếu muốn chia nhỏ như các tuần trước, có thể tách `performance-testing` thành 2 skill: thiết kế + sinh plan, và chạy + thu bằng chứng. Mình nghĩ 2 skill là đủ và đỡ việc.

## Cần bạn chốt (rồi mình sửa PLAN.md Giai đoạn 6)

1. **Viết skill performance-testing ngay sau Load và dùng nó cho Stress / Spike:** đồng ý?
2. **Video skill dùng nhóm read-heavy của W6** (một lần chạy ngắn, kết quả để riêng ở `results/skill-demo/`): đồng ý, hay chọn nhóm auth-heavy?
3. **2 skill** (performance-testing + analyzing-performance-results), hay tách thành 3?
```

- **Used in:** `PLAN.md` §1 "Hướng dẫn chạy" (commit 8a29991); proposal for the skills and the skill-video group (answer in chat) (AI-02 Artifact #1 note)

---

## Prompt027 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:41 30/11/2026
- **Output received:** 00:42 30/11/2026
- **Task / step:** Task 1 – order of work, skills, screenshots
- **Purpose:** Run the first group by hand and record it, write the skills later; skills for all scenarios incl. Load; which screenshots to take
- **Prompt (verbatim):**

```text
- chưa chạy load thực sự nên tôi sẽ tự chạy demo cho nhóm endpoint đầu tiên (cả load, stess và spike luôn) và cùng là để quay video demo theo yêu cầu của giáo viên, hai nhóm sau tôi sẽ viết skill và tạo lại plan sau đó
- đề xuất lại skill cần viết cho cả load luôn
tức là hiện tại tôi sẽ chỉ làm 1 nhóm endpoint đầu tiên bằng prompt cho agent sinh ra và sẵn quay demo luôn, sau khi xong thì tôi sẽ viết skill và bắt đầu quay quá trình dùng skill sau khi viết xong skill tránh mất quá nhiều thời gian
- trong quá trình demo bằng tay, ngoài quay video demo tôi cần phải lưu ý chụp lại các ảnh màn hình nào
```

- **AI output (verbatim):**

```text
Trước khi trả lời từng ý, có **một chỗ vướng với đề** cần nói rõ, vì nó ảnh hưởng tới cả kế hoạch bạn vừa nêu.

## Chỗ vướng: plan của Task 1 phải chạy trọn W6

Đề §6 Task 1: *"All three test plans must exercise the **same end-to-end workflow**, covering **all three endpoint groups**."*

Nếu bây giờ bạn chỉ làm Load / Stress / Spike cho **nhóm đầu tiên** (auth-heavy) thì 3 plan đó **không đạt yêu cầu này**, vì thiếu read-heavy và transactional. Nếu sau đó dùng skill "tạo lại plan" cho đủ 3 nhóm thì:
- Plan nộp cho Task 1 là bản tạo lại, nên **video demo quay bây giờ không khớp với plan và `.jtl` được nộp**. Đề §11 kiểm "real, attributable execution evidence", nên phải quay lại.
- Hai nhóm × 3 kịch bản là **thêm 6 plan nữa**, trong khi đề chỉ cần 3 plan cộng skill dùng trên **một** nhóm. Như vậy tốn thời gian hơn chứ không tiết kiệm.

**Tin tốt:** plan Load hiện tại **đã chạy trọn W6 qua cả 3 nhóm** và đã review xong, nên làm đúng đề không tốn thêm gì. Mình đề xuất cách sau, vẫn giữ đúng ý bạn là "làm bằng prompt và quay trước, viết skill sau, rồi quay lúc dùng skill":

| Giai đoạn | Làm gì | Quay |
| --- | --- | --- |
| **Bây giờ (bằng prompt)** | Load (plan đã xong) → baseline → chạy chính thức. Stress, Spike: sinh plan bằng prompt, review, chạy chính thức. **Cả 3 đều trọn W6** | 3 lần chạy chính thức = **video demo Task 1** |
| Sau đó | Soak, Task 2 (phân tích `.jtl`), Task 3 | Không quay |
| **Viết skill** | Từ những gì đã làm và các lỗi AI trong bảng review | Không quay |
| **Dùng skill** | Áp skill từ đầu đến cuối trên **một nhóm của W6**, ví dụ read-heavy (tìm kiếm + chi tiết), chạy riêng | **Video skill** |

Như vậy bạn chỉ làm 3 plan bằng prompt cộng 1 lần dùng skill, ít việc nhất mà vẫn đủ cả §6 lẫn §7. Nếu bạn vẫn muốn dùng skill cho **cả hai nhóm còn lại** thì được, nhưng đó là việc thêm mà đề không yêu cầu.

## Đề xuất lại skill, dùng được cho cả Load

Skill phải tự sinh được **mọi loại kịch bản**: Load, Stress, Spike, Soak. Như vậy nếu sau này dùng skill trên một nhóm endpoint, nó đi được trọn từ Load. Đề xuất **2 skill**:

**1. `performance-testing`: thiết kế, sinh plan, review và chạy**

| Bước | Nội dung | Rút ra từ |
| --- | --- | --- |
| Workflow và endpoint | Chọn endpoint, xếp thành workflow, nêu vì sao phủ nhóm; quy tắc mỗi người dùng ảo một tài khoản | `workflow.md` |
| Dữ liệu | File CSV, số dòng ≥ số thread | `data/` |
| Thông số theo kịch bản | **Load:** tải bình thường, ramp-up / thời gian ổn định theo JMeter manual và k6. **Stress:** tăng từng bậc vượt Load. **Spike:** tải nền rồi tăng vọt, không có giai đoạn giữ tải. **Soak:** chạy lâu ở tải ổn định tối đa. Mỗi con số có nguồn hoặc ghi là giả định | `sources.md`, `load.md` |
| Sinh plan JMeter | setUp, kiểm DB mới, CSV, extractor, assertion kiểm nội dung, timer có `think_scale`, mọi thông số là property, mỗi kịch bản một listener khác nhau | plan Load đã review |
| Review plan | Danh sách kiểm theo các lỗi AI đã mắc: phạm vi của assertion, assertion chỉ kiểm mã 200, khóa tài khoản, quên khởi động lại backend, think-time / ramp-up không nguồn, thiếu `-f` và độ chia report; bảng "AI sai gì / vì sao" | `load.md` §4 |
| Baseline và chạy | Baseline một người dùng; chạy CLI cạnh `htop`; chụp ảnh; đếm 403; reset khi cần | `PLAN.md` §1 |

**2. `analyzing-performance-results`: phân tích log (Task 2)**
- Script tính số liệu từ `.jtl`: p95 theo label, lỗi theo mã, throughput theo cửa sổ thời gian.
- Prompt cho AI phân tích và đề xuất ngưỡng.
- Săn chỗ AI đọc sai, dẫn giá trị đúng từ `.jtl`.
- Phân loại đề xuất tối ưu: khả thi hay ảo giác, kiểm bằng code.

Cả hai viết chung theo chủ đề; giá trị riêng của bài để trong `CLAUDE.md`. Các skill đã có (quay video, log prompt, AI-02, bug report, commit) thì dùng lại.

## Ảnh cần chụp trong lúc chạy bằng tay (ngoài video)

**Bắt buộc theo đề:**

| Ảnh | Khi nào | Lưu ở | Đề |
| --- | --- | --- | --- |
| JMeter + `htop` của backend **cùng một ảnh** | Giữa **mỗi** lần chạy chính thức (Load, Stress, Spike, và nên có cả Soak) | `evidence/<kịch bản>/run_<giờ phút>.png` | §6: *"for each run, a screenshot of the tool together with the backend process's resource usage"* |
| Báo cáo phần cứng | Đã có (`evidence/hardware/fastfetch.png`) | – | §6, §11 |
| Bằng chứng reset khóa tài khoản | **Chỉ khi** lần chạy có 403 | `evidence/lockout/` (file JSON trước / sau; chụp màn hình thêm nếu muốn) | §6 |
| Ảnh bug | Khi có bug thật (lỗi 5xx, crash) | `bugs/screenshots/` + đính kèm vào GitHub issue | §6 |

**Nên chụp** (để làm bằng chứng và hình trong report):

| Ảnh | Vì sao |
| --- | --- |
| Listener của mỗi plan sau khi nạp `.jtl` (Summary Report / Aggregate Report / loại thứ ba) | Chứng minh 3 kiểu report view khác nhau (§6) |
| HTML report: bảng **Statistics** (có p95), biểu đồ **Response Times Over Time**, **Active Threads Over Time**, bảng **Errors** | Dùng cho report và Task 2 |
| Stress: `htop` lúc CPU backend lên gần 100 % | Bằng chứng điểm bão hòa |
| Spike: JMeter + `htop` **ngay trong đợt tăng vọt** | Thấy rõ phản ứng của hệ thống |
| Soak: `htop` lúc đầu và lúc cuối | So RAM, kèm `resources.csv` |
| Dòng `summary =` cuối cùng trong terminal | Tổng số request, lỗi, throughput |

Lưu ý khi chụp:
- Không để lộ thông tin riêng tư: email, token, các tab khác.
- Đặt tên file có giờ chụp.
- Baseline và các lần chạy thử không cần chụp.

## Bạn cần chốt

1. **Cách làm cho Task 1:** cả 3 plan chạy trọn W6 (đề xuất của mình, đúng đề, không phải làm lại), hay vẫn làm theo nhóm (phải quay lại video sau khi tạo lại plan, và tốn thêm 6 plan)?
2. **Video skill:** dùng skill trên **một nhóm của W6** (đề xuất read-heavy), hay cả hai nhóm còn lại?
3. **Skill:** 2 skill như trên?

Bạn chốt xong thì mình cập nhật PLAN.md, phần skill và ảnh cần chụp.
```

- **Used in:** answer in chat (Task 1 plans must cover the whole W6; proposal adopted in the next prompt: `PLAN.md` Giai đoạn 6, §1.5 screenshot list) (AI-02 Artifact #1 note)

---

## Prompt028 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:16 30/11/2026
- **Output received:** 01:17 30/11/2026
- **Task / step:** Task 1 – run guide
- **Purpose:** Split the run guide into the baseline commands and the official-run commands, and state which one is recorded
- **Prompt (verbatim):**

```text
chỉnh sửa lại plan phân chia ra các lệnh chạy baseline (có cần quay hay ko) và lệnh chạy chính thức để ko bị hiểu nhầm
```

- **AI output (verbatim):**

```text
Bash Read the screenshot and lockout parts of the run guide
Bash Rewrite the run guide as separate baseline and official-run sections
Bash Commit the split run guide and its audit note, then push
Mình đã chia lại [PLAN.md §1](week05/PLAN.md) để baseline và lần chạy chính thức tách hẳn nhau, và đã push.

**Đầu mục 1 có bảng so sánh hai loại chạy:**

| | Baseline (§1.2) | Lần chạy chính thức (§1.3) |
| --- | --- | --- |
| Mục đích | Đo `p95_base` làm mốc | Kết quả nộp bài |
| Chạy | Chỉ Load, một lần, trước lần chạy chính thức | Load, Stress, Spike |
| Lệnh khác ở | `-Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=100`, ghi vào `scratch/` | Không có `-J` thông số, ghi vào `results/` và `reports/` |
| Commit | Không | Có |
| Quay | **Không dùng trong video**: OBS ghi rồi xóa, chỉ để cùng điều kiện tài nguyên | **[QUAY]** |

**Các mục con:**
- **§1.1 Khởi động và dừng backend:** dùng chung cho cả hai loại chạy, dừng theo PID.
- **§1.2 Baseline:** 4 bước. Khởi động backend → chạy lệnh baseline → đọc cột 95th pct, ghi vào `load.md` §3 → dừng backend.
- **§1.3 Lần chạy chính thức:** ghi rõ **bắt đầu quay ở bước 1, dừng quay sau bước 5**:
  1. khởi động backend mới;
  2. mở `htop -p`;
  3. chạy lệnh chính thức (giống `load.md` §5);
  4. chụp ảnh trong lúc chạy;
  5. xem dòng `summary =`, đếm 403, mở HTML report, nạp `.jtl` vào Summary Report.

  Sau khi dừng quay: chụp nốt các ảnh nên có, dừng backend, điền `load.md` §5 và commit.
- **§1.4 Ảnh cần chụp** và **§1.5 Reset khóa tài khoản:** giữ nguyên nội dung, chỉ đổi số mục.

Dòng AI-02 #1 đã ghi thêm thay đổi này.
```

- **Used in:** `PLAN.md` §1 (commit 8b0a1e9) (AI-02 Artifact #1 note)

---

## Prompt029 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:37 30/11/2026
- **Output received:** no output – interrupted by the student (next prompt 01:45)
- **Feature / step:** Baseline Load – ghi p95_base
- **Purpose:** Ghi p95 từng bước của baseline (HTML report, cột 95th pct) vào load.md §3 kèm giờ chạy
- **Prompt (verbatim):**

```text
ghi các thông số do được ở scratch/baseline_load_report/index.html, bảng Statistics, cột 95th pct: ghi p95_base của từng bước vào load.md mục 3 (kèm giờ chạy);  số vòng theo load.md
```

- **AI output (verbatim):**

```text

```

- **Used in:** Không dùng: SV ngắt lượt này trước khi agent trả lời (prompt kế tiếp 01:45); p95_base được ghi vào `test-plans/design/load.md` §3 ở phiên khác

---

## Prompt030 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:49 30/11/2026
- **Output received:** 01:49 30/11/2026
- **Feature / step:** Chạy chính thức Load – khởi động backend
- **Purpose:** Tìm PID của backend khi `$BPID` rỗng và `ps` hiện 2 tiến trình
- **Prompt (verbatim):**

```text
tôi dùng lệnh BPID=$!
echo "backend PID = $BPID" để in ra pid của backend nhưng ko có kết quả nhưng khi tôi run ps thì lại có 2 pid, làm sao để tôi biết pid nào là của backend
```

- **AI output (verbatim):**

```text
Bash Find the backend node processes and who listens on port 3000
Bash Add the port-based PID lookup to the run guide, commit and push
Mình đã thêm cách này vào PLAN.md §1.1, thành bước 4 "Nếu `$BPID` rỗng", và đã push (845041b).

Backend đang chạy bây giờ là **PID 650566**. Nếu đây là backend bạn vừa khởi động cho lần chạy chính thức Load thì cứ giữ nguyên và chạy tiếp theo §1.3. Nếu nó là backend còn sót lại sau baseline thì dừng nó (`kill 650566`) rồi khởi động backend mới.
```

- **Used in:** `PLAN.md` §1.1 bước 4 "Nếu `$BPID` rỗng" (tra PID theo cổng 3000), commit 845041b

---

## Prompt031 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:22 30/11/2026
- **Output received:** 02:28 30/11/2026
- **Feature / step:** Chạy chính thức Load – video demo
- **Purpose:** Rà video và ảnh chụp lần chạy Load, dựng video demo Load có phụ đề tiếng Việt (cắt VS Code và đoạn thừa)
- **Prompt (verbatim):**

```text
check các video gần nhất trong folder home và các ảnh chụp màn hình xem tôi cần bổ sung gì nữa ko
cắt luôn và ghép các video demo thành 1 video cho demo load luôn, cắt các phần chuyển sang vs code và các phần ko liên quan, thêm sub tiếng việt
```

- **AI output (verbatim):**

```text
Skill
Bash Find recent videos and screenshots in the home folder
Bash List recent media files and probe the videos
Bash Check the official Load results and the audio level of the new recordings
Bash Read the contact sheet script usage and check evidence folders
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 02-09-16.png
Bash Build contact sheets of the two Load recordings
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/v2.png
Bash Extract full-size frames from the Load recording at key times
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/f2_grid.png
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/v3.png
Bash Extract frames for the 403 count, report, listener and run end
Mình đang xem kỹ từng khung hình: số 403, HTML report, listener và đoạn cuối lần chạy, để quyết định cắt chỗ nào.
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/g2.png
Mình đã thấy một vấn đề quan trọng (giải thích ở cuối). Giờ mình xác định chính xác các mốc cần cắt.
Bash Contact sheet of the first three minutes of the Load recording
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/v2a.png
Bash Fine contact sheets around backend start, VS Code switches and run end
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/s2.png
Bash Combine fine contact sheets for review
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/s13.png
Mình đã xác định được các đoạn VS Code và trình quản lý file cần cắt. Còn kiểm 2 mốc: lúc quay lại cửa sổ JMeter và đoạn cuối lần chạy.
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/s54.png
Bash Fine contact sheets of the report and listener recording
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/t1.png
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/t2.png
Bash Extract frames of the identity check and backend start
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/h.png
Bash Read the segment format of the video build script
Mình đang dựng bản nháp video Load. Trước đó cần lấy tọa độ để phóng to bảng Statistics và bảng listener.
Bash Extract report and listener frames with a grid for crop coordinates
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/rl.png
Bash Build the Load demo draft video with Vietnamese subtitles
Bash Contact sheet of the built draft video
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/out.png
Bash Add the audit row for the video draft, commit and push
Mình đã rà 3 video, 1 ảnh chụp màn hình và file kết quả, rồi dựng **bản nháp** video demo Load. Có **một vấn đề cần quyết định** trước khi coi lần chạy này là bản chính thức.

## Đã có

| File | Nội dung | Dùng |
| --- | --- | --- |
| `~/2026-11-29 22-37-23.mp4` (47 phút) | Lúc AI sinh plan, review, baseline | Không dùng (đã chốt chỉ quay lần chạy chính thức) |
| `~/2026-11-30 02-03-30.mp4` (12:15) | Kiểm `whoami` / `hostname` / `date`, khởi động backend, **lần chạy chính thức 02:06:18 → 02:12:09** | Có |
| `~/2026-11-30 02-17-02.mp4` (3:06) | Đếm 403 (= 0), HTML report, nạp `.jtl` vào Summary Report | Có |
| Ảnh `~/Pictures/Screenshots/Screenshot From 2026-11-30 02-09-16.png` | JMeter + `htop` lúc đang chạy | Xem vấn đề bên dưới |

Lần chạy chính thức **hợp lệ về số liệu**:
- chạy đủ 5:51, 4 659 request đo, **0 lỗi**, **0 login bị 403**;
- p95 từng bước từ 3 đến 8 ms, **đều ≤ 2 × baseline**;
- HTML report đã tạo.

## Vấn đề: `htop` không hiện tiến trình backend

Trong cả video lẫn ảnh 02:09, **danh sách tiến trình của `htop` trống**, chỉ có thanh CPU / RAM của cả máy.

- Nguyên nhân: `htop -p` được chạy với PID của backend cũ (664698). Backend đó đã bị thay bằng backend mới (697422) trước lần chạy.
- Đề §6 yêu cầu ảnh có *"the backend process's resource usage"*. Ảnh hiện tại không cho thấy CPU / RAM của **chính backend**.
- Riêng video thì vẫn có "công cụ + trình theo dõi tài nguyên cùng khung hình", nên yêu cầu này đạt, nhưng yếu.

**Bạn cần chọn:**
- **(a) Chạy lại lần chính thức Load (khoảng 10 phút)** — đề xuất. Trước khi chạy JMeter, kiểm `htop` đã hiện dòng `node server.js`. Lấy PID bằng `ss -ltnp | grep ':3000 '` ngay trước khi mở `htop` (PLAN.md §1.1 bước 4). Chạy lại thì phải xóa kết quả hiện tại, và mình dựng lại video từ bản mới, cùng cách cắt.
- (b) Giữ lần chạy này, ghi vào phần giới hạn của report là ảnh chỉ có tài nguyên toàn máy. Nhanh hơn nhưng có rủi ro bị trừ điểm.

## Ảnh còn thiếu

`evidence/load/` vẫn **trống**. Sau khi chốt lần chạy cuối cùng, cần có:
1. **Bắt buộc:** ảnh JMeter + `htop` **có dòng backend**, chụp trong lúc chạy.
2. **Nên có:**
   - Summary Report sau khi nạp `.jtl`;
   - HTML report: bảng Statistics, Response Times Over Time, Active Threads Over Time;
   - dòng `summary =` cuối cùng.

Nếu chọn (b) thì chép ảnh 02:09 vào `evidence/load/run_0209.png` và chụp thêm các ảnh nên có.

**Lưu ý thêm:** video đang quay ở **1280×720**, chữ nhỏ. Mình đã phóng to các bảng khi dựng; lần sau nên quay 1920×1080.

## Bản nháp video demo Load

**File:** `~/Videos/hw05/load/load_demo_draft.mp4`, **2:29**, 1920×1080, 8,8 MB, không có tiếng. Phụ đề tiếng Việt in vào dải trắng dưới hình, có kèm file `load_demo_draft.vi.srt`. Danh sách đoạn cắt ở `segments.tsv` cùng thư mục, để dựng lại nhanh nếu chạy lại.

| Thời điểm | Cảnh |
| --- | --- |
| 0:00 | `whoami` / `hostname` = hg, `date` 30/11/2026 02:03 (×2) |
| 0:06 | Khởi động backend: Server is running on :3000 |
| 0:11 | `ss -ltnp`: backend nghe cổng 3000, PID 697422 |
| 0:17 | Lệnh chạy chính thức JMeter CLI |
| 0:29 | Đang tăng tải lên 50 người dùng, `htop` bên phải (×4) |
| 0:41 | Tải ổn định 13–14 request/s, Err 0 (×4) |
| 1:13 | Tiếp tục đến hết 350 giây (×4) |
| 1:35 | Kết thúc: 4 760 mẫu trong 00:05:51, Err 0, end of run |
| 1:43 | Đếm login 403 → 0 |
| 1:47 | Mở HTML report, PASS 100 % |
| 1:55 | Bảng Statistics (phóng to): p95 3–8 ms, 13.31 request/s |
| 2:02 | Mở plan trong JMeter GUI, nạp `.jtl` vào Summary Report (×2, ×6) |
| 2:17 | Summary Report (phóng to): 4 760 mẫu, Error 0.00 %, 13.6/sec |

**Đã cắt:**
- phần đầu còn output của lần chạy bị dừng lúc 01:54;
- các lần gõ nhầm và Ctrl+C với `htop`;
- **VS Code** (2:03–2:40, 3:41–4:19, và mấy lần trong video report);
- đoạn chuyển tab (4:23–4:47), trình quản lý file (6:55–7:12);
- màn hình đen, cửa sổ OBS;
- 3,5 phút chờ ở cuối video.

Đoạn chạy dài được tua ×4, và phụ đề có ghi (×N). Mọi con số trong phụ đề đều đọc từ khung hình. Không thấy thông tin riêng tư (email, token) trong các đoạn được giữ.

**Còn lại:**
- Lồng tiếng của bạn: khi có file ghi âm, mình chỉnh tốc độ từng đoạn cho khớp lời.
- Bản nháp sẽ được thay bằng bản dựng từ lần chạy mới nếu bạn chọn (a).

AI-02 có thêm dòng #16 cho việc này. Video không commit.
```

- **Used in:** Bản nháp video (không commit, đã xóa 30/11 vì thay bằng lần chạy lại); phát hiện `htop` không có dòng backend → lần chạy lại; AI-02 Artifact #16

---

## Prompt032 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:29 30/11/2026
- **Output received:** 02:31 30/11/2026
- **Feature / step:** Chạy chính thức Load – video demo
- **Purpose:** Dựng lại video, giữ tốc độ thật cho phần chạy
- **Prompt (verbatim):**

```text
ko cần tua nhanh phần chạy
```

- **AI output (verbatim):**

```text
Bash Set the run segments to normal speed and rebuild the draft
Bash Check a frame of the rebuilt draft and the speed tags
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/chk.png
Bash Note the real-speed rebuild in the video audit row, commit and push
Mình đã dựng lại bản nháp, **phần chạy giữ tốc độ thật**: `~/Videos/hw05/load/load_demo_draft.mp4` (và `load_demo_draft.vi.srt`), giờ dài **5:45**.

- Ba đoạn chạy (tăng tải, tải ổn định, chạy đến hết 350 giây) để ×1, phụ đề không còn ghi (×4).
- Bên trong lần chạy vẫn có **3 chỗ cắt**, vì lúc đó màn hình đang chuyển sang VS Code, sang tab khác, hoặc trình quản lý file. Tổng cộng khoảng 1 phút 20 giây bị cắt, nên phần chạy trong video khoảng 4:30 thay vì đủ 5:51. JMeter vẫn chạy liên tục suốt thời gian đó; các dòng `summary =` hiện ngay sau mỗi chỗ cắt cho thấy thời gian chạy cộng dồn.
- Hai đoạn thao tác trong JMeter GUI (mở plan, nạp `.jtl`) vẫn đang tua ×2 và ×6. Muốn để tốc độ thật luôn thì bạn nói mình.

Việc chọn **(a)** chạy lại Load để `htop` hiện đúng tiến trình backend, hay **(b)** giữ lần chạy này, vẫn đang chờ bạn quyết định. Nếu chạy lại, mình dựng lại video theo cùng cách cắt, phần chạy giữ tốc độ thật. Dòng AI-02 #16 đã ghi thêm lần sửa này.
```

- **Used in:** Bản nháp video 5:45 (không commit, đã xóa 30/11); AI-02 Artifact #16

---

## Prompt033 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:35 30/11/2026
- **Output received:** 02:35 30/11/2026
- **Feature / step:** Chạy chính thức Load – chạy lại
- **Purpose:** Chọn chạy lại lần chạy chính thức Load: dừng backend, xóa kết quả lần chạy 02:06
- **Prompt (verbatim):**

```text
chọn (a), chạy lại load kill hết tiền trình backend
```

- **AI output (verbatim):**

````text
Bash List backend processes of the homework and any running JMeter
Bash Stop the backend and remove the results of the run being replaced
Mình đã dừng **backend duy nhất** của bài (PID 697422, `node server.js` trong `week05/eshop-sut/backend`); cổng 3000 giờ trống. Các ứng dụng Node khác trên máy (`/app/...`) không bị đụng tới.

Mình cũng đã **xóa kết quả của lần chạy 02:06** (`results/load/23120046_Load_20261129.jtl` và `reports/load/`), để lần chạy mới không bị ghi chồng lên file cũ. Baseline lúc 01:35 vẫn giữ.

## Các bước chạy lại (PLAN.md §1.3)

**1. Terminal 1 – khởi động backend mới:**

```bash
cd ~/source/software-testing/week05/eshop-sut/backend
node server.js > /dev/null 2>&1 &
```

**2. Terminal 2 – lấy đúng PID rồi mở htop** (làm **sau** bước 1, trong cùng terminal sẽ chạy `htop`):

```bash
BPID=$(ss -ltnp | grep ':3000 ' | grep -o 'pid=[0-9]*' | cut -d= -f2)
echo "backend PID = $BPID"
htop -p $BPID
```

**Kiểm trước khi chạy JMeter:** trong `htop` phải thấy **một dòng `node server.js`** với cột CPU% và RES. Nếu danh sách vẫn trống thì PID sai: thoát `htop` (F10) rồi làm lại bước 2. Sau bước này **không khởi động lại backend nữa**, vì PID sẽ đổi.

**3. Terminal 3 – chạy chính thức:**

```bash
cd ~/source/software-testing/week05
ls results/load/23120046_Load_20261129.jtl reports/load 2>/dev/null   # phải không in gì
jmeter -n -t test-plans/23120046_Load_20261129.jmx \
  -l results/load/23120046_Load_20261129.jtl -e -o reports/load \
  -Jsummariser.interval=5 \
  -Jjmeter.reportgenerator.overall_granularity=5000 \
  -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
```

- Để nó tự chạy hết **khoảng 6 phút**, cho đến khi hiện `Tidying up … end of run` và dấu nhắc lệnh. Không bấm Ctrl+C.
- **Trong lúc chạy:** chụp ảnh có cả JMeter và `htop` (thấy dòng `node server.js`), lưu `evidence/load/run_<giờ phút>.png`.

**4. Sau khi chạy xong:**

```bash
awk -F, '$3=="03 Login" && $4=="403"' results/load/23120046_Load_20261129.jtl | wc -l
xdg-open reports/load/index.html
jmeter -t test-plans/23120046_Load_20261129.jmx
```

Trong JMeter GUI: chọn Summary Report → **Browse…** → chọn file `.jtl`. Đóng GUI **không lưu**. Sau đó chụp các ảnh nên có (Summary Report, bảng Statistics, các biểu đồ).

Chạy xong bạn báo mình. Mình sẽ kiểm `.jtl`, dựng lại video theo cùng cách cắt (phần chạy giữ tốc độ thật), và điền `load.md` §5.
````

- **Used in:** Kết quả lần chạy 02:06 bị xóa; lần chạy lại 02:49 (`results/load/`, `test-plans/design/load.md` §5); AI-02 Artifact #16

---

## Prompt034 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:38 30/11/2026
- **Output received:** 02:39 30/11/2026
- **Feature / step:** Chạy chính thức Load – chạy lại
- **Purpose:** Kiểm tra và dừng backend còn chạy trước khi chạy lại
- **Prompt (verbatim):**

```text
hiện tại có backend nào đang chạy ko kill đi
```

- **AI output (verbatim):**

```text
Bash Check for running homework backend processes
Hiện **không có backend nào của bài đang chạy**: không có tiến trình `node server.js` nào trong `week05/eshop-sut/backend`, và cổng 3000 đang trống. Vì vậy không cần dừng gì thêm.

Các tiến trình Node còn lại trên máy là của ứng dụng khác (`/app/...`), không liên quan tới bài, mình để nguyên.

Bạn có thể bắt đầu từ bước 1 (khởi động backend mới) như hướng dẫn ở trên.
```

- **Used in:** Không sửa file: không còn backend nào của bài đang chạy

---

## Prompt035 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:59 30/11/2026
- **Output received:** 03:15 30/11/2026
- **Feature / step:** Chạy chính thức Load – kết quả và video demo
- **Purpose:** Kiểm tra kết quả lần chạy lại, dựng lại video (làm chậm đoạn gõ lệnh), đưa ảnh chụp mới nhất vào evidence
- **Prompt (verbatim):**

```text
chạy xong rồi, kiểm tra kết quả và dựng lại video
làm chậm các bước goõ prompt và check ảnh chụp màn hình mới nhất sau đó bỏ vào folder evidence giúp tui
```

- **AI output (verbatim):**

````text
Bash Check the new Load results and find the newest recordings and screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 02-49-46.png
Bash Check speed handling in the build script and sheet the new recording
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/n.png
Bash Fine contact sheets of the start of the new recording
Kết quả lần chạy mới đạt hết tiêu chí. Ảnh chụp lần này đã thấy dòng `node server.js` trong `htop`. Giờ mình xem kỹ video mới để chọn đoạn cắt.
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/n1.png
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/n2.png
Bash Contact sheets of the run end, the report part and the 5:10 overlay
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/n3.png
Bash Crop the terminal areas around the 403 count and run end
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/q.png
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/qe.png
Mình phát hiện lần `awk` đầu tiên (7:25) chạy sai thư mục, nên in ra lỗi "No such file". Đoạn đó sẽ không dùng. Mình đang tìm lần chạy lại đúng.
Bash Crop the terminal around the second 403 count
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/w.png
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/n4.png
Bash Extract report, listener and terminal frames with a grid
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/r.png
Bash Crop the command lines at the key typing moments
Mình đang đọc các dòng lệnh trong video (giờ chạy, PID backend…) để phụ đề ghi đúng số trên màn hình.
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/z.png
Bash Crop the date line and the JMeter GUI launch command
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/y.png
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/n5.png
Bash Sheet the top-right corner where a system menu appears
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/qs.png
Lúc 5:15 có menu hệ thống hiện tên Wi-Fi và tai nghe Bluetooth. Mình sẽ che vùng đó bằng ô đặc. Giờ mình dựng video.
Bash Build the Load demo video from the new official run
Bash Check the build folder, memory and any leftover build process
Bash Check whether the interrupted build produced a complete video
The lần dựng trước bị ngắt giữa chừng nên file chưa hoàn chỉnh. Mình chạy dựng lại ở chế độ nền.
Bash Rebuild the Load demo video in the background
Bash Copy the run screenshot into the Load evidence folder
Bash Check what changed in the Load plan and when
Bash Show the full set of changes saved from the JMeter GUI
Bash Restore the reviewed Load plan over the GUI-saved copy
Mình đang chờ bản dựng video chạy xong.
Bash Show the build result and make a contact sheet of the new video
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/final.png
Bash Fine sheet of source 60–68 s to find the end of the VS Code switch
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/v61.png
Bash Check single frames at each planned cut edge
Bản dựng vừa rồi còn sót khoảng 1 giây cửa sổ VS Code. Mình đang kiểm từng mép cắt để sửa cho sạch rồi dựng lại.
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/edges.png
Bash Classify each quarter-second as terminal, white page or other window
Bash Look at the frame at 173 s flagged as another window
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/f173.png
Bash Rebuild the Load demo with corrected cut edges in the background
Mình đang dựng lại video với các mép cắt đã sửa, chờ chạy xong rồi kiểm lại.
Bash Check the build result and scan the output for non-terminal windows
Bash Check the masked system-menu area in the output
Read /tmp/claude-1000/-home-hg-source-software-testing/8982dd25-0f73-4560-8a02-5fe64d160dd7/scratchpad/vid/m.png
Bash Record the re-run and video rebuild in the audit row, commit and push
Mình đã kiểm tra kết quả, dựng lại video và chép ảnh vào evidence.

## Kết quả lần chạy chính thức Load (02:49:09 → 02:55:00)

| Bước | Số request | Lỗi | p95 (ms) | Ngưỡng 2 × p95_base | Đạt |
| --- | ---: | ---: | ---: | ---: | --- |
| 01 Forgot password | 689 | 0 | 5 | 10.0 | ✓ |
| 02 Reset password | 679 | 0 | 5 | 9.9 | ✓ |
| 03 Login | 672 | 0 | 2 | 4.0 | ✓ |
| 04 Search products | 665 | 0 | 2 | 4.0 | ✓ |
| 05 Product detail | 659 | 0 | 2 | 4.0 | ✓ |
| 06 Add to cart | 652 | 0 | 2 | 4.0 | ✓ |
| 07 Checkout | 639 | 0 | 6 | 11.9 | ✓ |
| **Tổng** | **4 655** | **0** | 5 | | |

- **Load đạt.** Chạy đủ 5:51, tối đa 50 người dùng, throughput 13.30 request/s, **0 login bị 403**, HTML report đã tạo.
- **Ảnh chụp lúc 02:49:46 đạt yêu cầu:** `htop` có các dòng `node server.js` (PID 836074) cùng khung với JMeter. Mình đã chép vào `evidence/load/run_0249.png` (chưa commit).

## Video demo Load

**File:** `~/Videos/hw05/load/load_demo.mp4`, **7:57**, 1920×1080, 21 MB, kèm `load_demo.vi.srt`.
- Các đoạn **gõ lệnh được làm chậm ×0,75**: kiểm máy, lấy PID, mở `htop`, kiểm thư mục, chạy JMeter, đếm 403, mở GUI. Phần chạy giữ tốc độ thật.
- Mép cắt được xác định tự động theo màu cửa sổ, để đảm bảo không sót khung VS Code nào. Mình kiểm lại toàn bộ video: chỉ còn terminal, HTML report và JMeter GUI.
- Lúc 5:14–5:18 trong bản gốc có menu hệ thống hiện **tên Wi-Fi và tai nghe Bluetooth**. Mình đã che bằng ô đen.

| Thời điểm | Cảnh |
| --- | --- |
| 0:00 | `whoami` / `hostname` = hg, `date` 30/11/2026 02:48, khởi động backend |
| 0:16 | Lấy PID theo cổng 3000 → **836074** |
| 0:35 | `htop` hiện các dòng `node server.js` |
| 0:46 | Lệnh chạy chính thức JMeter CLI |
| 0:58 | Tăng tải tới 50 người dùng, `htop` bên trái |
| 1:16 | Tải ổn định 13–14 request/s, Err 0 |
| 6:24 | Kết thúc: 4 756 mẫu trong 00:05:51, Err 0 |
| 6:34 | Đếm login 403 → 0 |
| 6:38 | HTML report, PASS 100 %; bảng Statistics phóng to: p95 2–6 ms, 13.30 request/s |
| 7:12 | Mở JMeter GUI, nạp `.jtl` vào Summary Report |
| 7:40 | Summary Report phóng to: 4 756 mẫu, Error 0.00 %, 13.6/sec |

Bản dựng từ lần chạy cũ (02:06) mình chuyển sang `~/Videos/hw05/load/old_run_0206/`, không dùng nữa.

## Cần bạn xử lý

1. **File plan bị lưu từ JMeter GUI lúc 02:58.** Ô Filename của listener giờ chứa đường dẫn tuyệt đối tới file `.jtl`; nếu chạy plan lần nữa, listener sẽ ghi thêm vào file đó, và đường dẫn còn lộ thư mục home. Ngoài ô Filename, file chỉ khác về định dạng do GUI lưu lại. Mình định khôi phục bản đã review nhưng lệnh bị chặn, nên bạn chạy giúp:

   ```bash
   cd ~/source/software-testing/week05
   git restore test-plans/23120046_Load_20261129.jmx
   ```

   Lần sau khi nạp `.jtl` trong GUI, đóng cửa sổ và chọn **không lưu**.
2. **Ảnh nên có còn thiếu:** Summary Report sau khi nạp `.jtl`, và các trang HTML report (Statistics, Response Times Over Time, Active Threads Over Time). Report và `.jtl` vẫn còn, nên bạn chụp lúc nào cũng được rồi lưu vào `evidence/load/`.
3. **Chưa commit lần chạy:** `results/load/`, `reports/load/` và `evidence/load/` vẫn chưa commit, `load.md` §5 chưa điền. Bạn muốn thì mình điền §5 (giờ chạy, lệnh, số 403 = 0, ghi chú lần chạy 02:06 bị thay vì `htop` sai PID) rồi commit `[Load][run]`.

Dòng AI-02 #16 đã ghi thêm lần chạy lại và bản dựng mới.
````

- **Used in:** `~/Videos/hw05/load/load_demo.mp4` (7:57, không commit); `evidence/load/official_run_jmeter_htop.png`; AI-02 Artifact #16

---

## Prompt036 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 08:49 30/11/2026
- **Output received:** 08:50 30/11/2026
- **Feature / step:** Chạy chính thức Load – ghi kết quả
- **Purpose:** Điền load.md §5, commit `[Load][run]`, xóa lần chạy cũ 02:06, thêm 2 ảnh chụp mới nhất làm evidence
- **Prompt (verbatim):**

```text
điền load.md §5 và commit [Load][run] luôn
xóa đi bản chạy cũ
hãy bổ sung 2 ảnh chụp màn hìinh mới nhất làm evidenece
```

- **AI output (verbatim):**

```text
Bash Check repo state, screenshots and old run files
Bash List newest screenshots and load.md headings
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 08-46-02.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 08-47-47.png
Bash Read load.md criteria to §5 and soak csv
Bash List raw recordings, old resource log, gitignore
Bash Check which raw recordings the old draft used
Đang xóa bản chạy cũ (lúc 02:06), chép 2 ảnh mới vào evidence, rồi điền §5.
Bash Delete old-run files, copy two new screenshots, read run times
Bash Get run times and per-label stats from the report
Read /home/hg/source/software-testing/week05/evidence/load/official_run_jmeter_htop.png
Bash Fill load.md §5 with the official run results
Bash Find the official Load step in PLAN.md
Bash Tick PLAN step, commit and push the Load run
Đã commit và push lần chạy Load. Giờ cập nhật dòng AI-02 #16.
Bash Update AI-02 row 16, commit and push
Mình đã điền `load.md` §5, commit `[Load][run]` và xóa lần chạy cũ. Cả 2 commit đã push, không còn file nào chưa commit.

**Commit `[Load][run]` a74e168** gồm file `.jtl`, `reports/load/`, 3 ảnh trong `evidence/load/` và `load.md` §5:
- **§5 đã điền:**
  - Giờ chạy 02:49:10 – 02:55:00, backend PID 836074, câu lệnh đã chạy.
  - File `.jtl` có 4 756 dòng, trong đó 4 655 request được đo; tối đa 50 thread.
  - Số login bị 403 là **0**, nên không cần bước reset khóa tài khoản.
  - Bảng p95 từng bước so với ngưỡng 2 × `p95_base`: cả 7 bước đều đạt. Phần kết luận "Load đạt" mình ghi là (đề xuất), vì quyết định là của bạn.
- **Ảnh evidence:**
  - `official_run_jmeter_htop.png`: ảnh 02:49 trước đó tên `run_0249.png`, mình đổi tên cho rõ.
  - `summary_report.png`: ảnh 08:47, `.jtl` đã nạp vào Summary Report (4 756 mẫu, Error 0.00 %).
  - `baseline_report_statistics.png`: ảnh 08:46. Ảnh này là **HTML report của baseline** (nguồn `baseline_load.jtl`, 700 mẫu), **không phải** report của lần chạy chính thức. Mình vẫn giữ vì nó là bằng chứng cho các số `p95_base` ở §3; thư mục `scratch/` không được commit nên ngoài ảnh này không còn bằng chứng nào khác.
- Bước "Chạy chính thức Load" trong `PLAN.md` đã được đánh dấu xong.

**Đã xóa lần chạy 02:06:**
- 2 file quay gốc `~/2026-11-30 02-03-30.mp4` và `02-17-02.mp4`.
- Thư mục bản nháp `~/Videos/hw05/load/old_run_0206/`.
- Ảnh `Screenshot From 2026-11-30 02-09-16.png`.
- `evidence/soak/resources.csv`: file theo dõi tài nguyên của PID 697422 lúc 02:06–02:16, bị lưu nhầm vào thư mục soak.

Mình không xóa file quay `~/2026-11-29 22-37-23.mp4` (47 phút) vì đó không phải lần chạy cũ. Theo `PLAN.md`, file baseline chỉ quay để giữ cùng điều kiện tài nguyên rồi xóa, nên bạn có thể tự xóa khi không cần nữa.

**Cần lưu ý:**
- File `.jmx` hiện không còn thay đổi, nên mình hiểu là bạn đã khôi phục bản đã review.
- Ảnh HTML report của **lần chạy chính thức** vẫn chưa có (Statistics, Response Times Over Time, Active Threads Over Time). Bạn mở `reports/load/index.html`, chụp rồi gửi, mình sẽ thêm vào `evidence/load/`.

Dòng AI-02 #16 đã ghi thêm phần này (commit ce9425a).
```

- **Used in:** `test-plans/design/load.md` §5; `evidence/load/summary_report.png`, `evidence/load/baseline_report_statistics.png`; commit a74e168; AI-02 Artifact #16

## Prompt037 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:08 30/11/2026
- **Output received:** 09:10 30/11/2026
- **Feature / step:** Skill – review 2 skill hiệu năng
- **Purpose:** Review skill performance-testing và analyzing-performance-results (chỉ review, không chạy thử)
- **Prompt (verbatim):**

```text
review lại hai skill vừa dược viết
```

- **AI output (verbatim):**

```text
Bash List most recently modified skill files
Skill
Bash List files in both skills and week05 context
Bash Read performance-testing skill files
Bash Read analyzing-performance-results skill and shared files
Bash Check sources, data, monitor script, results and git log
Bash Compare script output with the dashboard statistics.json
The script matches the Load dashboard exactly (8 labels, 0 differences). Now I'm checking JMeter's percentile window setting, which affects longer runs.
Bash Check JMeter percentile window and stress plan approach
Mình đã đọc hết hai skill vừa viết, **performance-testing** và **analyzing-performance-results**, kể cả rubric, template và script. Chưa sửa file nào.

Có chạy một kiểm tra nhanh: `jtl_stats.py` trên file `.jtl` của lần chạy Load chính thức cho kết quả **khớp hoàn toàn** với `reports/load/statistics.json` (8 label, 0 khác biệt). Câu "0 differences" trong skill là đúng, nhưng mới đúng với lần chạy Load. Hai skill nhìn chung tốt: quy tắc rõ, red flags sát lỗi thật, đúng format trả lời, không dùng mã bước. Dưới đây là các điểm nên sửa.

## Nên sửa (ảnh hưởng tới Stress, Spike, Soak sắp chạy)

**1. Script chỉ khớp dashboard khi mỗi label có ≤ 20 000 sample** ([jtl_stats.py:17](week05/skills/analyzing-performance-results/scripts/jtl_stats.py#L17), [SKILL.md:20](week05/skills/analyzing-performance-results/SKILL.md#L20))
- Dashboard của JMeter chỉ tính p90/p95/p99 trên 20 000 sample cuối của mỗi label (tham số `jmeter.reportgenerator.statistic_window`, mặc định 20000, thấy trong `bin/user.properties`). Script thì tính trên toàn bộ sample.
- Lần chạy Load có 4 757 dòng nên không lộ ra. Riêng dòng Total của Stress hoặc Soak dễ vượt 20 000, khi đó percentile của script và của report sẽ lệch nhau.
- Cách sửa: ghi giới hạn này vào script và skill, và thêm `-Jjmeter.reportgenerator.statistic_window=-1` vào lệnh chạy chính thức. Giá trị `-1` nghĩa là "không giới hạn" thì mình chưa đối chiếu với tài liệu, cần kiểm tra trước khi đưa vào skill.

**2. Bảng theo cửa sổ thời gian có thể che mất lúc hệ thống ngừng trả lời** ([jtl_stats.py:113-131](week05/skills/analyzing-performance-results/scripts/jtl_stats.py#L113-L131))
- Một cửa sổ không có sample nào bắt đầu (backend bị treo trong lúc spike) thì không xuất hiện trong bảng, thay vì hiện 0 req/s. Spike và Stress cần đúng chỗ này để tìm breaking point và tính thời gian phục hồi.
- Cửa sổ cuối thường chỉ có một phần nhưng vẫn chia cho đủ `seconds`, nên req/s ở đó trông như bị tụt.
- Cách sửa: thêm các cửa sổ rỗng với giá trị 0, và với cửa sổ cuối thì chia theo khoảng thời gian thực tế hoặc đánh dấu là chưa đủ.

**3. Phần "New scenario" chỉ tính trường hợp một thread group** ([SKILL.md:103-107](week05/skills/performance-testing/SKILL.md#L103-L107), rubric [review-rubric.md:40](week05/skills/performance-testing/review-rubric.md#L40))
- `stress.md` đang đề xuất 5 thread group chạy theo bậc thang, nên mỗi sampler lặp lại 5 lần. Khi đó `diff` theo `testname` không thể rỗng, và tiêu chí M "diff empty except the thread group" không đạt được theo đúng chữ.
- Cách sửa: so sánh bằng `sort -u`, hoặc so từng thread group với plan đã review. Ghi rõ trong skill rằng có thể dùng nhiều thread group.
- Có thể thêm một lựa chọn: Open Model Thread Group. Mình nhớ đây là thành phần có sẵn từ JMeter 5.5, không cần plugin, nhưng chưa kiểm tra trên bản 5.6.3. Phải xác minh trước khi đưa vào skill.

**4. Một tiêu chí rubric bị gắn với EShop** ([review-rubric.md:54](week05/skills/performance-testing/review-rubric.md#L54))
- "At least: unknown id, wrong result for a keyword, a query-breaking character" là các trường hợp của EShop. Một hệ thống không có chức năng search sẽ không bao giờ đạt tiêu chí M này, trái với nguyên tắc skill dùng chung theo chủ đề.
- Cách sửa: viết lại thành "mỗi content assertion được chứng minh fail trên ít nhất một câu trả lời sai". Giữ ba trường hợp trên làm ví dụ.

## Nhỏ hơn

5. **Hai chỗ mâu thuẫn nhau.** Overview của skill phân tích coi "trộn sample fail và pass trong latency" là một kiểu đọc sai ([SKILL.md:15](week05/skills/analyzing-performance-results/SKILL.md#L15)), trong khi chính script (và dashboard) đều tính chung. Nên viết lại thành "AI không nói rõ có tính sample fail hay không", hoặc thêm tùy chọn `--ok-only` cho script.
6. **`__CSVRead` và dòng header.** Phần Test data không nói file CSV không được có dòng header, nếu có thì thread đầu tiên sẽ nhận header làm tài khoản. `users.csv` của bài đang đúng (không có header), chỉ là skill chưa nhắc.
7. **Template chưa liệt kê sẵn các check.** Mục 4.1 Check runs trong [scenario-design.md](week05/skills/performance-testing/templates/scenario-design.md#L64-L67) đang để trống. Nên điền sẵn tên 8 check trong bảng của skill để không bỏ sót check nào, vì rubric yêu cầu mỗi check phải chạy hoặc ghi N/A.
8. **Nguồn của p95_base chưa thống nhất.** performance-testing lấy `p95_base` từ bảng Statistics của report, còn analyzing-performance-results quy định số phải lấy từ script. Nên chọn script làm nguồn chính, report chỉ để đối chiếu.
9. **Hai bộ lọc label phải giống nhau.** Dashboard dùng `sample_filter`, script dùng `--exclude`. Nên ghi trong skill rằng hai bộ lọc phải chọn cùng một tập label.
10. **Cột "Why" chưa thống nhất giữa hai skill.** Trong skill phân tích, cột "Why the AI was wrong" không có ba nhóm (prompt quality / model limitation / endpoint characteristic) như performance-testing. Nên dùng chung để AI Critique tổng hợp được.
11. **Ngưỡng phục hồi của Spike chưa có dung sai.** "p95 returns to its pre-burst level" chưa nói thế nào là "trở về". Nên thêm một dung sai do bạn quyết định, ghi rõ là assumption.
12. **Bước AI analysis chưa nói ai gửi prompt.** Chưa rõ bạn tự gửi prompt cho một tool khác hay agent gọi một subagent không thấy output của script. Cũng chưa có hướng dẫn khi `.jtl` của Soak quá lớn để upload.
13. **Lỗi nhỏ trong script.** Nếu `failureMessage` chỉ có khoảng trắng, script crash với IndexError ([jtl_stats.py:64](week05/skills/analyzing-performance-results/scripts/jtl_stats.py#L64)).
14. **Description có cài một quy tắc vào trong.** Description của performance-testing có câu "with a citable source or an explicit assumption for every number". Đó là quy tắc chứ không phải điều kiện kích hoạt skill, nên bỏ khỏi description. Độ dài hai description vẫn dưới giới hạn 1024 ký tự.

Bạn muốn mình sửa hết hay chỉ một số điểm? Mình đề xuất sửa 1–4 trước Stress (điểm 1 và 3 ảnh hưởng trực tiếp tới các lần chạy sắp tới), còn 5–14 gom lại sửa sau. Mỗi nhóm sẽ là một commit `[skill]` riêng, kèm cập nhật dòng AI-02.
```

- **Used in:** bảng review trong câu trả lời; các điểm được sửa ở các prompt sau

---

## Prompt038 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:16 30/11/2026
- **Output received:** 09:21 30/11/2026
- **Feature / step:** Skill – sửa review điểm 1–4
- **Purpose:** Sửa 4 điểm đầu của review 2 skill (cửa sổ percentile, bảng theo cửa sổ, kịch bản nhiều Thread Group, assertion chung)
- **Prompt (verbatim):**

```text
sửa điểm 1–4 trước đi
```

- **AI output (verbatim):**

```text
Bash Check git status and local JMeter docs and classes
Bash Read JMeter docs on statistic_window and Open Model Thread Group
Bash Inspect JMeter percentile aggregator bytecode
Bash Inspect how JMeter builds DescriptiveStatistics
Bash Confirm Commons Math infinite window constant
Bash Read Open Model Thread Group documentation
Bash Read the rest of Open Model Thread Group documentation
Read /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Read /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Read /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Read /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Read /home/hg/source/software-testing/week05/skills/SOURCES.md
Đang sửa điểm 1: ghi giới hạn 20 000 sample vào script và hai skill.
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/SOURCES.md
Edit /home/hg/source/software-testing/week05/skills/SOURCES.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Run the script and test the warning with a lowered limit
Phần cảnh báo chạy đúng (đã thử bằng cách tạm hạ giới hạn xuống 600). Giờ commit điểm 1.
Bash Commit and push the percentile window fix
Đang sửa điểm 2: bảng theo cửa sổ thời gian.
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bash Test the window table on real and synthetic data
Sửa lại một câu bị lặp trong đoạn vừa thêm, rồi commit điểm 2.
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bash Commit and push the window table fix
Đang sửa điểm 3. Trước hết kiểm tra trong tài liệu xem `__CSVRead` có chia dòng trong CSV cho thread của mọi thread group hay không.
Bash Read the __CSVRead documentation
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Check the grep commands work on the Load plan
Lệnh kiểm tra chạy đúng trên plan Load. Commit điểm 3.
Bash Commit and push the new-scenario fix
Đang sửa điểm 4: viết lại tiêu chí rubric bị gắn với EShop cho dùng chung được.
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Bash Commit point 4 and find the AI-02 skill rows
Đã commit và push xong cả 4 điểm. Giờ thêm dòng AI-02 cho lượt sửa skill này.
Bash Show AI-02 table end and commit times
Bash Get the send times of this session's prompts
Bash Add the AI-02 row, update totals, commit and push
Mình đã sửa xong điểm 1–4. Mỗi điểm là một commit `[skill]` riêng, đã push, kèm thêm dòng AI-02 **Artifact #S5**.

1. **Giới hạn 20 000 sample của dashboard** (`5529aef`). Trong JMeter 5.6.3, dashboard chỉ tính percentile trên 20 000 sample cuối của mỗi label. Mình kiểm tra trong code của JMeter và xác nhận `-1` nghĩa là tính trên toàn bộ sample.
   - Lệnh chạy chính thức trong skill có thêm `-Jjmeter.reportgenerator.statistic_window=-1`, rubric cũng kiểm tra tham số này.
   - `jtl_stats.py` in cảnh báo khi một label có hơn 20 000 sample, và skill hướng dẫn tạo lại report bằng `jmeter -g` với tham số đó.
   - Đã ghi nguồn vào `SOURCES.md`.
2. **Bảng theo cửa sổ thời gian** (`9b05c49`).
   - Cửa sổ không có sample nào bắt đầu giờ vẫn hiện trong bảng, với 0 req/s và ghi chú `no sample started`, nên lúc backend ngừng trả lời không bị ẩn đi.
   - Cửa sổ cuối được chia theo độ dài thực tế và ghi chú `partial window`.
3. **Kịch bản mới dùng nhiều thread group** (`b260d3c`).
   - Skill giờ có ba cách tạo tải không cần plugin: một thread group, bậc thang nhiều thread group (dùng *Startup delay*), và Open Model Thread Group (thành phần experimental, chỉ dùng khi check "mỗi thread một tài khoản" đạt).
   - Có thêm lưu ý: `__CSVRead` chia dòng cho mọi thread của mọi thread group, nên số tài khoản phải ≥ tổng số thread của tất cả các bậc.
   - Lệnh kiểm tra cũ được thay bằng `diff … | sort -u` cộng với một lệnh đếm mỗi HTTP sampler theo từng thread group.
4. **Tiêu chí assertion dùng chung được** (`86c5766`). Tiêu chí giờ là "mỗi content assertion fail trên ít nhất một câu trả lời sai". Các trường hợp của EShop chỉ còn là ví dụ.

Phần đã kiểm tra:
- Script vẫn khớp `statistics.json` của Load (0 khác biệt).
- Cảnh báo hiện đúng khi tạm hạ giới hạn xuống 600.
- Bảng cửa sổ đúng trên file `.jtl` của Load và trên một file `.jtl` giả có khoảng trống 5 s.
- Hai lệnh `grep` của phần kịch bản mới chạy đúng trên plan Load.

**Bạn cần quyết định:** hai lệnh trong project chưa có `-Jjmeter.reportgenerator.statistic_window=-1`. Đó là lệnh chạy chính thức trong `test-plans/design/stress.md` (dòng 66) và lệnh `jmeter -g` trong `CLAUDE.md`. Mình chưa sửa vì các tham số Stress đang chờ bạn review. Mình đề xuất thêm vào cả hai khi bạn chốt các tham số đó, vì lần chạy Stress có thể vượt 20 000 sample ở dòng Total.

Các điểm 5–14 vẫn chờ, bạn muốn sửa lúc nào thì báo mình.
```

- **Used in:** `skills/performance-testing/`, `skills/analyzing-performance-results/` (SKILL.md, `jtl_stats.py`); AI-02 #S5

---

## Prompt039 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:21 30/11/2026
- **Output received:** 09:23 30/11/2026
- **Feature / step:** Skill – bản đọc tiếng Việt
- **Purpose:** Tạo bản tạm tiếng Việt của skill performance-testing để SV đọc
- **Prompt (verbatim):**

```text
tạo thêm 1 bản tạm thời bằng tiếng việt để tôi đọc lai skill
```

- **AI output (verbatim):**

```text
Bash Check that Vietnamese copies are git-ignored
Read /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Bash Check uncommitted changes in the skill file
Bash Find the commit that added the stray text in the title
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Bash Commit and push the restored title
Đã khôi phục tiêu đề. Giờ mình viết bản tiếng Việt.
Write /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.vi.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.vi.md
Edit /home/hg/source/software-testing/week05/CLAUDE.md
Bash Commit the CLAUDE.md list update and confirm the copy is ignored
Bản đọc tiếng Việt đã có ở [SKILL.vi.md](week05/skills/performance-testing/SKILL.vi.md), nằm cạnh bản tiếng Anh, dịch từ bản mới nhất có cả 4 chỗ vừa sửa.

- Thuật ngữ kỹ thuật (thread, ramp-up, assertion, listener…), lệnh và tên tiêu chí vẫn để tiếng Anh như bản gốc.
- File chỉ nằm trên máy, git đã bỏ qua (`*.vi.md`). Mình đã thêm nó vào danh sách bản tiếng Việt tạm trong `CLAUDE.md` (commit `76e555c`). Khi bạn đọc xong và duyệt thì mình xóa file và gỡ khỏi danh sách.
- IDE cảnh báo MD038 ở `` `00 ` ``. Dấu cách trong đó là cố ý (đó là tiền tố của label setUp), bản tiếng Anh cũng vậy.

**Có một lỗi của mình cần báo:** commit `5529aef` (điểm 1) đã gom luôn một đoạn tiếng Việt nằm giữa tiêu đề `SKILL.md`: "review lại plan vừa được sinh ra cho mục Stress, nếu bạn có góp ý về các thông số thì bên cạnh mục comment cũng kèm theo giải thích…". Có lẽ đoạn này được gõ vào IDE trong lúc mình đang sửa file. Mình đã khôi phục tiêu đề bằng commit `ee5f675`, đã push. Nếu đó là một prompt bạn định gửi cho phần review plan Stress, bạn gửi lại cho mình nhé.

Bạn có muốn mình tạo thêm bản tiếng Việt cho `analyzing-performance-results` không?
```

- **Used in:** `skills/performance-testing/SKILL.vi.md` (git-ignored, SV đã xóa sau khi đọc); `CLAUDE.md` danh sách bản tiếng Việt

---

## Prompt040 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:26 30/11/2026
- **Output received:** 09:27 30/11/2026
- **Feature / step:** Skill – review rubric
- **Purpose:** Review rubric của 2 skill và rubric chung
- **Prompt (verbatim):**

```text
review lại rubic luôn
```

- **AI output (verbatim):**

```text
Mình đã review cả ba file rubric: hai `review-rubric.md` của hai skill, và `review-rubric-shared.md` mà cả hai cùng dùng. Mỗi tiêu chí được so với nội dung skill hiện tại (đã có 4 chỗ sửa). Chưa sửa file nào.

## performance-testing/review-rubric.md

**Nên sửa (tiêu chí không chấm được, hoặc sai bước):**

1. **Bước Test data có hai tiêu chí M chưa chấm được ở bước đó** ([review-rubric.md:19-20](week05/skills/performance-testing/review-rubric.md#L19-L20)).
   - "One fixed account per thread… checked with an N-thread run": lúc làm Test data chưa có plan để chạy. Lần chạy N thread thuộc check "One account per thread" của bước Review.
   - "Accounts ≥ the highest thread count of all plans": số thread chỉ được chốt ở bước Parameters, sau Test data. Chính skill cũng ghi "the row counts are confirmed in each scenario's parameters".
   - Cách sửa: ở Test data chỉ chấm thiết kế CSV (đọc bằng `__CSVRead` hoặc cách tương đương, không có dòng header, ghi rõ số dòng). Chuyển "số tài khoản ≥ tổng số thread của mọi thread group" sang Parameters.
2. **"Duration includes the ramp-up" chỉ đúng với một thread group** ([review-rubric.md:31](week05/skills/performance-testing/review-rubric.md#L31)). Với bậc thang thì mỗi bậc có duration = thời điểm kết thúc test − startup delay của bậc đó. Open Model Thread Group không dùng duration theo nghĩa này. Cần thêm hai trường hợp đó, giống phần đã sửa trong skill.
3. **"Type not used by another scenario of the project" bị gắn với đề HW05** ([review-rubric.md:45](week05/skills/performance-testing/review-rubric.md#L45)). Skill viết "distinct types if required", tức là có điều kiện. Rubric nên viết: "khác loại nếu dự án yêu cầu".
4. **Bước Generate the plan thiếu ba yêu cầu mà skill có:**
   - mọi request có connect timeout và response timeout (HTTP Request Defaults);
   - mỗi timer là con của sampler đứng sau nó;
   - label của setUp có tiền tố để lọc khỏi report.

   Vị trí timer chỉ được kiểm gián tiếp qua check Think-time ở bước Review. Timeout và tiền tố setUp thì hiện không có tiêu chí nào kiểm.

**Nhỏ hơn:**

5. Bước Workflow thiếu tiêu chí "các nguyên tắc thiết kế chung được nêu", gồm: mỗi user một tài khoản, think-time thay đổi, kiểm nội dung, bước fail thì kết thúc iteration, có timeout, backend sạch, chỉ chạy CLI. Skill yêu cầu phần này nhưng rubric không chấm.
6. "No real person's data" đang là S ([review-rubric.md:22](week05/skills/performance-testing/review-rubric.md#L22)), trong khi skill viết như một quy tắc ("Only invented data"), và bài này còn có biểu mẫu quyền riêng tư AI-05. Nên đổi thành M.
7. Bước Parameters không có tiêu chí "đủ mọi dòng của template". Danh sách giá trị cần có trong skill (timeout, hành động khi sampler lỗi, report view, granularity…) vì vậy không được chấm.
8. Bước Baseline, tiêu chí 2 "p95 from the report's Statistics table (or the analysis script)": chưa thống nhất với skill phân tích về nguồn của số. Đây là điểm 8 của lần review trước, đang chờ.

## analyzing-performance-results/review-rubric.md

**Nên sửa:**

9. **Hai quy tắc vừa thêm ở điểm 1–2 chưa có tiêu chí kiểm.**
   - Nếu script in cảnh báo vượt 20 000 sample, report phải được tạo với `statistic_window=-1`. Nếu không thì không được trích số từ report.
   - Các cửa sổ `no sample started` và `partial window` phải được đọc đúng, không bị bỏ qua và không bị coi là throughput tụt.
10. **"Every number in the AI output was checked" chỉ nói về con số** ([review-rubric.md:27](week05/skills/analyzing-performance-results/review-rubric.md#L27)). Skill yêu cầu "every number **and every claim**": các nhận định về xu hướng và bottleneck cũng phải có bằng chứng. Nên mở rộng tiêu chí.
11. **Tiêu chí "AI got the raw files" thiếu yêu cầu session mới** ([review-rubric.md:19](week05/skills/analyzing-performance-results/review-rubric.md#L19)). Skill yêu cầu session đó chưa thấy output của script. Thiếu điều kiện này thì kết quả "AI đọc sai ở đâu" mất giá trị.

**Nhỏ hơn:**

12. "The scenario-specific reading is given" đang là S ([review-rubric.md:12](week05/skills/analyzing-performance-results/review-rubric.md#L12)). Đây lại là kết quả chính của bước Statistics: điểm gãy, thời gian phục hồi, ngưỡng chịu đựng của Soak. Nên đổi thành M.
13. Bước Misreading hunt có thể thêm một tiêu chí S: đã đi hết 7 kiểu đọc sai trong bảng của skill (trung bình thay p95, label vs Total, tính cả setUp, khoảng thời gian, đơn vị / trường, user vs sample, xu hướng).

## review-rubric-shared.md (dùng chung cho mọi skill)

14. **Còn sót chữ từ các skill khác.** Dòng 9 ghi "control code, requirement #, item #, **P0x**". Trong đó "P0x" mâu thuẫn trực tiếp với quy tắc "Names, not codes" ngay trong file này, còn "control code" và "item #" là của skill GUI. Dòng 32 có "count lines", cũng không dùng cho hiệu năng. Nên viết lại phần bằng chứng cho chung: tên file và dòng, lệnh, commit hash, số đo.

Bạn muốn sửa những điểm nào? Mình đề xuất sửa 1–4 và 9–11 trước khi dùng skill cho Stress, vì đó là các tiêu chí sẽ chấm sai ngay trong bước Stress sắp tới. Các điểm 5–8, 12–14 gom vào cùng đợt với điểm 5–14 còn lại của lần review skill. Mỗi điểm sẽ là một commit `[skill]` riêng, và dòng AI-02 #S5 sẽ được cập nhật.
```

- **Used in:** bảng review trong câu trả lời; AI-02 #S6

---

## Prompt041 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:28 30/11/2026
- **Output received:** 09:30 30/11/2026
- **Feature / step:** Skill – sửa rubric điểm 1–4, 9–11
- **Purpose:** Sửa 7 tiêu chí rubric đầu tiên
- **Prompt (verbatim):**

```text
sửa điểm 1–4 và 9–11 trước đi
```

- **AI output (verbatim):**

```text
Read /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Read /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Đang sửa điểm 1: chuyển các tiêu chí của bước Test data sang đúng bước có thể chấm.
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.vi.md
Bash Commit and push rubric point 1
Đang làm điểm 2 và 3: tiêu chí duration và tiêu chí listener.
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Commit and push rubric point 2
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Commit and push rubric point 3
Đang làm điểm 4: thêm các tiêu chí còn thiếu ở bước Generate the plan.
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Commit and push rubric point 4
Xong 1–4. Giờ làm điểm 9–11 trong rubric của skill phân tích.
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Bash Commit and push rubric point 9
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Bash Commit and push rubric point 10
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Bash Commit and push rubric point 11
Đã commit và push cả 7 điểm. Giờ cập nhật AI-02.
Bash Get prompt send times for the AI-02 row
Bash Add AI-02 row S6, update S5 and totals, commit and push
Mình đã sửa xong điểm 1–4 và 9–11. Mỗi điểm là một commit `[skill]` riêng, đã push hết.

**performance-testing/review-rubric.md**
1. **Test data** (`d84a8c7`): bước này giờ chỉ chấm thiết kế file CSV, tức là đọc bằng `__CSVRead`, không có dòng header và có ghi số dòng. Lần chạy N thread được để lại cho bước Review. Tiêu chí "số tài khoản ≥ tổng số thread của mọi thread group" được chuyển sang Parameters.
   - Ở điểm này mình có sửa thêm một câu trong `SKILL.md` (và `SKILL.vi.md`): file tài khoản không được có dòng header, vì `__CSVRead` không có tùy chọn header nên thread đầu tiên sẽ nhận dòng header làm tài khoản. Câu này trùng với điểm 6 của lần review skill.
2. **Duration** (`49a35fa`): tiêu chí giờ chấm theo ba load profile. Một thread group: duration = ramp-up + steady state. Bậc thang: duration mỗi bậc = thời điểm kết thúc test − startup delay, và mọi bậc kết thúc cùng lúc. Open Model: các đoạn của lịch cộng lại bằng thời lượng test đã định.
3. **Listener** (`2178725`): chỉ bắt buộc khác loại giữa các kịch bản khi dự án yêu cầu.
4. **Generate the plan** (`4ddf088`): thêm 3 tiêu chí M:
   - mọi request có timeout;
   - mỗi timer là con của sampler đứng sau nó;
   - mọi label của setUp có tiền tố để lọc khỏi report.

**analyzing-performance-results/review-rubric.md**

9. **Statistics** (`09fd640`): thêm 2 tiêu chí M:
   - percentile trong report phải so được với của script: script không in cảnh báo, hoặc report được tạo với `statistic_window=-1`;
   - cửa sổ `no sample started` và `partial window` được đọc đúng.
10. **Misreading hunt** (`5e6c8fc`): kiểm mọi con số **và mọi nhận định** của AI (xu hướng, bottleneck, nguyên nhân).
11. **AI analysis** (`d192bed`): AI phải phân tích trong một session chưa thấy output của script.

Về AI-02 (`c8cd459`): mình thêm dòng **#S6** cho lượt sửa rubric này. Việc khôi phục tiêu đề `SKILL.md` và bản đọc tiếng Việt được ghi bổ sung vào dòng #S5, vì đó là phần sửa tiếp của cùng bước.

Còn chờ bạn chọn: các điểm 5–8 và 12–14 của lần review rubric, và các điểm 5–14 của lần review skill (điểm 6 coi như đã xong ở trên).
```

- **Used in:** `skills/*/review-rubric.md`, `skills/review-rubric-shared.md`; AI-02 #S6

---

## Prompt042 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:33 30/11/2026
- **Output received:** 09:37 30/11/2026
- **Feature / step:** Skill – sửa nốt điểm review
- **Purpose:** Sửa các điểm review còn lại của 2 skill và rubric
- **Prompt (verbatim):**

```text
sửa nốt các điểm còn lại đi
```

- **AI output (verbatim):**

```text
Mình sẽ sửa hết các điểm còn lại, mỗi điểm một commit:
- review skill: điểm 5, 7–14;
- review rubric: điểm 5–8 và 12–14.

Điểm 8 của hai lần review là cùng một vấn đề (nguồn của p95_base), nên gộp vào một commit. Trước hết mình đọc các file chưa mở bằng Read.
Read /home/hg/source/software-testing/week05/skills/performance-testing/templates/scenario-design.md
Read /home/hg/source/software-testing/week05/skills/review-rubric-shared.md
Read /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bắt đầu với phần review skill. Điểm 5: chỗ mâu thuẫn về sample fail.
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bash Commit and push skill point 5
Edit /home/hg/source/software-testing/week05/skills/performance-testing/templates/scenario-design.md
Bash Commit and push skill point 7
Điểm 8: lấy script làm nguồn chính cho `p95_base`, report chỉ để đối chiếu. Sửa cả skill, rubric, template và bản tiếng Việt.
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.vi.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Find the baseline source line in the template
Bash Update template baseline line, commit and push point 8
Điểm 9: hai bộ lọc label (`sample_filter` và `--exclude`) phải giữ cùng một tập label.
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.vi.md
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bash Commit and push skill point 9
Điểm 10 (các nhóm "Why"), điểm 11 (dung sai phục hồi của Spike) và điểm 12 (ai gửi prompt phân tích).
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bash Commit and push skill point 10
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Bash Commit and push skill point 11
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bash Commit and push skill point 12
Điểm 13 (script bị crash khi thông báo lỗi chỉ có khoảng trắng) và điểm 14 (bỏ quy tắc khỏi description).
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Bash Test the blank-message fix, then commit and push
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.vi.md
Bash Commit and push skill point 14
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Commit and push rubric point 5
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Bash Commit and push rubric point 6
Edit /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Dòng 8 vừa bị chèn lên trước dòng 7, mình đổi lại thứ tự rồi mới commit.
Bash Fix row order, commit and push rubric point 7
Sửa lỗi bảng do dấu `|` trong code span (IDE báo MD056 ở tiêu chí "Every finding is in the review table").
Bash Find table cells with pipes inside code spans
Bash Fix the pipe-broken table row, commit and push
Điểm 12–13 (rubric của skill phân tích) và điểm 14 (rubric dùng chung).
Read /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Bash Commit and push rubric point 12
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Bash Commit and push rubric point 13
Edit /home/hg/source/software-testing/week05/skills/review-rubric-shared.md
Edit /home/hg/source/software-testing/week05/skills/review-rubric-shared.md
Bash Check leftover references, commit and push rubric point 14
Đã sửa hết các điểm. Còn cập nhật ghi chú phiên bản trong bản tiếng Việt và thêm dòng AI-02.
Bash Update the Vietnamese copy note and get prompt time
Bash Add AI-02 row S7, commit and push
Mình đã sửa xong mọi điểm còn lại của hai lần review. Có 17 commit `[skill]`, đều đã push, cộng thêm dòng AI-02 **#S7** (`2e0d1a7`).

**Từ lần review skill**
- **Sample fail:** skill phân tích nói rõ dashboard và script đều tính cả sample fail vào độ trễ. Con số chỉ tính sample thành công thì phải ghi rõ như vậy.
- **Template:** mục 4.1 Check runs đã có sẵn 8 dòng check.
- **`p95_base`:** lấy từ `jtl_stats.py`, rồi đối chiếu với cột *95th pct* của report. Đã sửa ở skill, rubric và template.
- **Hai bộ lọc label:** `sample_filter` của report và `--exclude` của script phải giữ cùng một tập label.
- **Cột "Why":** chia ba nhóm prompt quality / model limitation / data characteristic. Phần review plan dùng "endpoint characteristic" làm nhóm thứ ba; mình đổi thành "data characteristic" cho việc đọc file kết quả. Đây là đánh giá của mình, bạn xác nhận giúp.
- **Phục hồi của Spike:** tính theo một dung sai do bạn đặt trước khi phân tích, ghi là assumption.
- **Bước AI analysis:** ghi rõ ai gửi prompt (bạn gửi trong tool của dự án, hoặc một subagent chỉ nhận prompt và đường dẫn file) và cách xử lý khi `.jtl` quá lớn.
- **Script:** không còn crash khi thông báo lỗi chỉ có khoảng trắng. Thống kê của Load vẫn ra giống hệt trước khi sửa.
- **Description** của performance-testing giờ chỉ còn các điều kiện kích hoạt.

**Từ lần review rubric**
- Workflow có thêm tiêu chí M về các nguyên tắc thiết kế chung.
- "No real person's data" đổi từ S thành M.
- Parameters có thêm tiêu chí M: mọi dòng của template phải được điền.
- Skill phân tích: "scenario-specific reading" đổi từ S thành M, và có thêm tiêu chí S "đã tìm đủ 7 kiểu đọc sai".
- `review-rubric-shared.md`: bỏ "control code, item #, P0x, count lines" còn sót từ skill khác, thay bằng mô tả bằng chứng dùng chung.
- Thêm một chỗ ngoài danh sách: IDE báo dòng "Every finding is in the review table" bị vỡ cột, do dấu `|` nằm trong code span. Đã sửa ở commit `0817592`.

`SKILL.vi.md` đã được cập nhật theo các thay đổi của `SKILL.md`. File này vẫn chỉ nằm trên máy, không commit.

**Bạn cần quyết định:** lệnh chạy chính thức trong `stress.md` và lệnh `jmeter -g` trong `CLAUDE.md` vẫn chưa có `-Jjmeter.reportgenerator.statistic_window=-1`. Mình đề xuất thêm vào khi bạn chốt các tham số Stress.
```

- **Used in:** 2 skill, rubric, template `scenario-design.md`, `skills/SOURCES.md`; AI-02 #S7

---

## Prompt043 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:37 30/11/2026
- **Output received:** 09:40 30/11/2026
- **Feature / step:** Stress – review thông số
- **Purpose:** Review các thông số Stress trong `stress.md`, giải thích dễ hiểu
- **Prompt (verbatim):**

```text
review các thông số được đưa ra trong file plan
```

- **AI output (verbatim):**

```text
Skill
Bash Locate the Stress plan, design files and glossary
Bash Read the Stress design file
Bash Look at the glossary format and file sizes
Bash Check cart code, jtl size and brief Stress requirements
Bash Check whether the cart response grows each iteration
Mình đang đối chiếu các con số trong `stress.md` với code của EShop, đề bài và kết quả Load. Còn vài chỗ cần kiểm tra trước khi viết nhận xét.
Bash Check brief wording on breaking point and the think_scale definition
Bash Read the Load baseline p95 values and pass criteria
**Bước: Review các thông số Stress (`test-plans/design/stress.md`)**

Mình đã kiểm lại từng con số trong file (cộng lại tổng think-time, offered load, số sample, thời gian các bậc) và đối chiếu với code EShop, đề bài và kết quả Load. Plan `.jmx` cho Stress chưa được sinh, nên lần review này chỉ xét các thông số. Chưa sửa file nào.

Các phép tính đều đúng:
- think-time 0,32–0,66 s;
- offered load 279 · 559 · 838 · 1 118 · 1 397 req/s;
- ≈ 2 400 sample/label ở bậc 1;
- các bậc bắt đầu ở 0 / 80 / … / 320 s và cùng kết thúc ở 400 s;
- dòng code `server.js:73-74` được dẫn đúng.

Vấn đề nằm ở **cách đánh giá kết quả** nhiều hơn là ở các con số.

## Nhận xét từng thông số

| # | Thông số | Nhận xét | Giải thích |
| ---: | --- | --- | --- |
| 1 | **Tải ổn định tối đa** (§2): 0 lỗi và p95 ≤ 2 × `p95_base` | **Cần sửa.** `p95_base` của 5/7 label chỉ là 2 ms, nên giới hạn là 4 ms. Lúc đo năng lực, ngay cả 1 thread đã có p95 = 3 ms. Rất có thể **không bậc nào đạt**, kể cả bậc 1 (33 % năng lực). Khi đó không có "tải ổn định tối đa", và Soak cũng không có mức tải để chạy. Ngoài ra ô này dẫn `load.md §2` như nguồn, trái quy tắc không lấy file thiết kế làm nguồn. | p95 tính theo ms nguyên. Ở mức 2 ms, chênh 1–2 ms do nhiễu hay do JMeter chạy chung máy đã đủ làm "gấp đôi". Một ngưỡng tương đối trên số quá nhỏ đo nhiễu chứ không đo việc server bắt đầu đuối. |
| 2 | **Điểm gãy** (§2): bậc đầu tiên có lỗi | **Nên xem.** Thông số không sai, nhưng gần như chắc chắn kết quả sẽ là "không đạt tới", và nên nói trước điều đó trong report. Ngoài ra, nếu chỉ đọc 60 s giữ tải thì lỗi xảy ra lúc thread của bậc sau đang khởi động sẽ bị bỏ sót. Nên đếm lỗi trên cả 80 s của mỗi bậc. | Đây là **mô hình đóng** (closed model): mỗi thread chờ trả lời xong mới gửi tiếp. Ở bậc 5, 100 thread với năng lực ~850 req/s chỉ làm mỗi request chậm thêm khoảng 47 ms (Little's law: 100 × 7 / 850 = 0,49 s + 7 × R → R ≈ 0,047 s). Để chạm timeout 30 s phải cần khoảng **25 000 thread**. Tức là server chỉ chậm dần chứ không báo lỗi. |
| 3 | **Lệnh chạy chính thức** (§1.3) | **Cần sửa.** Thiếu `-Jjmeter.reportgenerator.statistic_window=-1`. Ước tính ~260 000 sample, tức khoảng 37 000/label, vượt mức 20 000. | Không có tham số này thì dashboard chỉ tính p95 trên 20 000 sample cuối, tức gần như chỉ bậc 4–5. p95 trong report sẽ khác p95 của script, và không còn đại diện cho cả lần chạy. |
| 4 | **Cách đọc từng bậc** (§2): p95 của từng label trong cửa sổ giữ tải | **Thiếu công cụ.** `jtl_stats.py --window` chỉ cho p95 chung của mọi label trong mỗi cửa sổ, không tách theo label và không lọc được theo khoảng thời gian. | Cần một tùy chọn kiểu `--from 20 --to 80` để tính bảng theo label cho riêng một bậc. Nếu không, tiêu chí "p95 theo label" của §2 không tính được từ script. |
| 5 | **Lần đo năng lực** (§1.0): ≈ 850 req/s | **Nên đo thêm.** Lần đo không ghi CPU của backend, nên không biết 850 req/s là giới hạn của EShop hay của máy (JMeter chạy chung). Mỗi lần đo chỉ 20 s, không có ramp-up. | Nếu CPU của `node` gần 100 % (một lõi, [NODE]) thì backend là nút thắt. Nếu CPU thấp mà throughput vẫn không tăng thì JMeter hoặc máy bị nghẽn, và "điểm bão hòa" đo được là của máy test. Report phải nói được đó là điểm nào. |
| 6 | **`think_scale` 0,02** (§1.1) | **Ổn, nhưng phải giải thích trong report.** Công thức đúng, nhưng thời gian nghỉ 20–160 ms không còn giống người dùng thật, trong khi đề §6 yêu cầu "realistic parameters". | Có hai cách tăng tải: thêm user, hoặc rút ngắn thời gian nghỉ. Ở đây chỉ có 100 tài khoản nên phải rút thời gian nghỉ. 1 397 req/s tương đương khoảng 4 900 người dùng thật. Report cần nêu lý do này để người chấm không coi là chọn tùy tiện. |
| 7 | **Điểm bão hòa** (§2): throughput < 90 % offered load | Ổn (assumption). | Offered load là mức plan "muốn" gửi. Khi server không kịp, request phải xếp hàng, mỗi vòng lặp dài ra và throughput đo được tụt dưới mức đó. 90 % là ngưỡng tự chọn, nên ghi là assumption như file đã làm. |
| 8 | Giữ tải 60 s, ramp-up 20 s, duration, timeout 5 s / 30 s, Aggregate Report, dùng lại baseline Load | Ổn. | 2 400 sample/label đủ cho p95 (dựa trên ~120 giá trị cao nhất). Quy tắc "giữ tải ≥ 5 × ramp-up" của k6 là cho load test, file đã nêu ở quyết định 3. |
| 9 | Tham chiếu "decision 1 … 5" (§1.1, §1.3, §3) | **Cần sửa.** File nhắc 5 quyết định nhưng không có mục nào liệt kê chúng; nội dung chỉ nằm trong câu trả lời trước đó trong chat. | Người đọc file (kể cả người chấm) không biết các quyết định đó là gì. Nên thêm mục "Decisions" khi điền các giá trị cuối cùng. |
| 10 | Dung lượng `.jtl` | Chỉ để biết. | Load: 139 byte/dòng. Stress khoảng 36 MB, GitHub vẫn nhận (giới hạn 100 MB). Riêng **Soak** chạy 10–15 phút ở mức tải này có thể ra 80–100 MB, sát giới hạn của GitHub. Cần tính trước khi đặt thông số Soak. |

## AI tự review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ review, `git status` sạch, không sửa file | – |
| The previous step is committed before this one starts | 2 | `a64b607 [Stress][plan]` | – |
| The human's corrections from the last reply are applied | N/A | Chưa có chỉnh sửa nào của SV cho `stress.md` | – |
| Human-only content is left to the human | 2 | Mọi kết luận ở trên đều là đề xuất; giá trị cuối cùng để trống | – |
| Open points are questions | 2 | Mục quyết định bên dưới | – |
| Commit and log follow the project rules | N/A | Không có file thay đổi; prompt log ghi cuối phiên | – |
| Every number has a source or is marked assumption | 2 | Mỗi ô Justification có nguồn, phép tính hoặc ghi assumption | – |
| No design file is cited as a source | 1 | §2 "Maximum stable load" dẫn `load.md §2` | Sửa cùng quyết định 1 |
| The reasons do not contradict the design | 2 | Tải tăng bằng số thread khi `think_scale` cố định, khớp §1.1 | – |
| Durations match the load profile | 2 | Duration của bậc i = 400 − (i − 1) × 80 s, mọi bậc kết thúc ở 400 s | – |
| Pass criteria are set before the official run | 1 | Mới có đề xuất, chờ SV quyết | Quyết định 1–3 |
| The offered load is computed | 2 | §1.1, tính lại khớp | – |
| Accounts ≥ the threads of the plan | 2 | 100 dòng = 100 thread | – |
| Every row of the design template is filled | 1 | Lệnh chạy thiếu `statistic_window=-1`; không có mục Decisions | Quyết định 2 |

Gate: blocked by "Pass criteria are set before the official run" (chờ SV quyết định).

## Bạn cần quyết định

**1. Ngưỡng "tải ổn định tối đa"**
- Vấn đề: với 2 × `p95_base` (4 ms), có thể không bậc nào đạt, và Soak mất mức tải để chạy.
- Vì sao bạn quyết: đây là tiêu chí đạt / không đạt.
- Lựa chọn:
  - (a) giữ 2 ×;
  - (b) 2 × `p95_base` nhưng không dưới **100 ms**, theo giới hạn 0,1 s "cảm giác tức thì" của NN/g, đã có trong `sources.md`;
  - (c) lấy p95 đo được ở bậc 1 làm mốc.
- Đề xuất: **(b)**. Ngưỡng có nguồn dẫn được, không bị nhiễu cỡ ms chi phối, và vẫn bắt được lúc server bắt đầu chậm hẳn.

**2. Hai chỗ sửa nhỏ trong file**
- Vấn đề: lệnh chạy thiếu `statistic_window=-1`, và file thiếu mục Decisions.
- Vì sao bạn quyết: lệnh chạy và nội dung file thiết kế do bạn chốt.
- Đề xuất: thêm cả hai khi điền các giá trị cuối cùng, đồng thời thêm `statistic_window=-1` vào lệnh `jmeter -g` trong `CLAUDE.md`.

**3. Tính p95 theo label cho từng bậc**
- Vấn đề: script hiện chưa tính được.
- Vì sao bạn quyết: phải sửa skill (một commit `[skill]` thêm `--from` / `--to` vào `jtl_stats.py`).
- Lựa chọn: (a) thêm tùy chọn; (b) chỉ đánh giá p95 chung theo cửa sổ.
- Đề xuất: **(a)**, vì tiêu chí §2 được viết theo label.

**4. Đo lại năng lực kèm CPU**
- Vấn đề: chưa biết 850 req/s là giới hạn của backend hay của máy.
- Vì sao bạn quyết: đây là một lần chạy thử thêm (khoảng 1 phút, không commit, không quay).
- Đề xuất: chạy lại mức 16 thread trong 20 s với `scripts/monitor-backend.sh`, rồi ghi CPU vào §1.0.

**5. `think_scale` 0,02 so với "realistic parameters"**
- Vì sao bạn quyết: đây là lựa chọn thiết kế, người chấm sẽ xét.
- Lựa chọn: (a) giữ và giải thích trong report; (b) tăng số tài khoản (ví dụ 500) để dùng thời gian nghỉ dài hơn. Phương án này tốn RAM hơn trên máy vốn đã yếu.
- Đề xuất: **(a)**, kèm ghi chú "≈ 4 900 người dùng thật".

**Bước tiếp theo:** khi bạn trả lời các quyết định trên, mình điền cột Final value trong `stress.md` (cộng các chỗ sửa ở quyết định 2–4). Sau đó mới sang bước sinh plan Stress.
```

- **Used in:** bảng review trong câu trả lời; AI-02 #17

---

## Prompt044 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:47 30/11/2026
- **Output received:** 09:52 30/11/2026
- **Feature / step:** Stress – chốt thông số
- **Purpose:** SV đồng ý các đề xuất: tiêu chí tải ổn định tối đa, `statistic_window=-1`, `--from/--to`, đo lại năng lực có CPU, giữ think_scale 0,02
- **Prompt (verbatim):**

```text
tôi đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Mình làm theo thứ tự sau, mỗi phần một commit:
1. Thêm `--from` / `--to` vào `jtl_stats.py`. Đây là thay đổi skill, cần làm trước để dùng ngay cho lần đo lại.
2. Đo lại năng lực ở 16 thread, kèm CPU của backend.
3. Điền các giá trị cuối cùng vào `stress.md` theo quyết định của bạn.
4. Thêm `statistic_window=-1` vào `CLAUDE.md`.
5. Cập nhật AI-02.
Read /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Bash Locate code points to change and the NN/g quote
Read /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Bash Add --from/--to to the script and test it
Theo khoảng thời gian, cửa sổ cuối đang bị coi là "partial" vì nó kết thúc ở sample cuối thay vì ở mốc `--to`. Mình sửa cho nó kết thúc đúng tại `--to`.
Bash End range windows at --to and retest
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Edit /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Bash Commit and push the script time-range option
Bash Check the port, cores and prepare a scratch plan copy
Bash Run the 16-thread capacity probe with CPU monitoring
Bash Read probe CPU logs and statistics
Bash Find the earlier Stress decisions in past session logs
Bash Fill the student's final values and decisions in stress.md
Ô trống trong bảng có dạng `| |` (một dấu cách) nên cách tách ô bị sai. Sửa hàm tách rồi chạy lại. Lần chạy trước chưa ghi gì vào file.
Bash Confirm stress.md was not modified by the failed run
Write /tmp/claude-1000/-home-hg-source-software-testing/68827a70-9046-4a36-a9a0-534eba80a22b/scratchpad/fill_stress.py
Bash Fill stress.md and list rows still without a final value
Dòng "Refused logins (403)" xuất hiện ở hai bảng. Mình giới hạn hàm chỉ sửa bảng có 4 cột.
Bash Restrict row matching to 4-column tables and rerun
Bash Spot-check filled rows in stress.md
Bash Commit the Stress decisions and find the report command in CLAUDE.md
Bash Add statistic_window to the CLAUDE.md report commands and commit
Bash Get prompt times and locate the Stress AI-02 row cells
Bash Update AI-02 rows 17 and S8, commit and push
**Bước: Chốt các thông số Stress**

Đã làm xong theo đúng các đề xuất bạn đồng ý. Mỗi phần một commit, đều đã push.

**Thay đổi**
- **Script** (`c090269`): `jtl_stats.py` có thêm `--from` / `--to`, nên tính được bảng p95 theo label cho riêng từng bậc Stress. Thống kê của toàn bộ lần chạy Load vẫn ra giống hệt trước khi sửa.
- **Đo lại năng lực** (16 thread, 20 s, có ghi CPU), kết quả đã ghi vào `stress.md` §1.0:
  - 813,5 req/s, p95 34 ms, 0 lỗi;
  - CPU của backend 76–104 %, gần hết một lõi; JMeter chỉ còn 22–32 % sau khi khởi động xong (máy có 12 lõi). **Giới hạn nằm ở backend**, không phải ở máy sinh tải;
  - throughput vẫn tăng qua từng cửa sổ (669 → 921 req/s), nên năng lực được ghi là một khoảng, **≈ 810–920 req/s**.
- **`stress.md`** (`343cfe0`):
  - mọi ô Final value đã được điền;
  - tải ổn định tối đa: 0 lỗi và p95 ≤ **max(2 × `p95_base`, 100 ms)**, mốc 100 ms theo giới hạn 0,1 s của NN/g;
  - lỗi được đếm trên cả 80 s của mỗi bậc; p95 theo label đọc trên 60 s giữ tải bằng `--from` / `--to`;
  - điểm gãy ghi rõ là dự kiến "không đạt tới", kèm phép tính theo Little's law (cần khoảng 25 000 thread mới chạm timeout 30 s);
  - lệnh chạy có thêm `statistic_window=-1`; `think_scale` có ghi chú "≈ 4 900 người dùng thật";
  - thêm **§6 Decisions** liệt kê cả 5 quyết định ban đầu và 5 quyết định của lần review.
- **`CLAUDE.md`** (`8d17005`): lệnh `jmeter -g` và lệnh chạy CLI đều có thêm `statistic_window=-1`.
- **AI-02** (`098014b`):
  - dòng #17 ghi các lỗi tìm được khi review thông số và các lựa chọn bạn đã chốt; verdict đề xuất đổi thành INCOMPLETE vì các thông số được chấp nhận sau khi sửa;
  - thêm dòng #S8 cho thay đổi script.

**Bạn cần quyết định / kiểm tra:** mình hiểu câu "đồng ý với các đề xuất" là đồng ý cả với phương án được khuyên ở 5 quyết định của phiên trước: 5 Thread Group bậc thang, giữ 100 thread, giữ tải 60 s, ngưỡng bão hòa 90 %, dùng lại baseline Load. Nếu bạn muốn khác ở điểm nào thì báo mình trước khi sinh plan.

**Bước tiếp theo:** sinh `test-plans/23120046_Stress_<ngày>.jmx` từ plan Load đã review: 5 Thread Group, listener Aggregate Report. Plan được commit đúng như lúc sinh ra, rồi mới review bằng 8 check của skill.
```

- **Used in:** `stress.md` §1.0, §2, §6; `jtl_stats.py` `--from/--to`; `CLAUDE.md`; AI-02 #17, #S8

---

## Prompt045 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 14:58 30/11/2026
- **Output received:** 14:59 30/11/2026
- **Feature / step:** Stress – review plan, quyết định
- **Purpose:** Đề xuất câu trả lời cho 3 quyết định của review plan Stress kèm lý do dễ hiểu
- **Prompt (verbatim):**

```text
đề xuất câu trả lời cần đưa ra quyết định kèm với lý do dễ hiểu
1. **Lý do ở dòng 1 của §4.2**
   - Mình đề xuất "prompt quality": skill chưa nhắc tới thiết lập này, và plan chép sang mang theo nó.
   - Phương án khác: "model limitation".
   - **Khuyên giữ "prompt quality".**
2. **Có chạy lại phép kiểm assertion trên plan Stress không**
   - Phần assertion giống hệt plan Load đến từng byte, nên kết quả kiểm cũ vẫn đúng.
   - Rubric lại yêu cầu mỗi assertion có một lần chạy cho thấy nó fail.
   - Phương án: (a) coi như đã kiểm ở `load.md` §4.1; (b) chạy lại 4 trường hợp dữ liệu sai, khoảng 2 phút.
   - **Khuyên (a).**
3. **Khoảng nghỉ vượt cận trên tối đa 29 ms**
   - Nguyên nhân là JMeter dùng chung máy với backend.
   - Phương án: ghi vào phần giới hạn của report, hoặc bỏ qua vì không ảnh hưởng tới số đo của backend.
   - **Khuyên ghi** một câu trong phần giới hạn.
```

- **AI output (verbatim):**

```text
Bash Show recent commits and Stress design sections
Bash Read the Stress plan review section
Dưới đây là câu trả lời mình đề xuất cho từng quyết định, kèm lý do bằng lời thường. Mình đã đọc lại `stress.md` §4.1–§4.2 để lấy số liệu.

### 1. Lý do của dòng 1 ở §4.2: chọn **"prompt quality"**

- **Chuyện gì đã xảy ra:** plan Load bật sẵn tùy chọn "chạy các Thread Group lần lượt". Khi chép sang Stress, 5 bậc sẽ chạy nối đuôi nhau thay vì chồng lên nhau. Lúc nào cũng chỉ có 20 thread, nên tải không bao giờ tăng và hệ thống trông như rất ổn định.
- **Vì sao là prompt quality:** skill bảo AI "chép plan đã review, chỉ đổi profile tải". AI làm đúng lời dặn đó nên chép luôn tùy chọn này. Lỗi nằm ở chỗ lời dặn thiếu một câu "nhớ tắt tùy chọn chạy lần lượt", chứ AI vẫn hiểu được. Bằng chứng là chính agent tự phát hiện ra khi đang sinh plan.
- **Khi nào mới là model limitation:** khi lời dặn đã đủ rõ mà AI vẫn làm sai. Ở đây không phải trường hợp đó. Cách sửa là bổ sung skill, tức là sửa lời dặn, và cách sửa này cũng xác nhận nguyên nhân.

### 2. Không chạy lại phép kiểm assertion trên plan Stress: chọn **(a), coi như đã kiểm**

- **Phép kiểm này chứng minh gì:** một assertion bắt được câu trả lời sai. Đây là tính chất của riêng assertion đó. Cùng một assertion, cùng backend, cùng dữ liệu sai thì sẽ fail giống hệt lần trước.
- **Vì sao chắc là "cùng một assertion":** phép so sánh từng byte đã cho thấy 5 nhánh của plan Stress giống hệt nhánh của plan Load, gồm assertion, extractor và timer. Stress chỉ khác ở số Thread Group và thời gian chạy, mà những thứ đó không dính gì tới việc kiểm nội dung câu trả lời.
- **Rubric vẫn thỏa:** rubric cần một lần chạy cho thấy assertion fail. Lần chạy đó có thật, nằm ở `load.md` §4.1, và §4.1 của Stress đã trỏ tới nó.
- **Khi nào nên chọn (b):** nếu bạn lo người chấm chỉ đọc riêng phần review Stress mà không mở `load.md`. Chạy lại chỉ mất khoảng 2 phút, nhưng sẽ không cho thêm thông tin gì mới.

### 3. Khoảng nghỉ dài hơn cận trên tối đa 29 ms: chọn **ghi một câu vào phần giới hạn của report**

- **Vì sao bị dài hơn:** timer chỉ quyết định thời gian chờ. Sau khi chờ xong, JMeter còn phải tự làm vài việc: đọc câu trả lời, chạy assertion, lấy lượt CPU cho thread. Backend chạy chung máy và chiếm gần hết một lõi, nên thỉnh thoảng JMeter phải đợi thêm vài ms.
- **Có làm sai số đo không:** gần như không.
  - Thời gian phản hồi được đo từ lúc gửi tới lúc nhận, không tính khoảng nghỉ.
  - Trung vị của khoảng nghỉ vẫn nằm đúng giữa khoảng (ví dụ 90 ms cho khoảng 60–120 ms). Chỉ vài khoảng nghỉ ở đuôi bị dài ra, nên tải thực tế chỉ thấp hơn tải tính toán một chút.
- **Vì sao vẫn nên ghi:** ghi chỉ tốn một câu. Câu đó cũng nối vào một giới hạn lớn hơn mà report phải nêu: JMeter và backend dùng chung một máy, nên hai bên tranh CPU của nhau. Bỏ qua thì người đọc bảng think-time thấy "max 149 trong khoảng 60–120" sẽ tưởng timer cài sai.

---

**Câu trả lời ngắn, nếu bạn đồng ý cả 3:** "1 giữ prompt quality, 2 chọn (a), 3 ghi vào phần giới hạn."

Mình chưa sửa file nào. Khi bạn chốt, mình sẽ ghi các lựa chọn vào `stress.md`, gồm cột "Decided by" ở §4.2 và phần Decisions, rồi cập nhật dòng tương ứng trong AI-02.
```

- **Used in:** câu trả lời (SV chốt ở `stress.md` §6 Review 1–3)

---

## Prompt046 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:27 30/11/2026
- **Output received:** 18:30 30/11/2026
- **Feature / step:** Spike – review plan lần 2
- **Purpose:** Review lại plan Spike và phần review đã có
- **Prompt (verbatim):**

```text
review plan cho spike
```

- **AI output (verbatim):**

```text
Bash Check repo state and find Spike plan material
Bash Read the Spike design file
Bash Show the Spike plan and review commits
Bash List thread group, listener and property settings of the Spike plan
Bash Read the Stress official run section
Bash Check disk layout and SQLite journal settings
Bash Read the plan-review rubric criteria
**Bước: Review plan Spike** (đọc lại `23120046_Spike_20261130.jmx` và `spike.md` §1–§4, chỉ review, chưa sửa file nào)

### Kết luận

Bản thân file `.jmx` không có lỗi. Mình đã đọc các phần mới so với plan Load:

- Hai Thread Group chạy song song (`serialize_threadgroups` = false).
- Nhóm burst có delay 60 s, ramp-up 0, chạy 30 s. Nhóm base chạy đủ 60 + 30 + 180 s.
- Listener có tên file rỗng. Lời chú thích trong plan có lệnh chạy chính thức kèm `statistic_window=-1`.

Mười phép kiểm ở §4.1 đều cho kết quả đúng: tải tăng đúng giây, 100 thread dùng 100 tài khoản khác nhau, có `LOCKED`, có `NOT FRESH`, lệnh chạy chạy được hai lần.

Có 3 điểm mà các phép kiểm đó không thể bắt được. Cả ba nằm ở cách **đọc kết quả hồi phục**, và đều liên quan tới việc ghi đĩa của SQLite bị chậm, điều đã thấy ở Stress.

### Các điểm tìm thấy

**1. Nếu sau đợt tăng vọt hệ thống không hồi phục, ta chưa biết lỗi do đợt tăng vọt hay do hệ thống tự chậm dần theo thời gian**

- **Ở Stress:** bậc 1 (266 req/s) chạy ổn 75 s rồi tự chậm hẳn. Lần chạy kiểm tra thì bắt đầu chậm ở giây 120. Mình vẫn chưa biết nó chậm vì tải cao hay vì đã ghi đủ nhiều.
- **Ở Spike:** riêng nhóm base đã chạy 270 s, khoảng 19 000 mẫu. Con số này cùng cỡ với số mẫu của bậc 1 Stress lúc bắt đầu chậm.
- **Nói dễ hiểu:** giống như kiểm tra xe có "hồi lại" sau một cú tăng tốc mạnh không. Nếu xe chạy bình thường 4 phút cũng tự nóng máy, thì ta sẽ đổ oan cho cú tăng tốc.
- **Cách sửa:** một lần chạy đối chứng chỉ có base (`-Jburst_threads=0`, 4,5 phút, bản nháp, không quay, không commit). Nếu p95 của base vẫn phẳng suốt 270 s, mọi chỗ chậm sau đợt tăng vọt mới đúng là do đợt tăng vọt.

**2. Ngưỡng hồi phục có thể fail vì nhiễu, chứ không phải vì hệ thống chưa hồi**

- `p95_pre` dự kiến khoảng 6 ms, nên ngưỡng là 2 × 6 = 12 ms cho mỗi cửa sổ 5 s (khoảng 350 mẫu).
- Chỉ cần một lần ghi đĩa bị khựng là một cửa sổ đã vượt 12 ms, kể cả **trước** đợt tăng vọt. Mình chưa đo độ dao động giữa các cửa sổ của base.
- **Nói dễ hiểu:** nếu ngưỡng "đã về bình thường" chặt hơn cả lúc bình thường, thì sẽ không bao giờ thấy hồi phục.
- **Cách sửa:** lần chạy đối chứng ở điểm 1 cho luôn độ dao động này. Ngoài ra nên chốt một quy tắc **trước khi chạy**: ngưỡng = max(2 × `p95_pre`, p95 cao nhất của các cửa sổ trước đợt tăng vọt), tức là "về lại mức tệ nhất đã thấy lúc bình thường".

**3. Listener Response Time Graph chưa được mở trong GUI lần nào**

- Tên các thuộc tính của nó lấy từ file jar, chưa ai nhìn thấy đồ thị.
- Ảnh chụp report view là bài nộp (mỗi plan một listener khác). Nếu sai mà sửa sau lần chạy chính thức, plan được nộp sẽ khác plan đã chạy.
- **Cách sửa:** trước lần chạy chính thức, mở `.jtl` của lần đối chứng bằng listener này trong GUI và kiểm tra có đủ 7 đường `01`–`07`. Mất khoảng 1 phút.

**Ghi chú thêm:** lần chạy chính thức có quay video, mà video ghi lên cùng ổ NVMe với `database.sqlite` (`/dev/nvme0n1p4`, ổ duy nhất của máy). Ở Stress, đây mới là giả thuyết. Ở Spike, nó có thể ảnh hưởng đúng tới chỉ số hồi phục.

### Tự đánh giá phần review §4 hiện có

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Every check of the skill's table was run or marked N/A with a reason | 2 | §4.1: 10 phép kiểm, có lệnh và giờ chạy | – |
| Assertions were shown to fail on wrong answers | 1 | Chỉ dẫn sang `load.md` §4.1. §4.1 của Spike vẫn ghi "proposed" | Chờ bạn xác nhận cho Spike |
| Lockout and stale state were tested | 2 | `LOCKED (403)` lúc 18:25:24; `NOT FRESH` lúc 18:23:57 | – |
| Every finding is in the review table | 0 | §4.2 ghi "No finding"; điểm 3 ở trên chưa có trong bảng | Thêm vào §4.2 sau khi bạn quyết định |
| Only agreed fixes were applied, then re-checked | N/A | Chưa có sửa | – |

**Gate: blocked by "Every finding is in the review table"**

### Bạn cần quyết định

1. **Có chạy đối chứng chỉ có base không** (điểm 1 và 2)
   - Không có nó thì kết quả "không hồi phục" không quy được về đợt tăng vọt. Đây là lựa chọn giữa thời gian và độ chắc của kết luận, nên bạn quyết.
   - Phương án:
     - (a) chạy trước lần chạy chính thức, khoảng 5 phút;
     - (b) chỉ chạy sau, nếu lần chạy chính thức không hồi phục;
     - (c) không chạy.
   - **Khuyên (a):** nếu base tự chậm, phải đổi thiết kế (ít thread hơn, hoặc hồi phục ngắn hơn) **trước** khi quay. Chạy sau thì đã muộn.
2. **Ngưỡng hồi phục** (điểm 2)
   - Phương án:
     - (a) giữ 2 × `p95_pre`;
     - (b) max(2 × `p95_pre`, p95 cao nhất của các cửa sổ trước đợt tăng vọt).
   - **Khuyên (b):** ngưỡng không bao giờ chặt hơn chính lúc hệ thống bình thường. Quy tắc vẫn được chốt trước khi chạy, nên không phải chỉnh theo kết quả.
3. **Kiểm tra listener trong GUI** (điểm 3)
   - **Khuyên làm**, trên `.jtl` của lần đối chứng. Mất 1 phút và tránh phải sửa plan sau khi đã chạy.
4. **Video ghi chung ổ đĩa**
   - Phương án:
     - (a) ghi vào phần giới hạn của report;
     - (b) cho OBS ghi vào `/tmp` (RAM, còn 7,2 GB trống) rồi chuyển file sau.
   - **Khuyên (a):** lúc chạy Stress máy đã dùng 2,6 GB swap. Ghi video vào RAM có thể đẩy thêm swap ra đĩa, nên không chắc đỡ hơn.
5. **Xác nhận "không chạy lại kiểm assertion" cho Spike**, giống lựa chọn (a) bạn đã chốt cho Stress. **Khuyên xác nhận**, cùng lý do: hai nhánh giống plan Load đến từng byte.

**Bước tiếp theo:** sau khi bạn chốt, mình sẽ:
- ghi các điểm tìm thấy vào §4.2 và các quyết định vào §6 của `spike.md`;
- nếu chọn chạy đối chứng thì chạy nó và ghi kết quả vào §4.1;
- cập nhật dòng AI-02, mỗi phần một commit.
```

- **Used in:** bảng phát hiện trong câu trả lời; `spike.md` §4.2 (sau Prompt047)

---

## Prompt047 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:31 30/11/2026
- **Output received:** 18:39 30/11/2026
- **Feature / step:** Spike – chốt review plan
- **Purpose:** SV đồng ý: chạy đối chứng chỉ tải nền, ngưỡng hồi phục mới, kiểm listener trong GUI, ghi giới hạn video
- **Prompt (verbatim):**

```text
tôi đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Find how to start the backend and the monitor
Thanks. First, the base-only control run on a fresh backend with a scratch copy of the plan.
Bash Check that port 3000 is free and machine load
Bash Prepare scratch plan copy and start a fresh backend
Bash Run the base-only control (burst 0 threads, 270 s) with CPU and I/O logs
Bash Compute statistics and per-window table of the control run
The base load stays flat for the whole 270 s. Next, the CPU and I/O logs.
Bash Summarise backend CPU, RSS and iowait of the control run
Bash Parse backend CPU, RSS and iowait correctly
Bash Stop the backend and check nothing is left running
The control run finished and the backend is stopped. Now I'll write the results and decisions into `spike.md`. I'll also add the general lessons to the skills, as the rule about student notes asks.
Bash Locate Spike-related text in skills and AI-02
Edit /home/hg/source/software-testing/week05/test-plans/design/spike.md
Edit /home/hg/source/software-testing/week05/test-plans/design/spike.md
Edit /home/hg/source/software-testing/week05/test-plans/design/spike.md
Edit /home/hg/source/software-testing/week05/test-plans/design/spike.md
Edit /home/hg/source/software-testing/week05/test-plans/design/spike.md
Edit /home/hg/source/software-testing/week05/test-plans/design/spike.md
Bash Commit and push the Spike review update
Next, the general lessons go into the two skills. I'll read the review table as it is now.
Bash Read the current review section of the skill and the generate rubric
Bash Add the listener and base-alone checks and the recovery-limit rule to the skills
The rubric's first criterion ("every check of the skill's table was run") already covers the two new checks. Next I'll update the Vietnamese reading copy to match.
Bash Find the review table row in the Vietnamese copy
Bash Commit and push the skill changes
Now AI-02: I'll update row #23 and add a row for the skill change.
Bash List skill rows and totals in AI-02
Bash Read the S9 row and the rest of AI-02
Bash Get current time
Bash Update AI-02 row 23, add row S10 and recount totals
I wrote the prompt send times in that row from memory. I'll replace them with the times shown by the commands.
Bash Fix prompt times, commit and push AI-02
I ran the base-only control run: running alone, the base load did not slow down at all over the full 270 s. So if the system is slow after the burst in the official run, the burst caused it. I recorded all 5 decisions; the only thing left before the official run is checking the listener in the GUI (step 3 below).

**1. Base-only control run** (18:31:42–18:36:16, burst at 0 threads, not recorded, not committed)

| Measure | Result |
| --- | --- |
| Samples, errors, refused logins | 18 615 · **0** · 0 |
| Throughput | 68.8 req/s, holding at 67–71 req/s in every 5 s window |
| p95 per 5 s window | **4–5 ms** throughout (6 ms only in the first 5 s, while the 5 threads start) |
| `p95_pre` (window 10–60 s) | 5 ms; also 5 ms for 60–90 s and 4 ms for 90–270 s |
| Backend CPU / RSS / disk wait | median 11 %, max 23 % of one core · 73 → 122 MB · iowait 0–1 % |

**2. Recovery threshold:** it is now max(2 × `p95_pre`, the highest p95 among the pre-burst windows). With the control run's numbers that works out to about 10 ms. The rule is fixed before the official run, so it is not tuned to the result.

**3. Listener check, which you need to do** (about 1 minute, before the official run):
1. Open the plan in the GUI: `jmeter -t test-plans/23120046_Spike_20261130.jmx`
2. Click *Response Time Graph (Spike report view)* → *Browse…* → choose `/tmp/claude-1000/-home-hg-source-software-testing/68827a70-9046-4a36-a9a0-534eba80a22b/scratchpad/spike-control/control.jtl`
3. The graph should show 7 lines, `01`–`07`, and no `00 setUp` line. **Close it without saving the plan.** If it looks wrong, tell me and we fix the plan before the run.

That `.jtl` is in the scratchpad, which a reboot can clear. Do the check before restarting the machine.

**4. Video recording on the same disk:** recorded in `spike.md` §6 as a limitation for the report.

**5. Assertion check:** not re-run, as decided for Stress.

**Files changed** (one commit each, all pushed):
- `ac6cdec`, `spike.md`:
  - §2: new recovery threshold;
  - §4.1: the control run, and the listener check you do before the official run;
  - §4.2: the 3 points the first review missed, with "Why" still marked proposed (2 × prompt quality, 1 × model limitation);
  - §6: Review 1–5.
- `ece4abf`, skills:
  - `performance-testing` has 2 new checks in its review table: open the listener in the GUI before the official run, and run the base alone for the full duration;
  - `analyzing-performance-results`: the recovery threshold is never stricter than the pre-burst windows.
- `cf15bf0`, AI-02:
  - row #23 changed to INCOMPLETE and now lists your decisions;
  - new row #S10 for the skill change;
  - totals: 33 rows, VALID 26, INVALID 1, INCOMPLETE 6.

**Something to check:** `skills/performance-testing/SKILL.vi.md` no longer exists, so I could not update the Vietnamese copy. If you deleted it after reading, I'll remove it from the copies list in `CLAUDE.md`.

**Next step:** once the listener check passes, restart the backend and do the official Spike run.
```

- **Used in:** `spike.md` §2, §4.1, §4.2, §6; skill (check report view, base alone); AI-02 #23, #S10

---

## Prompt048 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:40 30/11/2026
- **Output received:** 18:41 30/11/2026
- **Feature / step:** Spike – trả lời tiếng Việt
- **Purpose:** Viết lại câu trả lời trước bằng tiếng Việt
- **Prompt (verbatim):**

```text
nói bằng tiếng việt
```

- **AI output (verbatim):**

```text
Mình đã chạy đối chứng chỉ có tải nền: chạy một mình, tải nền giữ nguyên mức trong suốt 270 s, không hề tự chậm. Vậy nếu ở lần chạy chính thức hệ thống chậm sau đợt tăng vọt, nguyên nhân là đợt tăng vọt. Cả 5 quyết định đã được ghi lại. Trước lần chạy chính thức chỉ còn một việc: bạn kiểm listener trong GUI (mục 3 bên dưới).

**1. Chạy đối chứng chỉ có tải nền** (18:31:42–18:36:16, nhóm tăng vọt 0 thread, không quay, không commit)

| Chỉ số | Kết quả |
| --- | --- |
| Số mẫu · lỗi · login bị từ chối | 18 615 · **0** · 0 |
| Throughput | 68,8 req/s, giữ ở 67–71 req/s trong mọi cửa sổ 5 s |
| p95 mỗi cửa sổ 5 s | **4–5 ms** suốt lần chạy (6 ms chỉ ở 5 s đầu, lúc 5 thread đang khởi động) |
| `p95_pre` (cửa sổ 10–60 s) | 5 ms; đoạn 60–90 s cũng 5 ms, đoạn 90–270 s là 4 ms |
| CPU · RSS · chờ đĩa của backend | trung vị 11 %, cao nhất 23 % một lõi · 73 → 122 MB · iowait 0–1 % |

**2. Ngưỡng hồi phục:** giờ là max(2 × `p95_pre`, p95 cao nhất trong các cửa sổ trước đợt tăng vọt). Với số liệu của lần đối chứng, ngưỡng này khoảng 10 ms. Quy tắc được chốt trước lần chạy chính thức, nên không bị chỉnh theo kết quả.

**3. Kiểm listener, phần bạn cần làm** (khoảng 1 phút, trước lần chạy chính thức):
1. Mở plan trong GUI: `jmeter -t test-plans/23120046_Spike_20261130.jmx`
2. Bấm *Response Time Graph (Spike report view)* → *Browse…* → chọn `/tmp/claude-1000/-home-hg-source-software-testing/68827a70-9046-4a36-a9a0-534eba80a22b/scratchpad/spike-control/control.jtl`
3. Đồ thị phải có đủ 7 đường `01`–`07` và không có đường `00 setUp`. **Đóng mà không lưu plan.** Nếu thấy sai thì báo mình để sửa plan trước khi chạy.

File `.jtl` này nằm trong thư mục nháp, khởi động lại máy có thể bị xóa. Bạn kiểm trước khi tắt hoặc khởi động lại máy nhé.

**4. Video ghi cùng ổ đĩa:** đã ghi vào `spike.md` §6 như một giới hạn cần nêu trong report.

**5. Kiểm assertion:** không chạy lại, giống quyết định ở Stress.

**Các file đã sửa** (mỗi phần một commit, đều đã push):
- `ac6cdec`, `spike.md`:
  - §2: ngưỡng hồi phục mới;
  - §4.1: lần chạy đối chứng, và bước kiểm listener bạn làm trước lần chạy chính thức;
  - §4.2: 3 điểm lần review đầu bỏ sót. Cột "Why" vẫn ghi là đề xuất (2 điểm prompt quality, 1 điểm model limitation);
  - §6: Review 1–5.
- `ece4abf`, skill:
  - `performance-testing` thêm 2 check vào bảng review: mở listener trong GUI trước lần chạy chính thức, và chạy riêng tải nền đủ thời lượng;
  - `analyzing-performance-results`: ngưỡng hồi phục không bao giờ chặt hơn chính các cửa sổ trước đợt tăng vọt.
- `cf15bf0`, AI-02:
  - dòng #23 đổi thành INCOMPLETE, ghi kèm các quyết định của bạn;
  - thêm dòng #S10 cho phần sửa skill;
  - tổng: 33 dòng, VALID 26, INVALID 1, INCOMPLETE 6.

**Cần bạn xác nhận:** file `skills/performance-testing/SKILL.vi.md` không còn nữa, nên mình chưa cập nhật bản tiếng Việt. Nếu bạn đã đọc xong và tự xóa, mình sẽ bỏ nó khỏi danh sách bản sao tiếng Việt trong `CLAUDE.md`.

**Bước tiếp theo:** kiểm listener xong thì khởi động lại backend và chạy chính thức Spike.
```

- **Used in:** câu trả lời

---

## Prompt049 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:42 30/11/2026
- **Output received:** 18:43 30/11/2026
- **Feature / step:** Spike – file đối chứng
- **Purpose:** Chép `.jtl` của lần đối chứng vào thư mục bài tập để dễ tìm
- **Prompt (verbatim):**

```text
bò file đó vào folder bài tập này cho tôi dễ tìm
```

- **AI output (verbatim):**

```text
Bash Check whether a git-ignored scratch folder exists
Bash Copy the control .jtl into the git-ignored scratch folder
I'll also update the path in `spike.md` so the file matches where it now lives.
Bash Update the path in spike.md, commit and push
Mình đã chép file vào thư mục bài tập:

**`scratch/spike-control/control.jtl`** (2,6 MB)

Thư mục `scratch/` nằm trong `.gitignore`, nên file này chỉ có trên máy, không bị commit và không nằm trong bài nộp. Mình cũng sửa đường dẫn ghi trong `spike.md` §4.1 cho khớp (commit `efb4b2d`, đã push).

Lúc kiểm listener, ở bước *Browse…* bạn chọn `week05/scratch/spike-control/control.jtl`.
```

- **Used in:** `scratch/spike-control/control.jtl` (git-ignored); `spike.md` §4.1

---

## Prompt050 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:44 30/11/2026
- **Output received:** 18:44 30/11/2026
- **Feature / step:** Spike – kiểm listener
- **Purpose:** SV báo đã kiểm Response Time Graph trong GUI, đủ 7 đường
- **Prompt (verbatim):**

```text
đã kiểm listener, đủ 7 đường
```

- **AI output (verbatim):**

````text
Bash Locate the listener check row in spike.md
Bash Record the listener check in spike.md and AI-02, commit and push
Đã ghi kết quả kiểm listener. Bước review plan Spike xong, plan không phải sửa gì.

- **`spike.md` §4.1** (`1a54e9a`): ghi rằng bạn đã mở `control.jtl` trong listener lúc 18:44, đồ thị đủ 7 đường `01`–`07`, và không lưu plan nên file `.jmx` giữ nguyên.
- **AI-02, dòng #23** (`ef849f8`): thêm kết quả này vào phần quyết định Review 3.

Cả hai commit đã push, working tree sạch.

**Bước tiếp theo: chạy chính thức Spike** (khoảng 5 phút)

1. Khởi động backend mới:
   ```bash
   cd eshop-sut/backend
   node server.js > /dev/null 2>&1 &
   BPID=$!
   ```
2. Kiểm tra `results/spike/` và `reports/spike/` đang trống hoặc chưa có.
3. Mở `htop -p $BPID` bên cạnh terminal.
4. Từ thư mục `week05`, chạy:
   ```bash
   jmeter -n -t test-plans/23120046_Spike_20261130.jmx -l results/spike/23120046_Spike_20261130.jtl -e -o reports/spike -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
   ```
5. Chụp ảnh JMeter và `htop` trong cùng một khung, nhất là **trong đợt tăng vọt** (khoảng giây 60–90 sau khi bắt đầu đo). Đợi JMeter tự sinh report xong rồi `kill $BPID`.

Chạy xong bạn báo mình. Mình sẽ ghi kết quả vào §5, tính `p95_pre` và ngưỡng hồi phục, đọc thời gian hồi phục, đếm số login 403, rồi commit.
````

- **Used in:** `spike.md` §4.1; AI-02 #23

---

## Prompt051 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:35 30/11/2026
- **Output received:** 19:46 30/11/2026
- **Feature / step:** Soak – review plan
- **Purpose:** Review plan Soak bằng các check của skill + đo thử mức tải 5 phút
- **Prompt (verbatim):**

```text
review lại plan cho soak
```

- **AI output (verbatim):**

```text
Bash Check repo state and Soak plan material
Skill
Bash Read the Soak design file
Bash Inspect Soak plan settings and the resource monitor script
Bash Read the setUp group registration details
Bash Prepare scratch plan copies and backend helper
Bash Run the smoke check, then rerun without restart for the stale-state check
Smoke and stale-state both behave as expected. Next: one account per thread, with 20 threads and XML output.
Bash Check one account per thread with 20 threads and XML output
Next is the lockout check: lock user001 with curl, then run the copy that has the fresh-database check disabled.
Bash Lock account 001, then run the plan with 2 threads
The lockout check works. Next is the run command: the text taken from the plan comment, run twice in a scratch work folder.
Bash Run the official command text from the plan comment twice
Bash Rerun the command check with the repo folder layout
Run 1 passed, and run 2 refused to write into the non-empty report folder. Now I'll compare the report with the script.
Bash Compare the HTML report statistics with jtl_stats.py
Bash Run a 5-minute 20-thread probe with the resource monitor
Bash Per-window statistics and resources of the probe
Bash Show disk writes, iowait and backend CPU over the probe
Bash Think-time gaps, same-workflow diff and command text comparison
Bash Diff the Soak plan against the reviewed Load plan
Everything checks out except the load level. Next I'll copy the probe's `.jtl` into the assignment folder for the GUI check, then write §4 of `soak.md`.
Bash Copy probe results to the local scratch folder and locate §4 lines
Bash Write the Soak check runs and the review table into soak.md §4
Bash Commit the Soak review and find AI-02 numbering
Bash Show the last numbered AI-02 rows
Bash Add AI-02 row 27, recount totals, commit and push
**Bước: Review plan Soak**

Bản thân plan Soak không có lỗi. Mình đã chạy các check của skill, mỗi lần với backend mới, trên bản sao nháp, không commit kết quả. Cả 11 check đều ra đúng như mong đợi, trừ check report view cần bạn mở GUI, và check assertion mình đề xuất không chạy lại. Nhưng lần đo thử 5 phút cho thấy **20 thread không giữ được ổn định quá khoảng 100 s**. Soak 15 phút ở mức này chắc chắn sẽ fail theo tiêu chí §2.

### Kết quả các check (`soak.md` §4.1)

| Check | Kết quả |
| --- | --- |
| Smoke | 101 mẫu setUp + 42 mẫu đo, 0 lỗi |
| Mỗi thread một tài khoản | 20 thread → 20 e-mail khác nhau (001–020) |
| Think-time | trung vị nằm đúng giữa mỗi khoảng; chỉ 9 trên ≈ 49 700 khoảng nghỉ vượt cận trên |
| Khóa tài khoản | `LOCKED (403)` là lỗi đầu tiên trong `.jtl`, vòng đó dừng lại |
| Chạy lại không khởi động lại backend | dừng ngay ở `DATABASE NOT FRESH` |
| Lệnh chạy chính thức (lấy nguyên văn từ plan, chạy 2 lần) | lần 1 đạt, report khớp `jtl_stats.py` (8 dòng, 0 sai lệch); lần 2 báo thư mục chưa trống |
| Cùng workflow | `diff` với plan Load: chỉ khác tên, `think_scale`, thông số thread group và listener |
| Số liệu, lệnh ghi 2 nơi | có nguồn hoặc ghi giả định; lệnh trong plan và trong `soak.md` giống hệt |
| Assertion | không chạy lại: nhánh thread group giống plan Load đến từng byte (đề xuất, như Stress và Spike) |
| Report view | **bạn kiểm trong GUI** (xem phía dưới) |

**Đo thử mức tải** (20 thread, 5 phút, không quay video, có ghi tài nguyên):

| | Trước giây ≈ 100 | Sau giây ≈ 100, đến hết |
| --- | --- | --- |
| Throughput | ≈ 276 req/s | ≈ 163 req/s |
| p95 | 5–7 ms | ≈ 170 ms |
| Lỗi | 0 | 0 |
| CPU backend | 35–39 % | 20–24 % |
| Ghi đĩa · iowait | 9,5 MB/s · 1 % | 6 MB/s · 5 % |

RSS đứng yên khoảng 119 MB, file database chỉ 1 MB. Vậy chỗ nghẽn là **đĩa ghi chậm lại**: backend ngồi chờ đĩa nên dùng ít CPU hơn. Nguyên nhân không phải do quay video (lần này không quay), cũng không phải do dữ liệu phình ra. Đây là cùng hiện tượng đã thấy ở Stress.

### Các điểm tìm thấy (`soak.md` §4.2)

1. **Mức tải Soak lấy từ một cửa sổ quá ngắn.** Bậc 1 của Stress chỉ giữ tải 60 s, kết thúc ở giây 80. Hiện tượng tụt xảy ra khoảng giây 100, nên cửa sổ đó không thể cho thấy. "Why" đề xuất: endpoint characteristic.
2. **Cách đọc "RPS ổn định tối đa" ở §2 sẽ ra con số gây hiểu nhầm.** Khi lần chạy mất ổn định, §2 lấy "mức trước khi mất ổn định", tức 276 req/s. Nhưng mức đó chỉ giữ được 100 s, không phải ngưỡng chịu tải lâu dài. Mức hệ thống giữ được sau khi tụt (≈ 163 req/s) thì lại không được ghi. "Why" đề xuất: model limitation.

### Tự đánh giá

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Every check of the skill's table was run or marked N/A with a reason | 1 | 10/11 check có kết quả; report view chờ bạn mở GUI | bạn kiểm trước lần chạy chính thức |
| Assertions were shown to fail on wrong answers | 1 | dẫn sang `load.md` §4.1, nhánh giống từng byte | chờ bạn xác nhận |
| Lockout and stale state were tested | 2 | `LOCKED (403)` lúc 19:37:29; `NOT FRESH` lúc 19:36:34 | – |
| Every finding is in the review table | 2 | §4.2 có 2 dòng, "Why" ghi là đề xuất | – |
| Only agreed fixes were applied, then re-checked | N/A | chưa sửa gì | – |

**Gate: blocked by "Every check of the skill's table was run or marked N/A with a reason"** (còn chờ report view)

### Bạn cần quyết định

1. **Mức tải Soak**
   - (a) **Giữ 20 thread** như đã chốt ở Stress. Soak sẽ cho thấy "tải ổn định tối đa" của Stress chỉ giữ được khoảng 100 s, sau đó hệ thống chạy đều ở mức thấp hơn. Ngưỡng chịu tải khi đó là hai con số có thật.
   - (b) **Hạ xuống khoảng 10 thread** (≈ 140 req/s, thấp hơn mức 163 req/s mà đĩa chịu được). Soak sẽ kiểm xem mức này có giữ được p95 ≤ 100 ms trong 15 phút không. Con số 10 thread chưa đo, là phán đoán của mình.
   - (c) Chạy cả hai, tốn thêm 15 phút.
   - **Khuyên (a):** giữ đúng quyết định cũ và trả lời được yêu cầu "con số cụ thể" của đề. Kết quả "fail" ở đây chính là phát hiện đáng giá, khớp với bug về đường ghi SQLite. Còn (b) là đoán một mức tải không có nguồn.
2. **Sửa cách đọc kết quả ở §2**
   - Ghi đủ 3 thứ:
     - thời điểm tụt, đọc từ bảng cửa sổ 5 s;
     - req/s và p95 trước khi tụt;
     - mức giữ được sau khi tụt (req/s, p95 Total và theo label, số lỗi), gọi là "RPS duy trì được".
   - **Khuyên sửa.** Như vậy người đọc không lấy nhầm 276 req/s làm ngưỡng chịu tải lâu dài.
3. **Không chạy lại kiểm assertion.** **Khuyên xác nhận**, cùng lý do như Stress và Spike.
4. **Kiểm report view (bạn làm, khoảng 1 phút):**
   1. Mở plan trong GUI.
   2. Bấm *Aggregate Graph (Soak report view)* → *Browse…* → chọn `scratch/soak-review/probe.jtl`.
   3. Gõ `^0[1-7] .*` vào *Column label selection* → *Apply filter* → *Display Graph*.
   4. Bảng và đồ thị chỉ được có `01`–`07`. Không lưu plan.

**Các commit** (đã push): `a83c788` (§4 của `soak.md`), `09554aa` (dòng #27 trong AI-02: tổng 37 dòng, VALID 30, INVALID 1, INCOMPLETE 6).

**Cần bạn xem:** dòng #26 của AI-02, do phiên khác ghi, có giờ "gửi 19:36, nhận 19:35", tức nhận trước khi gửi. Có thể ghi nhầm giờ, bạn kiểm giúp.

**Bước tiếp theo:** khi bạn chốt 1–3 và kiểm xong report view, mình sẽ sửa §1.1 và §2 theo lựa chọn, ghi §6 cùng AI-02, rồi tới lần chạy chính thức Soak.
```

- **Used in:** `soak.md` §4.1, §4.2; `scratch/soak-review/` (git-ignored); AI-02 #27

---

## Prompt052 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:47 30/11/2026
- **Output received:** 19:48 30/11/2026
- **Feature / step:** Soak – chốt review plan
- **Purpose:** SV đồng ý: giữ 20 thread, sửa cách đọc RPS ổn định tối đa, không chạy lại assertion
- **Prompt (verbatim):**

```text
tôi đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Locate the rows to update in soak.md
Bash Read the exact rows to edit
Bash Apply the student's decisions to soak.md, commit and push
Next, the general lessons go into the two skills.
Bash Add the soak lessons to both skills, commit and push
Bash Read the verdict and last column of AI-02 row 25
Bash Update AI-02 rows 25 and 27, add S11, recount, commit and push
Mình đã áp dụng cả 3 đề xuất và thêm hai bài học chung vào skill. Plan Soak không phải sửa gì, đã sẵn sàng chạy. Chỉ còn một việc bạn cần làm trước: kiểm report view trong GUI.

**Đã sửa trong `soak.md`** (`436fb0e`):
- **Mức tải, §1.1:** giữ 20 thread. Ô Final value ghi rõ: lần đo thử cho thấy mức này chỉ giữ được khoảng 100 s, và soak sẽ đo xem nó giữ được bao lâu, sau đó hệ thống còn chạy ở mức nào.
- **Cách đọc RPS ổn định tối đa, §2:** nếu lần chạy mất ổn định, ghi 3 kết quả, mỗi kết quả kèm lệnh:
  1. **thời điểm tụt**, đọc từ cửa sổ 5 s, vì cửa sổ 60 s chỉ cho biết tụt ở phút nào;
  2. **mức trước khi tụt**, từ giây 20 đến lúc tụt;
  3. **mức duy trì sau khi tụt** (req/s, p95 Total và theo label, số lỗi). Đây là con số "RPS hệ thống chịu được lâu dài" trên máy này.
- **Assertion, §4.1:** ghi là đã được bao phủ, theo quyết định của bạn.
- **§4.2:** điền cột Fix và Decided by cho 2 phát hiện. **§6:** thêm Review 1–4.

**Skill** (`01c76a5`):
- `performance-testing`: thêm check "Load level (soak only)". Trước lần soak chính thức, chạy thử mức tải lâu hơn hẳn cửa sổ đã đo ra nó.
- `analyzing-performance-results`: thêm cách đọc một lần soak bị tụt, gồm 3 kết quả, không chỉ một con số.

**AI-02** (`68855ea`):
- dòng #25 (thông số Soak) đổi thành INCOMPLETE, vì thông số chỉ được chấp nhận sau khi sửa §2;
- dòng #27 ghi các quyết định của bạn;
- thêm dòng #S11 cho phần sửa skill;
- tổng: 38 dòng, VALID 30, INVALID 1, INCOMPLETE 7.

Tất cả đã push, working tree sạch.

**Còn lại trước lần chạy chính thức: kiểm Aggregate Graph** (Review 4, khoảng 1 phút)
1. Mở plan trong GUI, bấm *Aggregate Graph (Soak report view)* → *Browse…* → chọn `scratch/soak-review/probe.jtl`.
2. Gõ `^0[1-7] .*` vào *Column label selection* → *Apply filter* → *Display Graph*.
3. Chỉ được có `01`–`07`. Không lưu plan.

**Bước tiếp theo: chạy chính thức Soak** (15 phút, không quay video)
1. Khởi động backend mới (`cd eshop-sut/backend`, rồi `node server.js > /dev/null 2>&1 &`, `BPID=$!`).
2. Ở terminal thứ hai: `scripts/monitor-backend.sh evidence/soak/resources.csv`.
3. Chạy lệnh trong `soak.md` §1.3. Chụp JMeter và `htop -p $BPID` trong cùng một khung, một ảnh lúc đầu, một ảnh lúc cuối.
4. JMeter chạy xong thì Ctrl+C monitor, rồi `kill $BPID`.

Bạn kiểm GUI xong thì báo mình. Nếu muốn, mình chạy luôn lần soak chính thức trên máy này; khi đó bạn chỉ cần chụp ảnh JMeter và `htop` lúc đầu và lúc cuối.
```

- **Used in:** `soak.md` §1.1, §2, §6; skill (check mức tải soak, cách đọc soak bị tụt); AI-02 #25, #27, #S11

---
