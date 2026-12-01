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

## Prompt053 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:38 29/11/2026
- **Output received:** 22:43 29/11/2026
- **Feature / step:** Load – sinh plan
- **Purpose:** Sinh plan Load theo workflow, mỗi thông số có lý do và nguồn
- **Prompt (verbatim):**

```text
viết plan cho phần Load theo workflow, nếu bạn có đề xuất các thông số nào liên quan thì cần trình bày ngấn gọn lý do, nguồn để đưa ra được con số
```

- **AI output (verbatim):**

```text
Bash List workspace and find load/workflow files
Bash List week05 files and its CLAUDE.md
Bash Read PLAN.md, list test-plans, git log
Bash Read workflow design, its diff, and load.md
Read /home/hg/.claude/projects/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/tool-results/boa9nw8vq.txt
Bash Inspect existing Load jmx and recent prompt log
Bash Check time and running processes
ListAgents
Bash Find which session transcript wrote the Load plan
Bash List recent transcripts, grep for plan name
Bash Summarize user prompts and file writes in other sessions
Bash Inspect what earlier Load attempts did
Bash Read brief Load requirements and committed criteria
Bash Extract lecture slide text pages 5–32
Read /home/hg/source/software-testing/week05/test-plans/23120046_Load_20261129.jmx
Bash Check password hashing cost in backend
Bash Check whether the backend port is in use
Bash Start backend, smoke-run the Load plan with 3 threads, stop backend
Bash Confirm the backend process is stopped
Bash Read AI-02 table structure and last rows
Bash Find this prompt's send time and last logged prompt
Write /home/hg/source/software-testing/week05/test-plans/design/load.md
Bảng tham số đã ghi xong. Giờ mình commit plan (không đụng tới `workflow.md` đang bị sửa lùi) và thêm dòng AI-02.
Bash Commit the Load plan and its parameter table
Now the AI-02 row, inserted after the last row of §3.
Bash Insert the AI-02 row for the Load plan
Bash Update totals, commit AI-02 row, push both commits
Bash Confirm branch is in sync with remote
Plan Load đã xong và đã push. File là [23120046_Load_20261129.jmx](week05/test-plans/23120046_Load_20261129.jmx), bảng tham số nằm ở [load.md](week05/test-plans/design/load.md) §1.

Mình chạy thử nhanh 3 thread × 2 vòng trên backend vừa khởi động lại: 142 mẫu, 0 lỗi, đăng ký đủ 100 tài khoản, 7 bước đều qua assertion. Đây chỉ là lần thử để chắc plan chạy được, không phải lần chạy chính thức, nên không commit kết quả. Backend đã tắt.

**Tham số đề xuất.** Đề, SRS và slide đều không cho số người dùng dự kiến (slide tr. 18 chỉ định nghĩa Load là "tải dự kiến"). Vì vậy mỗi con số dưới đây hoặc lấy từ `workflow.md` (bạn đã duyệt), hoặc ghi rõ là agent tự đề xuất.

| Tham số | Đề xuất | Lý do · nguồn |
| --- | --- | --- |
| Số thread | **50** | Load phải thấp hơn Stress và Spike, mà 3 plan dùng chung 100 tài khoản. 50 là nửa trần 100 thread đã duyệt (`workflow.md` §4), còn chỗ cho Stress / Spike tăng lên. Chọn đúng nửa là agent đề xuất |
| Ramp-up | **60 s** (cứ 1,2 s thêm 1 user) | Để các user không cùng gọi quên mật khẩu một lúc ngay khi bắt đầu. Hướng dẫn JMeter: ramp-up phải "đủ dài để tránh tải quá lớn lúc bắt đầu". 60 s ≈ 2,5 lần thời gian nghĩ trung bình của một vòng (24,5 s, tính từ `workflow.md` §2). Con số 60 là agent đề xuất |
| Thời lượng | **360 s** = 60 s ramp-up + 300 s tải ổn định | 300 s ra khoảng 600 mẫu cho mỗi request, đủ để tính p95 / p99. Ngắn hơn soak 10–15 phút của đề §6, vì soak là bài kiểm thử độ bền riêng. 300 s là agent đề xuất |
| Think-time | `think_scale` = **1** (16–33 s mỗi vòng) | Load mô phỏng người dùng thật nên giữ nguyên think-time của `workflow.md` §2 (đã duyệt) |
| Nghỉ giữa các vòng | **không có** | Mỗi bước đã có think-time riêng, nên tải đưa vào tính thẳng được từ `workflow.md` §2. Agent đề xuất |
| Tải đưa vào | **≈ 14 req/s** (tính ra, không phải chọn) | 50 × 7 request / 24,5 s. Tiêu chí Throughput cần đạt ≥ 95 %, tức ≥ khoảng 13,6 req/s (`workflow.md` §5). Mức này chỉ khoảng 1 % so với lần đo thử backend trả được ≈ 1 950 req/s |
| Timeout, xử lý khi lỗi, tài khoản | 5 s / 30 s; lỗi thì sang vòng mới (Start Next Thread Loop); dòng 1–50 của `users.csv` | Theo `workflow.md` §2–§4 (đã duyệt) |
| Report view | **Summary Report** | Mỗi request một dòng với các chỉ số tổng quát (slide tr. 9–10); p95 lấy từ HTML report. Aggregate Report để dành cho Stress, view theo thời gian cho Spike, để không lặp loại (đề §6). Agent đề xuất cách chia này |
| Baseline | 1 thread, không think-time, 20 vòng | Theo `workflow.md` §5 (đã duyệt), chạy ở bước Review & sửa Load |

Cột **Final value** để trống cho bạn chốt ở bước **Review & sửa Load**. Mọi tham số đều đổi được bằng `-J…` khi chạy, không cần sửa file plan.

**Đã commit và push:**
- `230e9b9 [Load][plan]`: plan và bảng tham số.
- `3876586 [forms]`: dòng AI-02 Artifact #11, tổng giờ là 13 artifact.

⚠️ **Cần bạn quyết định: `test-plans/design/workflow.md` đang bị sửa lùi về bản cũ.** Lúc 22:33 file bị ghi lại (chưa commit) thành bản có mã P1–P3 và bộ tiêu chí cũ lấy ngưỡng 3,9 s / 8 s từ slide, tức bản bạn đã bỏ. Có thể do một tab VS Code còn mở bản cũ rồi lưu đè. Mình không commit thay đổi này, và bảng tham số ở trên dựa trên bản đã commit. Nếu đúng là lưu nhầm, bạn khôi phục bằng `git restore test-plans/design/workflow.md`.
```

- **Used in:** `test-plans/23120046_Load_20261129.jmx`, `test-plans/design/load.md` §1; AI-02 #11

---

## Prompt054 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:51 29/11/2026
- **Output received:** 22:51 29/11/2026
- **Feature / step:** Load – workflow
- **Purpose:** Khôi phục `workflow.md`
- **Prompt (verbatim):**

```text
khôi phục workflow.md
```

- **AI output (verbatim):**

```text
Bash Restore workflow.md to the committed version and verify
Mình đã khôi phục `test-plans/design/workflow.md` về bản đã commit. Working tree giờ sạch, không còn thay đổi nào chưa commit.

Mình đã kiểm tra lại file:
- Không còn mã P1–P3.
- §5 là bộ tiêu chí lần 2 mà bạn đã duyệt, lấy ngưỡng từ baseline và dùng `p95_base`.

Nếu file này còn mở trong một tab VS Code, bạn nên đóng tab đó hoặc chọn "Revert File", rồi đừng bấm lưu. Nếu tab cũ được lưu lại, nó sẽ ghi đè bản cũ lên lần nữa.
```

- **Used in:** `test-plans/design/workflow.md`

---

## Prompt055 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:52 29/11/2026
- **Output received:** 22:52 29/11/2026
- **Feature / step:** Load – review plan
- **Purpose:** Giải thích file `.jmx` và các chỗ cần chú ý khi review
- **Prompt (verbatim):**

```text
file jmx này có ý nghĩa gì và nếu như cần review thì những chỗ nào cần dành nhiều sự quan tâm
```

- **AI output (verbatim):**

````text
## File `.jmx` này là gì

`.jmx` là file kịch bản (test plan) của JMeter, viết bằng XML. File mô tả **mỗi người dùng ảo (thread) làm gì, theo thứ tự nào, kiểm tra kết quả ra sao**, và **có bao nhiêu người, chạy trong bao lâu**. JMeter đọc file này để sinh tải lên backend, rồi ghi từng request vào file `.jtl`. Mở trong JMeter GUI thì nó hiện thành cây như sau:

```
Test Plan 23120046_Load_20261129
├─ User Defined Variables   think_scale → thời gian nghĩ của từng bước
├─ HTTP Request Defaults     localhost:3000, timeout 5 s / 30 s
├─ HTTP Header Manager       Content-Type: application/json
├─ setUp Thread Group        đăng ký 100 tài khoản từ users.csv (không tính vào kết quả)
├─ Thread Group "Load"       50 thread, ramp-up 60 s, chạy 360 s, lặp tới hết giờ
│   ├─ CSV products.csv, orders.csv
│   ├─ Assert status 200 (áp cho mọi bước)
│   └─ 01 Forgot → 02 Reset → 03 Login → 04 Search → 05 Detail → 06 Cart → 07 Checkout
│        (mỗi bước có timer nghĩ, extractor lấy biến, assertion kiểm tra body)
└─ Summary Report            report view của Load
```

## Khi review, nên dồn sự chú ý vào đâu

Thứ tự dưới đây là từ quan trọng nhất trở xuống. Bốn chỗ đầu khớp đúng các lỗi mà đề §6 yêu cầu soát: thread count, ramp-up / think-time, assertion yếu, xử lý khóa tài khoản.

**1. Thread Group: số thread, ramp-up, thời lượng** ([jmx:165-179](week05/test-plans/23120046_Load_20261129.jmx#L165-L179))
- 50 / 60 s / 360 s là con số agent tự đề xuất, không có tài liệu nào bắt buộc. Đây là chỗ bạn cần chốt.
- Lưu ý: `duration` = 360 s **đã gồm** ramp-up, nên tải đầy đủ chỉ kéo dài 300 s.
- Câu hỏi để soát: 50 user có phải "tải dự kiến" hợp lý không? Ramp-up 60 s có đủ trải đều người dùng chưa?

**2. Think-time và vị trí timer** ([jmx:11-80](week05/test-plans/23120046_Load_20261129.jmx#L11-L80), các timer ở L266, L298, L353, L388, L429, L470)
- Trong JMeter, timer chạy **trước** request chứa nó. Ví dụ timer "Think 3–6 s (reads the code)" nằm dưới `02 Reset` nghĩa là nghỉ *trước khi* reset. Thứ tự này đúng `workflow.md` §2, nhưng nhìn tên dễ hiểu nhầm.
- Không có khoảng nghỉ giữa các vòng: checkout xong là quay lại quên mật khẩu ngay. Bạn xem có thực tế không.
- Cần kiểm tra `think_scale=0` có thật sự về 0 không, vì baseline dựa vào đó.

**3. Độ mạnh của assertion** (đề hay nêu "weak assertions")
- [jmx:393-400](week05/test-plans/23120046_Load_20261129.jmx#L393-L400), chi tiết sản phẩm: so `$.id` (số) với `${product_id}` (chuỗi).
  - Lần chạy thử cho thấy id đúng thì **đạt**.
  - Nhưng chưa ai kiểm tra chiều ngược lại: id sai hoặc `200 {}` có thật sự bị đánh **fail** không. Nên thử bằng một CSV sai id.
- [jmx:368-375](week05/test-plans/23120046_Load_20261129.jmx#L368-L375), tìm kiếm: `$[*].id` chỉ cần **một** phần tử trùng id. Bạn xem như vậy đã đủ chưa.
- [jmx:239-246](week05/test-plans/23120046_Load_20261129.jmx#L239-L246) và [L482-489](week05/test-plans/23120046_Load_20261129.jmx#L482-L489): regex `[0-9]{4}` và `[1-9][0-9]*`. Kiểm tra JMeter so khớp toàn chuỗi hay chỉ một phần.
- Không có assertion về thời gian phản hồi. Đó là cố ý: tiêu chí p95 được đánh giá sau, từ `.jtl`.

**4. Xử lý khóa tài khoản** ([jmx:310-332](week05/test-plans/23120046_Load_20261129.jmx#L310-L332), [L170](week05/test-plans/23120046_Load_20261129.jmx#L170))
- Login gọi tên lỗi rõ ràng: `LOCKED` cho 403, `WRONG PASSWORD` cho 401. Khi có lỗi, thread sang vòng mới, nên lỗi không lan sang các bước sau.
- Chỗ còn hở: nếu một tài khoản đã bị khóa (180 s theo code), thread đó vẫn reset thành công rồi login 403 **ở mọi vòng** trong 3 phút. Một sự cố sẽ nhân thành nhiều dòng lỗi. Bạn cân nhắc có cần xử lý thêm không, hay chỉ đếm và báo cáo.
- Plan không tự mở khóa. Việc reset dựa vào khởi động lại backend trước mỗi lần chạy (`workflow.md` §3).

**5. Dữ liệu và tài khoản** ([jmx:225](week05/test-plans/23120046_Load_20261129.jmx#L225), [L259](week05/test-plans/23120046_Load_20261129.jmx#L259), [L291](week05/test-plans/23120046_Load_20261129.jmx#L291), setUp [L113-164](week05/test-plans/23120046_Load_20261129.jmx#L113-L164))
- `__CSVRead(...,1)` và `(...,3)` phải trả về **cùng một dòng** cho cùng một thread, và hai thread không được trùng dòng. Nếu trùng, mã reset bị ghi đè và login sai.
- Đường dẫn `../data/...` tính từ thư mục chứa file `.jmx`.
- setUp dừng toàn bộ test nếu đăng ký lỗi. Vì email không UNIQUE, chạy lại mà **không khởi động lại backend** sẽ làm lẫn tài khoản cũ và mới.

**6. Body của transactional** ([jmx:413](week05/test-plans/23120046_Load_20261129.jmx#L413), [L454](week05/test-plans/23120046_Load_20261129.jmx#L454))
- Tổng tiền do client tự tính (`price × quantity`), vì backend lưu nguyên giá trị client gửi lên (BUG-11).
- Giỏ hàng không được xóa sau checkout (BUG-13), nên RAM sẽ tăng dần. Mục này chủ yếu cần theo dõi ở soak.

**7. Report view và kết quả** ([jmx:493-528](week05/test-plans/23120046_Load_20261129.jmx#L493-L528))
- Ở chế độ CLI, Summary Report trong file **không ghi gì** vì `filename` trống. Số liệu thật nằm trong `.jtl` (tạo bằng `-l`) và HTML report. Trong video, bạn nạp `.jtl` vào Summary Report trên GUI.
- File `.jtl` có cả các dòng `00 setUp register`. Khi tính số liệu phải lọc bỏ các dòng này (HTML report đã lọc sẵn bằng `sample_filter`).

**Ít rủi ro, xem lướt là đủ:** HTTP Defaults (host, port, timeout), Header Manager, các JSON Extractor (giá trị mặc định `NOT_FOUND`).

Cách soát nhanh nhất là mở plan trong JMeter GUI, chạy 1 thread với `think_scale=0`, xem View Results Tree. Sau đó cố ý làm sai một dữ liệu (id sản phẩm, mật khẩu) để chắc assertion thật sự bắt lỗi. Mỗi chỗ AI sai hoặc thiếu mà bạn tìm ra thì ghi vào [load.md](week05/test-plans/design/load.md) §2 ngay lúc sửa.
````

- **Used in:** not used (giải thích trong chat)

---

## Prompt056 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:56 29/11/2026
- **Output received:** 23:00 29/11/2026
- **Feature / step:** Load – review plan
- **Purpose:** Bắt đầu phiên review plan Load; sửa lỗi Markdown của `workflow.md`
- **Prompt (verbatim):**

```text
bắt đầu review & sửa plan Load, các việc sẽ làm trong phiên review plan Load
file workflow bị lỗi md, check và sửa lại
```

- **AI output (verbatim):**

```text
Mình làm `workflow.md` trước vì sửa nhanh. Sau đó chạy các phép kiểm tra cho phiên review Load.
Bash Find markdown tables with mismatched column counts
Bash Fix the three separator rows and scan all tracked md files
Bash Scan all tracked md tables, show the fix
Bash Commit table fix, list AI-02 artifact rows
Bash Find the commit that broke the table separator
Lỗi bảng do lần đổi mã sang tên bước (commit 3867e4d, Artifact #10) gây ra. Mình cập nhật dòng AI-02 đó.
Bash Update AI-02 row #10, commit and push
Bash Check CSV prices and how JSON assertion matches regex
Bash Prepare scratch copies of the plan for checks
Bash Run three check runs against a fresh backend, then stop it
Bash Analyze the check runs: accounts, negative assertions, timers
Bash Inspect sampler data format in the XML results
Bash Look at raw XML result content
Đang phân tích kết quả 3 lần chạy kiểm tra (dữ liệu request nằm trong trường `queryString`, mình sửa lại script đọc).
Bash Analyze accounts, negative assertions and timer gaps
Bash Check the product-detail assertion against an unknown id
Mình đã kiểm tra xong phần khách quan của plan Load. Còn 4 điểm cần bạn quyết định, ở cuối, trước khi mình sửa plan.

`workflow.md` cũng đã sửa xong: 3 bảng §0, §2, §4 có 5 cột tiêu đề nhưng dòng phân cách chỉ có 4 cột, nên không hiển thị thành bảng. Lỗi này do lần đổi mã sang tên bước (commit 3867e4d) gây ra. Mình đã quét mọi file `.md` trong repo, không còn bảng nào lệch cột. Dòng AI-02 #10 cập nhật thành *INCOMPLETE (đề xuất)*. Đã push.

## Các việc trong phiên review Load

1. ✅ Chạy kiểm tra plan: assertion, tài khoản theo thread, timer.
2. ⏳ **Bạn chốt** tham số và các điểm sửa (4 câu hỏi bên dưới).
3. Sửa `.jmx` theo quyết định của bạn. Mỗi chỗ sửa ghi ngay vào bảng "AI sai gì / vì sao" ở [load.md](week05/test-plans/design/load.md) §2, và điền cột Final value ở §1.
4. Chạy **baseline**: 1 thread, không think-time, 20 vòng, backend mới. Lấy `p95_base` của từng bước điền vào `workflow.md` §5.
5. Commit `[Load][review]`, dòng AI-02, push.

## Kết quả kiểm tra

Mỗi lần kiểm tra chạy trên backend vừa khởi động lại, bằng bản sao plan trong scratchpad. Không phải lần chạy chính thức, không commit kết quả. Backend đã tắt.

| Kiểm tra | Kết quả |
| --- | --- |
| 50 thread, mỗi thread một tài khoản riêng | ✅ 50 email khác nhau (dòng 1–50). Bước 1–3 cùng email, mật khẩu reset = mật khẩu login |
| `think_scale=0` (dùng cho baseline) | ✅ 450 mẫu trong 1 s, không có chờ |
| `think_scale=1`, timer chạy *trước* request | ✅ nghỉ 3,5 s trước reset (khoảng 3–6 s), 2,3 s trước login (khoảng 1–3 s) |
| Từ khóa có `'` (lỗi SQL 500) | ✅ bị đánh fail |
| Từ khóa trả về sản phẩm khác id mong đợi | ✅ bị đánh fail |
| Chi tiết sản phẩm id không có (`200 {}`) | ✅ bị đánh fail (`No results for path: $['id']`) |
| Regex mã reset `[0-9]{4}` | ✅ so khớp toàn chuỗi (đã xem mã JMeter: `Matcher.matches()`), nên 5 chữ số sẽ bị đánh fail |
| Tài khoản bị khóa | ✅ bị đánh fail, có tên `LOCKED (403)`, nhưng có 2 vấn đề (câu 2 và 3) |

## 4 điểm bạn cần quyết định

**1. Tham số Thread Group: 50 thread / ramp-up 60 s / 360 s, không nghỉ giữa các vòng**
- Vấn đề: không tài liệu nào cho số người dùng dự kiến. Các con số này là agent đề xuất, lý do và nguồn ở `load.md` §1.
- Vì sao bạn quyết: đề §6 yêu cầu bạn soát xem thread count / ramp-up có thực tế không.
- Lựa chọn: giữ nguyên, hoặc đổi số nào đó.
- Đề xuất: **giữ nguyên**. Tải ≈ 14 req/s, chỉ khoảng 1 % sức chịu của backend, đúng nghĩa "tải dự kiến".

**2. Tài khoản bị khóa thì lỗi lặp lại ở mọi vòng**
- Vấn đề: khi bị khóa, thread đó vẫn reset được nhưng login 403 ở **mọi vòng** cho tới khi hết 180 s. Lần chạy thử cho thấy user001 fail cả 2 vòng. Với think-time thật, một lần khóa thành khoảng 7 vòng lỗi, làm phồng tỉ lệ lỗi.
- Vì sao bạn quyết: đề §6 nêu đích danh "missing account-lockout handling".
- Lựa chọn:
  - (a) giữ nguyên, chỉ đếm số 403.
  - (b) thêm If Controller: gặp `LOCKED` thì thread chờ hết 180 s rồi mới làm vòng mới, giống người dùng thật chờ mở khóa.
  - (c) dừng hẳn thread đó.
- Đề xuất: **(b)**. Một sự cố chỉ tính 1 lỗi; Stress và Spike dùng lại được.

**3. Tên lỗi `LOCKED` bị che trong file `.jtl`**
- Vấn đề: assertion "status 200" đặt chung cho mọi bước chạy **trước**. File `.jtl` dạng CSV chỉ giữ thông báo lỗi đầu tiên, nên dòng login 403 chỉ ghi "code expected to equal…", mất chữ `LOCKED` mà `workflow.md` §3 muốn dùng để đếm.
- Vì sao bạn quyết: đây là chỗ sửa chính bản plan AI sinh ra.
- Lựa chọn:
  - (a) bỏ bước login khỏi assertion status chung, vì assertion riêng của login đã kiểm cả 200 / 401 / 403.
  - (b) giữ nguyên, đếm theo mã 403 trong `.jtl`.
- Đề xuất: **(a)**.

**4. Quên khởi động lại backend trước khi chạy**
- Vấn đề: lần chạy thử thứ 3 không khởi động lại backend. setUp vẫn "đăng ký thành công" 100 tài khoản trùng email và khóa cũ vẫn còn, nhưng plan không báo gì. Kết quả lỗi sẽ bị đổ cho hiệu năng.
- Vì sao bạn quyết: thêm một bước vào plan.
- Lựa chọn:
  - (a) thêm bước kiểm tra trong setUp: login `w6.user001` bằng mật khẩu ban đầu. DB mới thì đúng; nếu là DB cũ (mật khẩu đã bị reset) thì **dừng test** kèm thông báo "restart the backend".
  - (b) chỉ dựa vào checklist trước khi chạy.
- Đề xuất: **(a)**.

Bạn trả lời ngắn được, ví dụ "1 giữ, 2b, 3a, 4a", mình sẽ sửa plan, ghi bảng review rồi chạy baseline.
```

- **Used in:** `test-plans/design/workflow.md`, `test-plans/design/load.md` §4

---

## Prompt057 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:45 29/11/2026
- **Output received:** 23:47 29/11/2026
- **Feature / step:** Load – thông số
- **Purpose:** Sửa `load.md` sau khi viết lại `workflow.md`: nguồn của từng con số, thêm think-time / timeout
- **Prompt (verbatim):**

```text
workflow.md đã viết lại -> cần chỉnh sửa trong load.md
- bỏ mọi chỗ dẫn "workflow.md §… (approved)" làm nguồn của con số; mỗi con số dẫn nguồn trong test-plans/design/sources.md hoặc ghi "assumption"; con số nào chưa có nguồn thì để ở cột "AI proposal" và hỏi tôi chốt ở cột Final value;
- thêm vào load.md các chi tiết Load cần dùng mà workflow.md không còn giữ: khoảng think-time từng bước, timeout, tham số baseline, hệ số dung sai p95 so với baseline, số tài khoản cần (≥ số thread) – tất cả là đề xuất, kèm nguồn hoặc "assumption";
- kết quả baseline (p95_base từng label) ghi vào load.md, không ghi vào workflow.md;
- workflow.md chỉ dẫn khi nói về cách làm (ví dụ "workflow.md §5" cho cách xử lý khóa tài khoản, "§6" cho cách đánh giá).
```

- **AI output (verbatim):**

```text
Bash Check repo state and read sources.md
Bash Show jmx diff and read the rewritten workflow.md
Bash Compare jmx ignoring GUI re-save formatting
Write /home/hg/source/software-testing/week05/test-plans/design/load.md
Bash Verify forgot-password stores one code per e-mail
Bash Fix reset-code wording and add Load rows to sources.md
Bash Check AI-02 rows and totals
Bash Get send time of the current prompt
Bash Commit load.md/sources.md, update AI-02, push
Mình đã sửa [load.md](week05/test-plans/design/load.md) theo đúng 4 yêu cầu của bạn và đã push. Plan `.jmx` chưa sửa gì, chờ bạn chốt các ô bên dưới.

**Những gì đã thay đổi:**
- **Nguồn của con số:** không còn chỗ nào lấy `workflow.md` làm nguồn. Mỗi con số giờ dẫn tên nguồn trong `sources.md`, hoặc dẫn code SUT, hoặc kết quả đo, hoặc ghi "Assumption".
  - Con số có nguồn được điền sẵn ở cột Final value, ghi **(proposed)**.
  - Con số chỉ là giả định ghi **student decides**, để bạn chốt.
- **Các chi tiết thêm vào `load.md`:**
  - §1.2: khoảng think-time từng bước.
  - §1.3: timeout.
  - §1.1: số tài khoản ≥ số thread. Nguồn là code `server.js` dòng 74 (mỗi tài khoản chỉ giữ một mã reset) và lần chạy thử 50 thread ra 50 tài khoản khác nhau.
  - §2: hệ số p95 so với baseline.
  - §3: tham số baseline.
- **Kết quả baseline:** bảng `p95_base` cho từng bước nằm ở `load.md` §3, còn trống vì chưa chạy baseline.
- **`workflow.md`** chỉ còn được dẫn khi nói về cách làm: §4 nguyên tắc, §5 khóa tài khoản, §6 cách đánh giá.
- **`sources.md` §3:** thêm 5 dòng cho các tham số Load mới (số tài khoản, `think_scale`, pacing, số vòng baseline, throughput 95 %).
- **AI-02:** dòng #11 đổi thành INCOMPLETE *(đề xuất)*, kèm ghi chú bạn đã sửa phần nguồn. Thêm dòng mới #15 cho lần viết lại `load.md`.

**Lưu ý về file `.jmx`:** file đang có thay đổi chưa commit. Đó là do JMeter GUI lưu lại theo định dạng của nó, nội dung kiểm thử không đổi. Mình sẽ gộp vào commit sửa plan.

## Các ô bạn cần chốt

| # | Ô | Đề xuất của AI | Vì sao bạn phải quyết |
| ---: | --- | --- | --- |
| 1 | Số thread | 50 | Không có nguồn nào cho số người dùng; ISTQB nói con số này phải lấy từ dữ liệu sử dụng thật, mà EShop không có |
| 2 | 6 khoảng think-time | 3–6 / 1–3 / 2–4 / 3–6 / 3–6 / 4–8 s | Đây là ước lượng của agent. Muốn có nguồn thì làm theo MS p&p: bạn tự bấm giờ từng bước trên web, lấy giá trị điển hình t, khoảng nghỉ là t/2 đến 2t |
| 3 | Nghỉ giữa các vòng | không có | Không có nguồn |
| 4 | Timeout kết nối / phản hồi | 5 s / 30 s | Không có nguồn. Phương án khác: phản hồi 10 s, theo NN/g (giới hạn chú ý của người dùng) |
| 5 | Số vòng baseline | 20 | Với 20 mẫu, p95 chỉ dựa vào 1–2 giá trị. Đề xuất 100 vòng (vài giây) |
| 6 | Hệ số p95 so với baseline | × 2 | Không có nguồn (`sources.md` đã ghi assumption) |
| 7 | Throughput đạt / đưa vào | ≥ 95 % | Không có nguồn |

Ramp-up giờ đề xuất **50 s** và duration **350 s**. Nguồn là JMeter manual §3.1 (ramp-up = số thread) và k6 (ramp-up chiếm 5–15 % tổng thời gian). Bản AI sinh để 60 s, tức 16,7 %, hơi vượt khoảng của k6.

Bốn chỗ sửa plan đã ghi ở bảng §4.2, vẫn chờ bạn chốt:
1. Tài khoản bị khóa thì lỗi lặp lại ở mọi vòng → thread chờ hết khóa.
2. Tên lỗi `LOCKED` bị che trong `.jtl` → bỏ bước login khỏi assertion status chung.
3. Không phát hiện quên khởi động lại backend → thêm bước kiểm tra trong setUp.
4. Ramp-up 50 s.

Bạn trả lời ngắn được, ví dụ: "1: 50, 2: giữ, 3: không, 4: 5/30, 5: 100, 6: ×2, 7: 95 %; sửa 1–4". Mình sẽ sửa `.jmx`, chạy baseline, rồi điền `p95_base`.
```

- **Used in:** `test-plans/design/load.md` §1–§3; AI-02 #15

---

## Prompt058 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:14 30/11/2026
- **Output received:** 00:17 30/11/2026
- **Feature / step:** Load – chốt thông số
- **Purpose:** SV chốt thread, timeout, ramp-up, nghỉ giữa vòng, tiêu chí p95, think-time
- **Prompt (verbatim):**

```text
các quyết định
- số thread, timeout (khi nào cần phân tích thì có thể đếm riêng các khoảng thời gian đặc biệt) ghi là assumption -> các thông số đưa ra mà ko có source thì ghi chú lại là assumption
- ramp up ok
- ko thêm thời gian nghỉ giữa các vòng vì giứa các bước đã có think-time rồi
- p95 ko quá 2 lần của baseline
- think time giữ nhưu đề xuất, ghi chú giả định 
bảng AI bị sai hoặc bỏ lỡ, mục 4.2
- dòng tài khoản bị khóa, giữ nguyên plan, chỉ đếm số lần login bị báo 403; ko cần thêm bước chờ hết thời gian khóa
- các dòng còn lại tôi đồng ý
các góp ý cho load.md
- mục 2 xóa tiêu chí throughput >= 95 đi vì trước đây tôi đã bỏ tiêu chỉ này rồi
- mục CPU của backend chỉ là ghi lại thông số, ko dùng để đánh giá có đạt hay ko
```

- **AI output (verbatim):**

```text
Bash Read forgot-password handler
Bash Locate elements to edit in the jmx
Read /home/hg/source/software-testing/week05/test-plans/23120046_Load_20261129.jmx
Bash Apply the three agreed fixes to the Load plan
Bash Validate the edited plan XML
Đã sửa xong 3 chỗ trong plan, file XML hợp lệ. Giờ mình chạy lại các lần kiểm tra để xác nhận từng chỗ sửa hoạt động đúng.
Bash Verify the fixes: fresh run, stale DB stop, LOCKED message
Cả 3 chỗ sửa đều chạy đúng. Giờ mình cập nhật `load.md` theo quyết định của bạn.
Read /home/hg/source/software-testing/week05/test-plans/design/load.md
Bash Apply the student's decisions to load.md and sources.md
Bash Commit the reviewed plan, update AI-02, push
Đã sửa plan Load theo quyết định của bạn, cập nhật `load.md` và đã push. Còn một số cần bạn chốt trước khi chạy baseline: số vòng baseline (ở cuối).

**Đã sửa trong plan [23120046_Load_20261129.jmx](week05/test-plans/23120046_Load_20261129.jmx):**
- Ramp-up mặc định là 50 s, duration 350 s.
- Assertion status 200 chung giờ bỏ qua bước `03 Login`, vì bước login đã tự kiểm tra 200 / 401 / 403. Nhờ vậy dòng 403 trong `.jtl` giữ được thông báo `LOCKED (403)`.
- setUp kiểm tra backend đã được khởi động lại chưa trước khi đăng ký tài khoản. Nếu chưa, test dừng ngay với thông báo `DATABASE NOT FRESH … restart the backend`.
  - Cách kiểm tra khác một chút so với đề xuất trước: gọi quên mật khẩu cho tài khoản test đầu tiên, phải trả 404 (tài khoản chưa có).
  - Lý do: cách login bằng mật khẩu ban đầu phải chạy sau khi đăng ký, và trên DB cũ sẽ cộng thêm một lần sai mật khẩu.
- Tài khoản bị khóa: plan giữ nguyên, chỉ đếm số lần login bị 403.

**Kết quả kiểm tra lại**, mỗi chỗ sửa chạy trên backend vừa khởi động lại:
- Backend mới: 143 mẫu, 0 lỗi.
- Không khởi động lại backend: test dừng sau 1 mẫu, nhóm đo không chạy.
- Tài khoản bị khóa: dòng `03 Login` trong `.jtl` giữ thông báo `LOCKED (403)`.

**Cập nhật trong [load.md](week05/test-plans/design/load.md):**
- 50 thread, timeout 5 s / 30 s và 6 khoảng think-time ghi **(assumption)**. Phần timeout có thêm ghi chú: khi phân tích có thể đếm riêng các phản hồi đặc biệt, ví dụ > 10 s.
- Không có nghỉ giữa các vòng.
- p95 ≤ 2 × baseline ghi (assumption).
- §2 đã bỏ tiêu chí throughput ≥ 95 %. Tải đưa vào, throughput đạt được và CPU / RAM giờ chỉ ghi lại, không dùng để đánh giá đạt hay không.
- Bảng §4.2 đã ghi xong cả 4 dòng với người quyết định là bạn, ngày 30/11. §4.1 thêm 3 dòng kiểm tra sau khi sửa.
- `sources.md` cũng bỏ dòng throughput 95 %.

Mình đã chuyển các con số có nguồn mà bạn không phản đối thành giá trị cuối cùng: 300 s tải ổn định, chạy đến hết giờ, phân phối uniform, `think_scale` = 1, Summary Report. Nếu bạn muốn đổi số nào thì nói mình.

Commit: `858e851 [Load][review]`, `8c2f51c [forms]` (cập nhật dòng AI-02 #11).

**Còn một việc trước khi chạy baseline: số vòng baseline (`load.md` §3).**
- Vấn đề: bạn chưa chốt số này.
- Với 20 vòng, mỗi bước chỉ có 20 mẫu, nên p95 chỉ dựa vào 1–2 giá trị. Mà ngưỡng 2 × p95 baseline lại phụ thuộc vào con số này.
- Lựa chọn: 20 vòng như AI đề xuất, hoặc **100 vòng** (khoảng 700 request, chạy vài giây). Cả hai đều là assumption.
- Mình đề xuất **100 vòng**. Bạn chốt thì mình chạy baseline luôn và điền `p95_base` vào `load.md` §3.
```

- **Used in:** `test-plans/design/load.md` §1, §2, §4.2

---

## Prompt059 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:30 30/11/2026
- **Output received:** 00:33 30/11/2026
- **Feature / step:** Load – review plan
- **Purpose:** Thêm 4 dòng vào bảng "AI sai gì"; baseline 100 vòng
- **Prompt (verbatim):**

```text
Bảng "AI sai gì": thêm 4 dòng cho các lỗi còn thiếu của bản AI sinh:
   - think-time không có nguồn, và khoảng hẹp hơn cách tính của MS p&p;
   - lý do chọn 50 người dùng mâu thuẫn với quyết định tăng tải bằng think_scale;
   - lệnh chạy thiếu "-f" và độ chia biểu đồ;
   - lệnh baseline ghi trong file .jmx khác với lệnh trong load.md.
Baseline chạy 100 vòng; ghi chú là giả định: với 20 vòng thì p95 chỉ dựa vào 1–2 mẫu, 100 vòng ổn định hơn mà chỉ tốn vài giây
```

- **AI output (verbatim):**

```text
Bash Show the commands in the plan comment and load.md
Bash Add review rows 5–8 and unify the commands
Bash Mark proposed reasons and commit the review rows
Bảng review đã có thêm 4 dòng và đã commit. Giờ chạy baseline 100 vòng trên backend vừa khởi động lại.
Bash Run the 100-iteration baseline and read per-label p95
Bash Inspect why the baseline produced no output
`-f` đặt ngay sau `-n` thì JMeter báo lỗi "Could not delete results file /…/week05": nó hiểu sai tham số. Mình thử đổi vị trí `-f`.
Bash Test where -f must go on the JMeter command line
Bash Compare -f positions on fresh scratch folders
Bash Read the -f test errors
Bash Test -f with the Summary Report listener disabled
Bash Run the 100-iteration baseline on a fresh backend
Bash Fill baseline results and the -f finding, commit
Bash Update AI-02 row #11, commit and push
Bảng review đã có thêm 4 dòng, baseline 100 vòng đã chạy xong. Còn một chỗ cần bạn chốt: `-f` bị lỗi với plan hiện tại (ở cuối).

**Bảng review ([load.md](week05/test-plans/design/load.md) §4.2), thêm dòng 5–8.** Cột "Why" do mình đề xuất, bạn sửa nếu muốn:
- **Dòng 5, think-time:** không có nguồn. Khoảng của AI là từ min đến 2 × min, hẹp hơn cách tính của MS p&p (t/2 đến 2t). Giữ nguyên các khoảng, ghi assumption.
- **Dòng 6, 50 user:** AI chọn 50 để Stress / Spike "tăng thêm thread", trong khi tải được tăng chủ yếu bằng `think_scale`. Bỏ lý do đó, 50 ghi là assumption.
- **Dòng 7, lệnh chạy:** thiếu `-f` và độ chia biểu đồ. AI nhầm `summariser.interval` (chỉ là tóm tắt in ra terminal) với độ chia của HTML report (mặc định 60 s, chỉ khoảng 6 điểm trong 350 s). Đã thêm `-Jjmeter.reportgenerator.overall_granularity=5000`. Phần `-f` chờ bạn chốt.
- **Dòng 8, lệnh baseline:** lệnh trong `.jmx` khác lệnh trong `load.md`. Giờ chỉ còn một lệnh, ghi giống nhau ở cả hai nơi.

**Baseline** (1 thread, không think-time, 100 vòng, ghi là assumption kèm lý do bạn đưa ra). Chạy trên backend vừa khởi động lại: 700 mẫu, 0 lỗi, xong trong 5 s. p95 lấy từ HTML report, cùng cách tính với lần chạy chính thức:

| Bước | p95_base (ms) | Max (ms) |
| --- | ---: | ---: |
| 01 Forgot password | 6 | 12 |
| 02 Reset password | 6 | 11 |
| 03 Login | 4 | 9 |
| 04 Search products | 3 | 6 |
| 05 Product detail | 3 | 5 |
| 06 Add to cart | 3 | 8 |
| 07 Checkout | 7 | 63 |

Lưu ý về tiêu chí: 2 × p95 baseline nghĩa là ngưỡng Load chỉ từ 6 đến 14 ms, mà JMeter đo theo đơn vị 1 ms. Vài ms dao động là đủ để không đạt. Mình chỉ báo để bạn biết, không đổi gì.

File `.jtl` và report của baseline đang nằm trong thư mục scratch của mình, không commit vì đây là lần chạy thử. Bạn muốn giữ làm bằng chứng thì nói, mình chép vào repo.

Đã commit và push: `b93fefd`, `0ca3059` (`[Load][review]`), `4358e46` (`[forms]`, cập nhật dòng AI-02 #11).

**Cần bạn chốt: `-f` không chạy được với plan này.**
- Vấn đề: có `-f`, JMeter dừng ngay trước khi chạy với lỗi `Could not delete results file /…/week05`. `-f` xóa file của **mọi** listener trong plan, mà listener Summary Report để trống tên file nên JMeter hiểu thành thư mục đang đứng. Mình đã thử tắt listener đi thì `-f` chạy bình thường. Baseline vì vậy chạy không có `-f`, ghi vào thư mục mới, trống.
- Vì sao bạn quyết: đề §6 yêu cầu plan Load phải có một report view, nên đụng vào listener là đổi plan.
- Lựa chọn:
  - (a) **Bỏ `-f`**: trước lần chạy chính thức, kiểm tra `results/load/` và `reports/load/` đang trống. Lần chạy chính thức chỉ có một lần.
  - (b) Giữ `-f`, đặt tên file cho listener: lúc chạy JMeter sẽ ghi thêm một file kết quả thứ hai, ngược với JMeter best practices §16.7 (càng ít listener càng tốt).
  - (c) Giữ `-f`, tắt listener trong plan, chỉ bật lại trong GUI để nạp `.jtl`: dễ quên, và plan nộp đi sẽ có listener đang tắt.
- Đề xuất: **(a)**. Mình sẽ bỏ `-f` khỏi các lệnh và ghi dòng 7 là "thêm `-f` rồi bỏ, vì xung đột với listener".
```

- **Used in:** `test-plans/design/load.md` §3, §4.2

---

## Prompt060 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:55 30/11/2026
- **Output received:** 00:57 30/11/2026
- **Feature / step:** Load – review plan
- **Purpose:** SV chọn (a), bỏ `-f` khỏi lệnh chạy
- **Prompt (verbatim):**

```text
chọn (a), bỏ -f
```

- **AI output (verbatim):**

```text
Bash Find every -f occurrence to remove
Bash Read the full text of the rows to edit
Bash Remove -f everywhere, record the decision, commit
Bash Update AI-02, push, check result folders
Bash Check JMeter creates missing result folders
Đã bỏ `-f`. Giờ mình kiểm tra JMeter có tự tạo `results/load/` khi thư mục chưa có không.
Bash Read the folder test log
Bash Show the error details
Bash Repeat with existing results/ and reports/ parents
Bash Check whether the .jtl folder was created
Đã chọn (a): bỏ `-f` khỏi mọi lệnh và đã push.

- **Lệnh chạy:** lệnh chạy chính thức và lệnh baseline không còn `-f`, cả trong ghi chú của file `.jmx` lẫn trong [load.md](week05/test-plans/design/load.md) (§1.3, §3, §5).
- **Thay cho `-f`:** §5 có thêm dòng "Before the run": trước lần chạy chính thức phải chắc `results/load/` và `reports/load/` đang trống.
- **Bảng review:** dòng 7 ở §4.2 giờ ghi là thêm `-f` rồi bỏ, vì nó xung đột với listener. Người quyết định là bạn, ngày 30/11.
- **`sources.md`:** dòng về `-f` cũng ghi là không dùng, kèm lý do.
- **Thư mục kết quả:** hai thư mục này hiện chưa có trong repo, chỉ có `results/` và `reports/`. Mình đã thử trên bản sao: khi hai thư mục cha đó đã có, JMeter tự tạo thư mục con `load/` cho `.jtl` và cho report. Vậy lệnh chạy chính thức dùng được ngay, không cần tạo thư mục trước.

Commit: `c55d0c9 [Load][review]` và `d2728d9 [forms]` (cập nhật dòng AI-02 #11).

Bước review Load đã xong. Bước tiếp theo là **chạy chính thức Load**.
```

- **Used in:** `test-plans/design/load.md` §1.3, §4.2; plan Load

---

## Prompt061 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:37 30/11/2026
- **Output received:** 01:38 30/11/2026
- **Feature / step:** Load – baseline
- **Purpose:** Ghi `p95_base` từng bước từ HTML report baseline
- **Prompt (verbatim):**

```text
ghi các thông số do được ở scratch/baseline_load_report/index.html, bảng Statistics, cột 95th pct: ghi p95_base của từng bước vào load.md mục 3 (kèm giờ chạy);  số vòng theo load.md
```

- **AI output (verbatim):**

```text
Bash Locate the baseline report folder
Bash Read the student's baseline statistics and run time
Bash Read the Statistics table rows from the dashboard
Bash Locate the baseline result block in load.md
Bash Replace the baseline result with the student's run, commit
Đang cập nhật dòng AI-02 cho số liệu baseline mới rồi push.
Bash Update AI-02 with the student's baseline, push
Đã ghi `p95_base` từng bước vào [load.md](week05/test-plans/design/load.md) §3 và đã push. Số liệu lấy từ bảng Statistics, cột 95th pct trong `scratch/baseline_load_report/index.html`.

Lần chạy này diễn ra ngày 30/11/2026, từ 01:35:30 đến 01:35:33 (+07), tính theo mẫu đầu và mẫu cuối trong `.jtl`. Mình đã kiểm tra trong `.jtl`: đúng 1 thread, mỗi bước 100 mẫu (100 vòng như `load.md` §3), tổng 700 mẫu, 0 lỗi.

| Bước | p95_base (ms) | Max (ms) |
| --- | ---: | ---: |
| 01 Forgot password | 5.00 | 7 |
| 02 Reset password | 4.95 | 6 |
| 03 Login | 2.00 | 4 |
| 04 Search products | 2.00 | 3 |
| 05 Product detail | 2.00 | 2 |
| 06 Add to cart | 2.00 | 4 |
| 07 Checkout | 5.95 | 39 |
| Total | 4.00 | 39 |

Bảng này thay cho số của lần chạy thử trước đó của mình (00:32), trong `load.md` có ghi chú điều đó. Thư mục `scratch/` không được commit (nằm trong `.gitignore`), nên file `.jtl` và report của lần chạy này chỉ có trên máy.

Theo tiêu chí p95 ≤ 2 × baseline, ngưỡng của lần chạy chính thức là từ 4 ms (login, tìm kiếm, chi tiết, giỏ hàng) đến khoảng 12 ms (checkout).

Đã commit: `9dca9e4 [Load][review]` và `d88c464 [forms]` (cập nhật dòng AI-02 #11).
```

- **Used in:** `test-plans/design/load.md` §3

---

## Prompt062 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:12 30/11/2026
- **Output received:** 03:19 30/11/2026
- **Feature / step:** Skill – viết 2 skill
- **Purpose:** Viết skill `performance-testing` và `analyzing-performance-results`
- **Prompt (verbatim):**

```text
dùng skill /superpowers:writing-skills viết 2 skill cho bài tập này đã thống nhất
```

- **AI output (verbatim):**

```text
Skill
Bash Find which skills were agreed for this homework
Read /home/hg/.claude/projects/-home-hg-source-software-testing/memory/skill-edits-no-long-test-runs.md
Bash Read PLAN skill steps and list existing skills
Bash Read existing skill style and shared rubric
Bash Look at the week04 test-automation skill structure
Bash Read the recent run-procedure lessons and run state
Bash Check resource CSV format and analysis file skeletons
Gom xong bài học. Mình bắt đầu viết script tính số liệu từ `.jtl` cho skill phân tích, và kiểm tra nó khớp số với HTML report của JMeter.
Write /home/hg/source/software-testing/week05/skills/analyzing-performance-results/scripts/jtl_stats.py
Bash Verify the script against two JMeter dashboards
Write /home/hg/source/software-testing/week05/skills/SOURCES.md
Write /home/hg/source/software-testing/week05/skills/performance-testing/SKILL.md
Bash Fix one sentence, view a rubric example
Write /home/hg/source/software-testing/week05/skills/performance-testing/review-rubric.md
Write /home/hg/source/software-testing/week05/skills/performance-testing/templates/scenario-design.md
Skill thứ nhất đã đủ các file. Giờ viết skill `analyzing-performance-results`.
Write /home/hg/source/software-testing/week05/skills/analyzing-performance-results/SKILL.md
Write /home/hg/source/software-testing/week05/skills/analyzing-performance-results/review-rubric.md
Bash Check description lengths and run the script in Markdown mode
Bash Update skills README and install both skills by symlink
Bash Check the skills hold no project-specific values
Bash Commit the two skills separately
Bash Check AI-02 rows, totals and PLAN items
Hai skill đã commit. Giờ mình đánh dấu xong trong `PLAN.md`, thêm 2 dòng AI-02 (#S3, #S4) rồi push.
Bash Get this prompt's send time
Bash Read the two PLAN skill lines
Bash Read the two PLAN skill lines
Bash Tick PLAN items, add AI-02 rows S3/S4, push
Mình đã viết xong 2 skill đã thống nhất trong `PLAN.md` và đã push. Cả hai đã được cài vào `.claude/skills/` nên dùng được ngay. Mình chưa chạy thử skill bằng subagent (lý do ở cuối).

**1. [performance-testing](week05/skills/performance-testing/SKILL.md)**, dùng cho Stress / Spike / Soak.
- **Các bước, gọi bằng tên:** Workflow → Test data → Parameters → Generate the plan → Review the plan → Baseline → Official run.
- **Phần đầu skill** liệt kê 5 loại lỗi AI đã mắc ở plan Load:
  - con số không có nguồn, hoặc lý do mâu thuẫn với thiết kế;
  - assertion chỉ kiểm mã trạng thái;
  - tài khoản bị khóa thì lỗi lặp lại mọi vòng, và tên lỗi `LOCKED` bị che trong `.jtl`;
  - không phát hiện việc quên khởi động lại backend;
  - lệnh chạy sai: `-f` với listener để trống tên file, nhầm `summariser.interval` với độ chia report.
- **Bảng nguồn cho từng thông số** lấy từ ISTQB CT-PT, JMeter, k6, MS p&p, SRE, NN/g và Node.js. Số nào không có nguồn thì ghi "assumption"; file thiết kế không bao giờ được lấy làm nguồn.
- **Kịch bản mới:** chép từ plan đã review, chỉ đổi thread group, `think_scale`, thời lượng và listener. Skill có sẵn lệnh `diff` để chắc workflow giữ nguyên.
- **Bước review** có bảng 8 phép kiểm tra plan, đúng những gì đã làm ở Load.
- Kèm theo: [review-rubric.md](week05/skills/performance-testing/review-rubric.md) và [templates/scenario-design.md](week05/skills/performance-testing/templates/scenario-design.md). Template này theo cấu trúc của `load.md`, dùng để tạo `stress.md` / `spike.md`.

**2. [analyzing-performance-results](week05/skills/analyzing-performance-results/SKILL.md)**, dùng cho Task 2.
- **Các bước:** Statistics → AI analysis → Misreading hunt → Optimisation check.
- **Script [jtl_stats.py](week05/skills/analyzing-performance-results/scripts/jtl_stats.py)** tính:
  - số liệu từng bước: p90 / p95 / p99, throughput, KB/s;
  - lỗi theo bước × mã × thông báo;
  - số liệu theo cửa sổ thời gian, dùng cho Stress / Spike;
  - CPU / RSS và xu hướng bộ nhớ, dùng cho Soak.
- **Đã kiểm tra script:** số khớp hoàn toàn với `statistics.json` của 2 HTML report (baseline của bạn và lần chạy chính thức Load), 0 sai lệch trên 8 nhãn × 9 chỉ số.
- **AI phải được đưa file `.jtl` gốc, không đưa bảng của script**, để còn bắt được chỗ AI tự đọc sai. Skill có bảng các kiểu đọc sai hay gặp, và quy tắc phân loại đề xuất tối ưu (khả thi / không áp dụng / ảo giác) kèm `file:line` trong code.

**Thêm:**
- [skills/SOURCES.md](week05/skills/SOURCES.md): bảng mã nguồn dùng chung. File này cũng sửa luôn đường link `../SOURCES.md` trong skill video, trước đây trỏ tới file chưa có.
- Cập nhật `skills/README.md`, đánh dấu xong 2 mục trong `PLAN.md`, thêm dòng AI-02 #S3 và #S4.
- Đã grep: cả hai skill không chứa giá trị nào của HW05 / EShop.

Commit: `2880943`, `9dbd866` (`[skill]`), `e30911d` (`[setup]`), `ff17e72` (`[forms]`).

**Phần chưa làm.** Skill `writing-skills` yêu cầu chạy thử bằng subagent trước khi dùng. Mình chưa chạy vì bạn đã dặn không tự chạy chuỗi kiểm thử skill dài khi chưa hỏi. Cách kiểm tra thật của `performance-testing` là dùng nó sinh plan Stress ở bước tiếp theo. Nếu bạn muốn, mình có thể chạy một lần kiểm tra ngắn trước: một subagent dùng skill để sinh plan Spike vào thư mục scratch, rồi soát theo rubric.

Kết quả lần chạy chính thức Load (`results/load/`, `reports/load/`, `evidence/load/`) và `evidence/soak/` vẫn chưa commit. Mình không đụng vào vì đó là phần của bạn.
```

- **Used in:** `skills/performance-testing/`, `skills/analyzing-performance-results/`; AI-02 #S3, #S4

---

## Prompt063 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 08:52 30/11/2026
- **Output received:** 08:58 30/11/2026
- **Feature / step:** Stress – thông số
- **Purpose:** Thông số Stress bằng skill, có lần đo năng lực backend
- **Prompt (verbatim):**

```text
dùng skill /performance-testing sinh plan Stress
```

- **AI output (verbatim):**

```text
Skill
Bash Check repo state, plans and Stress items in PLAN.md
Bash Read the existing stress design file and sources
Bash Read workflow, load design and data sizes
Bash Inspect the Load plan structure and property usage
Mình đang soạn thông số cho plan Stress trước khi sinh `.jmx` (đúng bước Parameters của skill). Đang đọc code backend để biết giới hạn tải.
Bash Read cart and checkout handlers, CPU count and memory
Bash Locate cart and checkout routes
Bash Read cart and checkout code
Bash Prepare a scratch probe copy and a single-run script
Bash Run the capacity probe at 1, 4, 16, 64 threads
Bash Compute total throughput and percentiles per probe run
Kết quả đo: backend bão hòa ở khoảng 850 req/s (từ 4 thread không think-time trở lên), 64 thread vẫn 0 lỗi. Giờ mình viết phần thông số vào `stress.md`.
Bash Check how load.md was committed and AI-02 rows
Bash List AI-02 artifact rows and totals
Bash Read AI-02 totals and row #16
Mình viết `stress.md` theo template của skill, gồm số đo vừa chạy và các đề xuất có nguồn.
Write /home/hg/source/software-testing/week05/test-plans/design/stress.md
Bash Get current time and the last AI-02 row
Bash Commit stress.md, add AI-02 row, commit and push
Bash Read the shared review rubric
**Bước: Thông số Stress** (bước trước khi sinh plan)

Mình chưa sinh `.jmx`. Theo skill, thông số phải được bạn chốt trước rồi mới sinh plan, vì giá trị mặc định trong plan chính là giá trị đã chốt. Lần trước sinh plan trước khi trình bày thông số thì bạn đã phải dừng lại. Các đề xuất đã ghi vào [stress.md](test-plans/design/stress.md), cột *Final value* để trống chờ bạn.

### Đo năng lực backend
Plan Load chỉ đẩy khoảng 14 req/s, CPU 1,3 %, nên chưa cho biết backend chịu được tới đâu. Mình chạy thử 4 lần, mỗi lần 20 s: bản sao plan Load, think-time = 0, backend khởi động mới mỗi lần. Kết quả nằm trong scratch, không commit.

| Thread | req/s | p95 (ms) | p99 (ms) | Lỗi |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 523 | 3 | 4 | 0 |
| 4 | 847 | 9 | 12 | 0 |
| 16 | 859 | 36 | 45 | 0 |
| 64 | 647 | 243 | 618 | 0 |

- **Năng lực khoảng 850 req/s.** Quá mức đó thì throughput giảm, nhưng vẫn **0 lỗi**.
- **Lý do không có lỗi:** mỗi thread chờ có phản hồi rồi mới gửi request tiếp, nên backend quá tải chỉ trả lời chậm hơn. Lỗi chỉ xuất hiện khi một request vượt timeout 30 s.

### Đề xuất chính
- **Tăng tải:** 5 bậc × 20 thread, tối đa 100 thread (bằng 100 tài khoản trong CSV).
- **Think-time:** `think_scale` = 0,02. Mình tính bằng công thức ISTQB §4.2.5 để 5 bậc đẩy tải khoảng **279 / 559 / 838 / 1 118 / 1 397 req/s**, tức 33 / 66 / 99 / 132 / 164 % năng lực đo được.
- **Mỗi bậc:** ramp-up 20 s (JMeter §3.1), giữ 60 s (giả định). Tổng 400 s.
- **Listener:** Aggregate Report. Timeout và think-time giữ như Load.
- **Cách đánh giá:**
  - điểm gãy: bậc đầu tiên có lỗi;
  - điểm bão hòa: bậc đầu tiên có throughput dưới 90 % tải đẩy vào (90 % là giả định);
  - tải ổn định tối đa: 0 lỗi và p95 ≤ 2 × `p95_base`. Bậc này sẽ là mức tải của Soak.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Chỉ sửa `stress.md` và dòng AI-02 | – |
| Bước trước đã commit | 2 | Working tree sạch trước khi làm (`ce9425a`) | – |
| Nội dung của SV để SV quyết | 1 | Mọi giá trị là đề xuất, cột Final value trống | Chờ 5 quyết định bên dưới |
| Mỗi số có nguồn hoặc ghi giả định | 2 | Từng ô Justification dẫn `sources.md`, code, số đo (§1.0), hoặc ghi **Assumption** | – |
| Không lấy file thiết kế làm nguồn | 2 | Baseline lấy từ *số đo* ngày 30/11 01:35 | – |
| Lý do không mâu thuẫn với thiết kế | 2 | Tải tăng bằng số thread; `think_scale` cố định vì là biến chỉ tính một lần lúc test bắt đầu | – |
| Duration gồm cả ramp-up | 2 | Bậc i chạy 400 − (i − 1) × 80 s | – |
| Tiêu chí chốt trước lần chạy chính thức | 1 | Có trong §2 | Chờ SV chốt |
| Có tính offered load | 2 | §1.1, req/s từng bậc | – |
| Commit và log | 2 | `a64b607` `[Stress][plan]`, `0308b17` `[forms]` (dòng AI-02 #17), đã push | – |

Gate: passed (mấy tiêu chí 1 điểm chỉ đang chờ bạn quyết).

### Cần bạn quyết định
1. **Cách tạo bậc tải**
   - JMeter 5.6.3 không có thread group chạy theo bậc nếu không cài plugin, và `think_scale` không đổi được giữa chừng trong một lần chạy. Vì vậy cách làm sẽ quyết định cấu trúc plan.
   - (a) 5 Thread Group lần lượt bắt đầu, mỗi cái là bản chép nguyên workflow đã review. Kiểm bằng `diff` cho từng bản. Cách này khớp với "tăng từng bậc" trong `workflow.md` §6.
   - (b) 1 Thread Group tăng đều tới 100 thread trong suốt lần chạy. Plan đơn giản hơn, nhưng không có các đoạn giữ tải để đọc từng bậc.
   - (c) Cài plugin Concurrency Thread Group. Cách này thay đổi môi trường.
   - **Khuyên (a).**
2. **Mức tải tối đa**
   - Với 100 tài khoản, rất có thể **không chạm được điểm gãy**: 64 thread không think-time vẫn 0 lỗi, max chỉ 951 ms.
   - Giữ 100 thread và ghi kết luận "không gãy tới khoảng 1 400 req/s", **hoặc** thêm dòng vào `users.csv` (bước dữ liệu) để đẩy nhiều thread hơn.
   - **Khuyên giữ 100.** Kết quả "chưa gãy" vẫn là một phát hiện đo được.
3. **Thời gian giữ mỗi bậc**
   - 60 s (tổng 6:40, giả định), hoặc 100 s theo quy tắc ≥ 5 × ramp-up của k6 (tổng 10 phút; lần chạy này sẽ được quay).
   - **Khuyên 60 s.**
4. **Ngưỡng bão hòa và các chỉ số chỉ ghi lại**
   - Bão hòa ở mức < 90 % tải đẩy vào (giả định).
   - CPU và bộ nhớ chỉ ghi lại, giống Load.
   - **Khuyên giữ như đề xuất.**
5. **Baseline**
   - Dùng lại baseline Load: cùng 7 sampler, cùng máy.
   - Hoặc đo lại, nhưng với plan có 5 bậc thì phải thêm thuộc tính để tắt bậc 2–5.
   - **Khuyên dùng lại.**

**Bước tiếp theo:** khi bạn chốt, mình ghi các giá trị vào cột Final value. Sau đó sinh `test-plans/23120046_Stress_<ngày chốt>.jmx` từ plan Load đã review, commit plan đúng như lúc sinh ra, rồi mới review.
```

- **Used in:** `test-plans/design/stress.md` §1–§3, §6; AI-02 #17

---

## Prompt064 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 09:54 30/11/2026
- **Output received:** 09:58 30/11/2026
- **Feature / step:** Stress – sinh plan
- **Purpose:** Rà lại skill / rubric SV đã sửa, rồi sinh plan Stress
- **Prompt (verbatim):**

```text
tôi đã có chỉnh sửa trên skill hãy check lại skill và cả rubic
dùng skill /performance-testing để sinh plan stress
```

- **AI output (verbatim):**

```text
Skill
Bash Check what changed in skills, stress.md and CLAUDE.md
Bash List commits since the Stress parameters proposal
Bash Read the current Stress design file
Bash Read the current rubric and other skill diffs
Bạn đã sửa skill, rubric và `stress.md`, các bản sửa đều đã commit. Mình kiểm tra lại các chỗ skill dẫn tài liệu JMeter trước khi sinh plan.
Bash Verify the JMeter doc quotes the skill relies on
Bash Look for the printable JMeter docs and verify quotes
Bash Check the experimental note and the thread-count caveat
Bash Read the analyzing skill changes and the script options
Bash Read the Load plan's thread group and listener XML
Bash Generate the Stress plan from the reviewed Load plan
Bash Run the skill's diff checks on the new plan
Bash Compare every step subtree and the shared part with the Load plan
Bash Fill the plan name, add Stress source rows, commit the plan
Bash Check AI-02 rows and totals before adding the plan row
Bash Find the Stress rows in AI-02 and the time
Bash Add the AI-02 row, commit and push
Plan Stress đã sinh xong và đã push: [23120046_Stress_20261130.jmx](test-plans/23120046_Stress_20261130.jmx). Plan chưa chạy lần nào. Bước tiếp theo, review plan, sẽ chạy thử để kiểm.

**Bước: Sinh plan Stress**

### Kiểm tra skill và rubric bạn đã sửa
Mình so các trích dẫn JMeter trong skill với tài liệu JMeter 5.6.3 trên máy, tất cả đều đúng:
- `__CSVRead`: "each thread will access a different row from all other threads", kèm câu "[Unless there are more threads than there are rows]";
- Open Model Thread Group được ghi là "experimental";
- `statistic_window` mặc định là 20000.

Skill và rubric thống nhất với nhau. Có 3 chỗ nên sửa, mình chưa sửa mà để bạn quyết (mục 1 bên dưới).

### Plan
Plan được chép từ plan Load đã review. Chỉ đổi những phần sau:

| Phần | Load | Stress |
| --- | --- | --- |
| Thread group | 1 nhóm, 50 thread | 5 nhóm `Stress step 1…5`, mỗi nhóm 20 thread, ramp-up 20 s, bắt đầu chậm hơn nhóm trước 80 s, mọi nhóm cùng dừng ở giây 400 |
| Chạy các thread group | lần lượt (`serialize_threadgroups = true`) | **song song (`false`)** |
| `think_scale` mặc định | 1 | 0,02 |
| Listener | Summary Report | Aggregate Report |
| Lệnh trong comment | lệnh Load | đúng lệnh ở `stress.md` §1.3 (có `statistic_window=-1`, không `-f`) |

- **Lỗi đã tránh khi sinh plan:** plan Load đặt chế độ chạy các thread group lần lượt. Nếu chép nguyên, 5 bậc sẽ chạy nối tiếp nhau và tải không bao giờ vượt 20 thread.
- **Các thông số là property:** `step_threads`, `step_rampup`, `step_hold`, `think_scale`. Startup delay và duration của từng bậc được tính bằng `__groovy` từ các property này.
- Kèm theo: `stress.md` đã ghi tên plan, và `sources.md` có thêm bảng nguồn cho 8 thông số của Stress.

**Kết quả kiểm bằng lệnh `diff` của skill:**
- tên phần tử chỉ khác ở các thread group và listener;
- mỗi sampler đo xuất hiện 5 lần, mỗi sampler setUp 1 lần;
- phần con của cả 5 bậc giống plan Load đến từng byte;
- phần biến, HTTP Defaults và setUp cũng giống hệt.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Plan, tên plan trong `stress.md`, nguồn trong `sources.md`, dòng AI-02 | – |
| Bước trước đã commit | 2 | Working tree sạch, `098014b` | – |
| Phần của SV để SV quyết | 2 | Sửa skill chỉ ở dạng đề xuất | – |
| Thông số là property, mặc định = giá trị đã chốt | 2 | `step_*`, `think_scale 0.02`, `loops -1` | – |
| Plan theo đúng workflow | 2 | Lệnh `diff` và so từng byte ở trên | – |
| Assertion kiểm nội dung; tên lỗi giữ trong `.jtl`; kiểm DB mới; Start Next Thread Loop; timeout; timer đặt trước sampler; tiền tố `00 ` cho setUp | 2 | Phần con giống hệt plan Load đã review | – |
| Một listener riêng cho kịch bản | 2 | Aggregate Report (Load dùng Summary Report) | – |
| Lệnh trong comment = lệnh trong file thiết kế | 2 | Cùng một chuỗi với `stress.md` §1.3 | – |
| Plan đúng như lúc sinh, commit trước review | 2 | `140b452`, AI-02 #18 `b3993ce`, đã push | – |

Gate: passed.

### Cần bạn quyết định
1. **Có sửa skill và rubric theo 3 điểm này không**
   - (a) Thêm vào phần "Steps (a staircase)" của skill: đặt `serialize_threadgroups = false`, và thêm một tiêu chí tương ứng vào rubric bước sinh plan. Đây là lỗi thật mình vừa gặp, skill hiện chưa nhắc tới.
   - (b) Thêm dòng "Same workflow (new scenario)" vào bảng kiểm tra của bước review và vào template mục 4.1. Hiện lệnh `diff` chỉ nằm ở phần "New scenario", nên dễ bị bỏ sót khi review.
   - (c) Ở bước sinh plan, dòng "duration = ramp-up + steady state" chỉ đúng khi có một thread group. Nên ghi rõ "một thread group; bậc thang xem bên dưới".
   - Sửa skill thì phải sửa luôn `SKILL.vi.md`. **Khuyên sửa cả 3**, mỗi điểm một commit `[skill]`.

**Bước tiếp theo:** review plan Stress, chạy trên bản sao, backend khởi động mới mỗi lần.
- Chạy đủ 8 phép kiểm tra của skill, có thu ngắn bậc (`-Jstep_rampup=2 -Jstep_hold=8`) để chạy nhanh.
- Kiểm thêm 3 điểm riêng của plan bậc thang:
  - các bậc chồng lên nhau, số thread lên tới 100;
  - 100 thread của 5 nhóm dùng 100 tài khoản khác nhau;
  - `__groovy` trong ô delay / duration của thread group được tính đúng.
```

- **Used in:** `test-plans/23120046_Stress_20261130.jmx`, `stress.md`, `sources.md`; AI-02 #18

---

## Prompt065 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 10:00 30/11/2026
- **Output received:** 10:07 30/11/2026
- **Feature / step:** Stress – review plan
- **Purpose:** Sửa 3 điểm skill rồi review plan Stress bằng các lần chạy kiểm tra
- **Prompt (verbatim):**

```text
sửa cả 3 điểm skill, rồi review plan Stress
```

- **AI output (verbatim):**

```text
Bash Locate the lines to edit in the skill, its Vietnamese copy and template
Bash Read the Vietnamese copy around the plan-generation and review sections
Mình sửa 3 điểm của skill, mỗi điểm một commit, cập nhật luôn bản `SKILL.vi.md`.
Bash Add the parallel-thread-groups rule to the skill and rubric, commit
Bash Add the same-workflow check row to the review table and template, commit
Bash Scope the duration rule to one thread group, commit and push
Bash Prepare a scratch copy and run/stop helper scripts
Bash Run the smoke check and the stale-state check
Bash Check step start times in the smoke run, then run a shortened staircase with XML output
Bash Analyse step overlap, accounts per thread and think-time gaps
Bash Extract the official command from the plan and the design file and compare
Bash Run the official command twice in a scratch work folder
Bash Read the register body and the fresh-check controller tag
Bash Run the lockout check with a pre-locked account on a scratch copy
Bash Compare the report statistics with the analysis script
Bash Look for stale Load references left in the Stress plan
Mình đã chạy xong các phép kiểm tra, tất cả đều đạt. Giờ đang rà các ghi chú cũ còn sót lại trong plan, rồi ghi kết quả vào `stress.md`.
Bash List the element comments in the Stress plan
Bash Collect the times of the check runs
Bash Write the check runs and the review table into stress.md, commit
Bash Add AI-02 rows for the skill fixes and the review, commit and push
Bash Check that no backend is left running
Mình đã sửa xong 3 điểm của skill và review xong plan Stress. Plan chạy đúng ở mọi phép kiểm tra, nên mình không sửa gì trong `.jmx`. Phép kiểm "assertion fail khi câu trả lời sai" mình không chạy lại, lý do và đề xuất ở quyết định 2.

### Sửa skill (mỗi điểm một commit, đã push, `SKILL.vi.md` cũng đã cập nhật)
- `8742f0d`: plan bậc thang phải đặt `serialize_threadgroups = false`. Rubric bước sinh plan có thêm tiêu chí "Several main thread groups run at the same time".
- `0f1ea16`: bảng kiểm tra của bước review và template §4.1 có thêm dòng "Same workflow (new scenario only)".
- `ff66869`: quy tắc "duration = ramp-up + steady state" giờ chỉ áp cho plan có một thread group.

### Review plan Stress
Mọi lần chạy đều trên bản sao trong scratch, backend khởi động mới mỗi lần. Kết quả chạy không commit; chỉ phần ghi chép vào [stress.md](test-plans/design/stress.md) §4 được commit (`4b094bd`).

| Phép kiểm | Kết quả |
| --- | --- |
| Smoke | 101 mẫu setUp + 70 mẫu đo, 0 lỗi |
| Các bậc chồng lên nhau, `__groovy` tính đúng | Bậc thang thu ngắn: các bậc bắt đầu ở giây 0 / 8 / 16 / 24 / 32, lúc giữ tải có 20 → 40 → 60 → 80 → 100 thread, tất cả dừng cùng lúc |
| Mỗi thread một tài khoản | 100 thread của 5 nhóm dùng 100 tài khoản khác nhau, 22 751 mẫu, 0 lỗi |
| Think-time | Khoảng nghỉ ngắn nhất đúng bằng cận dưới. Dài nhất vượt cận trên tối đa 29 ms, vì khoảng đo được gồm cả thời gian JMeter xử lý giữa hai mẫu |
| Khóa tài khoản | `LOCKED (403)` là thông báo lỗi đầu tiên trong `.jtl`, vòng lặp kết thúc ngay tại đó |
| Chạy lại khi chưa khởi động lại backend | Test dừng với `DATABASE NOT FRESH`, không có mẫu đo nào |
| Lệnh chạy, chạy 2 lần | Lần 1 chạy được; số liệu report khớp `jtl_stats.py`, 0 sai lệch. Lần 2 JMeter báo thư mục report chưa trống, không chạy gì, nhưng **vẫn trả exit code 0** |
| Con số; lệnh ghi ở 2 nơi | Đều có nguồn hoặc ghi assumption; lệnh trong comment plan giống hệt `stress.md` §1.3 |
| Cùng workflow | `diff` chỉ khác ở thread group và listener; mỗi sampler có đủ trong 5 bậc |
| Assertion fail khi câu trả lời sai | **Không chạy lại**, xem quyết định 2 |

Bảng "AI sai gì" (§4.2) có 1 dòng: plan Load đặt chạy các thread group lần lượt. Nếu chép nguyên, 5 bậc sẽ chạy nối tiếp nhau. Mình phát hiện và sửa lỗi này lúc sinh plan, trước khi commit.

AI-02: thêm #19 (review) và #S9 (sửa skill), commit `41223f2`. Đã kiểm tra: không còn backend nào chạy.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Sửa skill theo yêu cầu của bạn, sau đó chỉ ghi vào §4 của `stress.md` | – |
| Bước trước đã commit | 2 | `b3993ce`, working tree sạch | – |
| Đã áp các sửa của SV | 2 | 3 điểm skill, 3 commit | – |
| Mọi phép kiểm của skill đã chạy hoặc ghi N/A kèm lý do | 2 | 10 dòng trong §4.1, có lệnh và giờ chạy | – |
| Assertion đã được chứng minh fail khi câu trả lời sai | 1 | Phần assertion giống hệt plan Load đến từng byte, đã kiểm ở `load.md` §4.1 | Chờ quyết định 2 |
| Đã kiểm khóa tài khoản và trạng thái cũ | 2 | Lúc 10:05:04 và 10:02:35 | – |
| Mọi phát hiện đều có trong bảng review | 2 | §4.2, cột "Why" ghi (proposed) | Chờ quyết định 1 |
| Chỉ áp các sửa đã đồng ý, rồi kiểm lại | N/A | Không sửa plan | – |

Gate: passed (tiêu chí 1 điểm chỉ đang chờ bạn quyết).

### Cần bạn quyết định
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

**Bước tiếp theo:** bạn chạy chính thức Stress, có quay. Dùng lại baseline của Load nên không cần chạy baseline. Trước khi chạy:
- khởi động lại backend;
- kiểm tra `results/stress/` và `reports/stress/` đang trống. Nếu thư mục chưa trống, JMeter chỉ báo lỗi chứ không trả exit code khác 0, nên phải kiểm bằng mắt.

Lệnh chạy nằm ở `stress.md` §1.3. Lần chạy kéo dài khoảng 6 phút 40 giây.
```

- **Used in:** skill `performance-testing` (8742f0d, 0f1ea16, ff66869); `stress.md` §4; AI-02 #19, #S9

---

## Prompt066 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 17:22 30/11/2026
- **Output received:** 17:24 30/11/2026
- **Feature / step:** Stress – chốt review
- **Purpose:** SV chốt lý do dòng 1 bảng "AI sai gì", assertion coi như đã kiểm, think-time vượt cận ghi vào giới hạn
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, chọn (a) cho quyết định 2
```

- **AI output (verbatim):**

```text
Bash Check repo state and stress.md structure
Bash Read stress.md review/decisions sections and AI-02 rows
Bash See how earlier decisions were recorded
Bash Find report limitation section and commit rules
Bash Read report environment section and Stress placeholder
Đang ghi 3 quyết định của bạn vào `stress.md` §4 và §6, rồi cập nhật dòng AI-02 #19.
Bash See how decided AI-02 rows and totals look
Bash Record the three review decisions in stress.md
Bash Commit stress.md, update AI-02 row, commit and push
Bash Check current time
Bash Correct the prompt time, commit and push
**Bước: review plan Stress, ghi các quyết định của bạn.** Mình đã ghi 3 quyết định vào [stress.md](test-plans/design/stress.md), không sửa gì trong `.jmx`.

### Đã ghi gì
- **Dòng 1 của bảng "AI sai gì" (§4.2):** lý do chốt là "prompt quality", đã bỏ chữ "(proposed)". Cột "Decided by" ghi: agent sửa lúc sinh plan, bạn xác nhận ngày 30/11/2026.
- **Phép kiểm assertion ở §4.1:** không chạy lại. Coi như đã kiểm ở `load.md` §4.1, vì phần assertion của plan Stress giống hệt plan Load đến từng byte.
- **Dòng think-time ở §4.1:** ghi chú khoảng nghỉ vượt cận trên tối đa 29 ms sẽ được nêu trong phần giới hạn của report.
- **§6:** thêm 3 dòng Review 1–3, mỗi dòng có phương án và lựa chọn của bạn.

**AI-02 #19:** đã điền cột quyết định của SV.

**Commit (đã push, working tree sạch):**
- `ddf6347`: ghi quyết định vào `stress.md`;
- `a45c904`: cập nhật dòng AI-02;
- `ee52e83`: sửa giờ gửi prompt mình ghi nhầm trong dòng AI-02 đó.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Chỉ ghi quyết định vào §4 và §6, không động vào plan | – |
| Đã áp các sửa của SV | 2 | 3 quyết định, commit `ddf6347` | – |
| Mọi phép kiểm của skill đã chạy hoặc ghi N/A kèm lý do | 2 | Phép kiểm assertion được ghi là đã kiểm ở plan Load, bạn đã duyệt | – |
| Assertion đã được chứng minh fail khi câu trả lời sai | 2 | `load.md` §4.1; plan Stress giống hệt phần đó, bạn chọn (a) | – |
| Mọi phát hiện đều có trong bảng review | 2 | §4.2 dòng 1, lý do đã chốt | – |
| Chỉ áp các sửa đã đồng ý, rồi kiểm lại | N/A | Không sửa plan | – |

Gate: passed

### Cần bạn quyết định
Không còn gì.

### Bước tiếp theo
Bạn chạy chính thức Stress. Không cần chạy baseline, vì dùng lại baseline của Load. Trước khi chạy:
- khởi động lại backend;
- kiểm tra `results/stress/` và `reports/stress/` đang trống. Nếu thư mục chưa trống, JMeter chỉ báo lỗi chứ vẫn trả exit code 0, nên phải tự nhìn.

Lệnh chạy nằm ở `stress.md` §1.3. Lần chạy kéo dài khoảng 6 phút 40 giây.
```

- **Used in:** `stress.md` §4.1, §4.2, §6 (Review 1–3); AI-02 #19

---

## Prompt067 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 17:28 30/11/2026
- **Output received:** 17:28 30/11/2026
- **Feature / step:** Stress – lệnh chạy
- **Purpose:** In lệnh chạy chính thức Stress từng bước kèm giải thích
- **Prompt (verbatim):**

```text
in ra lệnh chạy của từng bước và giải thích ngắn gọn trong chat này
```

- **AI output (verbatim):**

````text
Bash Read official command and run instructions
Bash See how the Load official run was recorded
Lệnh lấy từ [stress.md §1.3](test-plans/design/stress.md#L73) và quy tắc chạy backend trong CLAUDE.md. Mình chia việc ra 3 terminal.

### 1. Khởi động lại backend (terminal 1)
```bash
cd ~/source/software-testing/week05/eshop-sut/backend
node server.js > /dev/null 2>&1 &
BPID=$!
echo $BPID
```
- Gõ `cd` thành một dòng riêng. Khi đó backend chạy trong chính shell này, nên `$!` là PID của `node`.
- Khởi động lại sẽ tạo database mới: chưa có tài khoản test, không có tài khoản bị khóa. Nếu bỏ bước này, setUp sẽ dừng test với lỗi `DATABASE NOT FRESH`.
- Ghi lại PID vừa in ra để dùng ở bước 2.

```bash
ss -ltnp | grep ':3000 '
```
- Lệnh này xác nhận cổng 3000 đang lắng nghe và PID trên dòng đó trùng với `$BPID`.

### 2. Mở monitor tài nguyên (terminal 2)
```bash
htop -p <PID ở bước 1>
```
- Lệnh này chỉ theo dõi đúng process backend, xem CPU và RES. Đặt cửa sổ này cạnh cửa sổ JMeter để chụp chung một khung hình.

### 3. Kiểm tra thư mục kết quả đang trống (terminal 3)
```bash
cd ~/source/software-testing/week05
ls -A results/stress reports/stress
```
- Kết quả đúng là "No such file or directory" hoặc không in gì.
- Lệnh chạy không dùng `-f`. Nếu `reports/stress` còn file cũ, JMeter báo lỗi nhưng **vẫn trả exit code 0**, nên phải tự kiểm bằng mắt.

### 4. Chạy chính thức (terminal 3, khoảng 6 phút 40 giây)
```bash
jmeter -n -t test-plans/23120046_Stress_20261130.jmx -l results/stress/23120046_Stress_20261130.jtl -e -o reports/stress -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
```
| Phần | Ý nghĩa |
| --- | --- |
| `-n -t …jmx` | Chạy ở chế độ CLI (không mở GUI) với plan Stress. Mọi thông số đã là giá trị mặc định trong plan: 5 bậc × 20 thread, ramp-up 20 s, giữ 60 s, `think_scale` 0,02 |
| `-l …jtl` | File kết quả thô dạng CSV, dùng cho bước phân tích |
| `-e -o reports/stress` | Tạo HTML report sau khi test kết thúc. Thư mục này phải trống |
| `summariser.interval=5` | Console in tổng kết mỗi 5 s. Đây là phần nhìn thấy trên màn hình |
| `overall_granularity=5000` | Mỗi điểm trên đồ thị của report là 5 s, nên mỗi bậc 80 s có 16 điểm |
| `statistic_window=-1` | Report tính p90 / p95 / p99 trên toàn bộ mẫu thay vì chỉ 20 000 mẫu cuối, để khớp với `jtl_stats.py` |
| `sample_filter="^0[1-7] .*"` | Report chỉ gồm các label đo `01`–`07`, bỏ các mẫu setUp `00` |

Lúc test chạy:
- trên console, số thread active (`Active`) phải tăng 20 → 40 → 60 → 80 → 100, mỗi bậc cách nhau 80 s;
- chụp màn hình JMeter và `htop` trong cùng một khung hình, lưu vào `evidence/stress/`;
- chờ JMeter tự tạo report xong, đừng ngắt giữa chừng.

### 5. Đếm số lần đăng nhập bị từ chối (403)
```bash
grep -c ',03 Login,403,' results/stress/23120046_Stress_20261130.jtl
```
- Lệnh này đếm số dòng `03 Login` có mã 403 (tài khoản bị khóa). Nếu kết quả là 0 thì không cần ghi lại các bước reset khóa tài khoản.

### 6. Tắt backend (terminal 1)
```bash
kill $BPID
ss -ltnp | grep ':3000 '
```
- Lệnh `ss` không in gì nghĩa là cổng 3000 đã trống. Lần chạy sau (Spike) phải khởi động lại backend từ bước 1.

Nếu lần chạy bị ngắt hoặc sai: xóa `results/stress/` và `reports/stress/`, khởi động lại backend rồi chạy lại từ bước 1. Không sửa `.jtl`.

Chạy xong, bạn báo mình để ghi vào `stress.md` §5 và commit `.jtl`, report và ảnh chụp chung một commit.
````

- **Used in:** not used (hướng dẫn trong chat)

---

## Prompt068 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 17:42 30/11/2026
- **Output received:** 17:50 30/11/2026
- **Feature / step:** Stress – chạy chính thức
- **Purpose:** Ghi kết quả lần chạy Stress, chạy kiểm tra nguyên nhân sụt throughput, commit
- **Prompt (verbatim):**

```text
đã chạy xong Stress, ghi kết quả và commit
```

- **AI output (verbatim):**

```text
Bash Inspect Stress run outputs
Đã có `.jtl` và report, chưa có `evidence/stress/`. Mình đang tính số liệu từ `.jtl`.
Bash Compute overall and per-window statistics
Bash Compute per-step stats, 403 count and setUp check
Bash Look at backend DB driver and write endpoints
Bash Read database setup and write endpoints
Bash Check JMeter log and files written during the run
Bash Check recording file state and port 3000
Bash Run a 150 s diagnostic staircase to 40 threads with CPU and iowait logs
Bash Summarise the diagnostic run per window, per step and resources
Bash Inspect node CPU and system vmstat over time
Bash Node CPU and blocked I/O per 10 s
Bash Node CPU per 10 s with the right column
Bash See the Load run commit and the video length
Bash Extract two frames from the run recording
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/stress-diag/frame_485.png
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/stress-diag/frame_240.png
Bash Cross-check the report and read PLAN.md Stress lines
Bash Read PLAN.md stage 3 and JSON shape
Bash Compare report statistics.json with the script
Report khớp script: 8 label, 0 sai lệch. Mình đọc §2 (cách đánh giá) và §3 (baseline) để ghi kết quả đúng tiêu chí.
Bash Read judging rules and baseline values
Bash Confirm plan, result paths and warnings in jmeter.log
Mình ghi kết quả vào `stress.md` §5.
Bash Write §5 results and add screenshots
Mình kiểm tra lại 2 khẳng định trong §5: login có ghi DB không, và cart có ghi DB không.
Bash Check whether login and cart write to the database
Bash Get code line numbers and cite them in §5
Bash Fix login line number and tick the Stress item in PLAN.md
Bash Commit and push the official Stress run
Mình thêm dòng AI-02 cho bước này.
Bash Read the AI-02 totals table
Bash Add AI-02 row #20, update totals, commit and push
Bash Correct the received time and push
**Bước: lần chạy chính thức Stress.** Mình đã ghi kết quả vào [stress.md §5](test-plans/design/stress.md) và commit. Lần chạy hợp lệ, không lỗi, nhưng kết quả khác hẳn dự đoán: hệ thống bão hòa ngay từ bậc 2, ở khoảng 146 req/s.

### Kết quả (từ `.jtl` bằng `jtl_stats.py`; số trong report khớp script, 0 sai lệch)
- **Lần chạy:** 17:34:58–17:41:38, 67 250 mẫu đo, **0 lỗi**, **0 lần login bị 403** (nên không cần các bước reset khóa tài khoản). setUp đạt 101/101.

| Bậc | Thread | Tải yêu cầu (req/s) | Đo được (req/s) | Lỗi | p95 Total (ms) | p95 cao nhất (ms) |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 20 | 279 | 266,1 (95 %) | 0 | 9 | 01 Forgot password: 14 |
| 2 | 40 | 559 | 143,5 (26 %) | 0 | 581 | 01 Forgot password: 677 |
| 3 | 60 | 838 | 146,5 | 0 | 901 | 01 Forgot password: 1 045 |
| 4 | 80 | 1 118 | 147,0 | 0 | 1 195 | 01 Forgot password: 1 354 |
| 5 | 100 | 1 397 | 145,1 | 0 | 1 499 | 01 Forgot password: 1 765 |

**Cách đọc (đề xuất):**
- **Điểm gãy:** không đạt tới, vì 0 lỗi ở mọi bậc.
- **Điểm bão hòa:** bậc 2. Từ bậc 2, throughput đứng yên ở ≈ 146 req/s, còn p95 tăng theo số thread.
- **Tải ổn định tối đa:** bậc 1 (20 thread, 266 req/s). Nhưng sụt đã bắt đầu ở giây 75–80, tức cuối bậc 1. Bậc 1 vẫn đạt vì cửa sổ đó chỉ là 5 s trong 60 s giữ tải.
- **Các label chậm đều là label ghi xuống SQLite:**
  - forgot / reset password và login là lệnh UPDATE, checkout là lệnh INSERT (vị trí trong `server.js` ghi ở §5);
  - các label chỉ đọc vẫn nhanh: search và product detail trung bình 41–61 ms ở bậc 5, add to cart 19 ms vì giỏ hàng nằm trong bộ nhớ;
  - backend đưa mọi truy vấn qua một kết nối `sqlite3` duy nhất ([database.js:5](eshop-sut/backend/database.js#L5)), nên các lệnh ghi phải chờ nhau ghi đĩa.

### Lần chạy kiểm tra nguyên nhân (nháp, không commit)
Lúc chạy chính thức, file video được ghi lên cùng phân vùng `/home` với `database.sqlite`, nên có thể chính việc quay làm chậm đĩa. Mình chạy lại plan với backend mới, không quay, 8 → 40 thread:
- đến 32 thread vẫn ổn: 437 req/s, p95 9 ms;
- sang 40 thread thì sụt còn 184 req/s, p95 389 ms;
- lúc sụt, CPU của `node` giảm từ ≈ 51 % xuống 20 %, iowait tăng từ 2 % lên 6 %. Ảnh `htop` lúc 17:41 cũng có một thread `node` ở trạng thái `D` (đang chờ đĩa).

→ Hiện tượng sụt là của hệ thống trên máy này, không phải do việc quay. Giới hạn nằm ở đường ghi đĩa, không phải CPU. Lần đo năng lực 20 s ở §1.0 quá ngắn để thấy hiện tượng này; mình đã ghi đó là một giới hạn của §1.0.

### Đã commit (đã push, working tree sạch)
- `e7abef3`:
  - file `.jtl` và HTML report;
  - 2 khung hình lấy nguyên từ video của bạn (17:36 và 17:41), lưu trong `evidence/stress/`;
  - `stress.md` §5;
  - PLAN.md đánh dấu xong mục Stress.
- `a2f9e29`, `9b46ff0`: AI-02 #20 (tổng 29 artifact); commit sau sửa giờ ghi nhầm trong dòng đó.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Ghi kết quả và commit lần chạy; lần chạy nháp chỉ để biết lần chạy chính thức có hợp lệ không | – |
| Số liệu lấy từ lần chạy thật, không sửa `.jtl` hay report | 2 | Số tính bằng script kèm lệnh; ảnh là khung hình gốc của video | – |
| `.jtl`, report và ảnh chụp chung một commit | 1 | `e7abef3` | Còn thiếu ảnh Aggregate Report (xem Bước tiếp theo) |
| Đã đếm 403 | 2 | 0, có lệnh `grep` | – |
| Kết luận chỉ là đề xuất | 2 | §5 ghi "(proposed)" | Chờ quyết định 1–3 |

Gate: passed (tiêu chí 1 điểm chỉ chờ bạn bổ sung ảnh).

### Cần bạn quyết định
1. **Giữ lần chạy này làm lần chạy chính thức?**
   - Lần chạy nháp không quay vẫn ra đúng hiện tượng sụt, nên kết quả không phải do việc quay.
   - Phương án: giữ, hoặc xóa và chạy lại.
   - **Khuyên giữ.**
2. **Chốt ba kết luận ở trên** (điểm gãy không đạt, bão hòa ở bậc 2, ổn định tối đa ở bậc 1)
   - Đây là kết luận của bạn, sẽ ghi vào report.
   - **Khuyên đồng ý**, kèm ghi chú "sụt bắt đầu ở cuối bậc 1".
3. **Mức tải cho Soak**
   - Theo PLAN.md, Soak chạy ở tải ổn định tối đa, tức 20 thread.
   - Nhưng sụt đã xuất hiện sau 75 s ở mức này, nên chạy 10–15 phút có thể sụt giữa chừng.
   - Phương án: (a) vẫn chạy 20 thread để đo đúng ngưỡng chịu tải; (b) hạ xuống 16 thread (lần kiểm tra nháp chịu được 30 s).
   - **Khuyên (a)**: Soak chính là để xem tải này có trụ được lâu không. Chốt ở bước thông số của Soak.
4. **Ghi nhận nút thắt ghi SQLite như một vấn đề hiệu năng**
   - Ghi vào bug report và tạo issue trên repo nhóm HW02, label `hw: HW05`.
   - **Khuyên làm ở bước Bug**, sau khi chạy xong Spike.

### Bước tiếp theo
- **Bạn:** mở `results/stress/23120046_Stress_20261130.jtl` trong listener **Aggregate Report** ở JMeter GUI, chụp màn hình, lưu thành `evidence/stress/aggregate_report.png`. Mình sẽ commit bổ sung.
- **Sau đó:** chuyển sang Spike, bắt đầu bằng bước thông số của skill `performance-testing`.
```

- **Used in:** `stress.md` §5; `results/stress/`, `reports/stress/`, `evidence/stress/`; AI-02 #20

---

## Prompt069 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 17:51 30/11/2026
- **Output received:** 17:52 30/11/2026
- **Feature / step:** Stress – bằng chứng
- **Purpose:** Thêm ảnh chụp màn hình của SV, hỏi về việc quay, lệnh mở JMeter GUI
- **Prompt (verbatim):**

```text
ảnh chụp màn hình mới nhất cũng là ảnh bằng chứng có thể đổi tên và thêm vào folder 
lần này ko cần quay jmeter như lần trước nữa hả
lệnh mở jmeter
```

- **AI output (verbatim):**

````text
Bash Read recording plan table and find newest screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 17-36-08.png
Bash Add the renamed screenshot, update records, commit and push
### 1. Ảnh chụp màn hình
Đã thêm. Ảnh `Screenshot From 2026-11-30 17-36-08.png` được chép (không sửa) thành `evidence/stress/official_run_step1_jmeter_htop.png`. Ảnh gốc vẫn còn trong `~/Pictures/Screenshots`.

Ảnh chụp bậc 1 (20 thread, ≈ 275 req/s, `node` 18,9 % CPU), là ảnh chính, cùng kiểu với ảnh của Load. Hai khung hình trích từ video vẫn được giữ, vì chúng cho thấy thời điểm sụt ở bậc 2 và thread ở trạng thái `D` ở bậc 5.

Đã cập nhật `stress.md` §5 và AI-02 #20. Commit `b86f164` và `62d03ab`, đã push.

### 2. Có cần quay phần mở report không
- **Đề không bắt buộc.** Đề chỉ yêu cầu video quay các lần chạy, có JMeter và trình theo dõi tài nguyên trong cùng khung hình. Phần này đã có trong video Stress.
- **PLAN.md thì có ghi** clip Stress quay tiếp đến lúc mở Aggregate Report và HTML report, giống clip Load. Video Stress của bạn đã dừng lúc 17:42, trước phần này.
- Lựa chọn của bạn:
  - chụp ảnh Aggregate Report là đủ cho bằng chứng;
  - hoặc quay thêm một clip ngắn mở report để video Stress cùng cấu trúc với Load.

### 3. Lệnh mở JMeter và report
Chạy trong thư mục `week05`:
```bash
cd ~/source/software-testing/week05
jmeter -t test-plans/23120046_Stress_20261130.jmx
```
- Lệnh này mở JMeter GUI với sẵn plan Stress.
- Chọn listener **Aggregate Report (Stress report view)**, ô *Filename* → **Browse…** → chọn `results/stress/23120046_Stress_20261130.jtl`. JMeter sẽ nạp file kết quả vào bảng.
- Chụp màn hình rồi lưu thành `evidence/stress/aggregate_report.png`.
- **Đóng JMeter mà không lưu plan** (bấm *No* khi được hỏi). Nếu lưu, ô Filename trong `.jmx` sẽ bị ghi đè, và lần chạy CLI sau sẽ ghi thêm ra file đó.

```bash
xdg-open reports/stress/index.html
```
- Lệnh này mở HTML report trong trình duyệt.

Chụp xong, bạn báo mình để commit ảnh Aggregate Report.
````

- **Used in:** `evidence/stress/official_run_step1_jmeter_htop.png`, `stress.md` §5; AI-02 #20

---

## Prompt070 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 17:56 30/11/2026
- **Output received:** 17:56 30/11/2026
- **Feature / step:** Stress – bằng chứng
- **Purpose:** Thêm ảnh Aggregate Report và HTML report; khôi phục plan bị GUI lưu đè
- **Prompt (verbatim):**

```text
đã thêm 2 ảnh mới nhất
```

- **AI output (verbatim):**

```text
Bash Find the two new screenshots
Plan `.jmx` đã bị thay đổi, có thể do JMeter GUI lưu lại. Mình xem diff trước.
Bash Inspect the change to the Stress plan
Bash Check the other changed lines and the listener filename
Bash Back up the GUI-saved plan and restore the committed one
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 17-55-24.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 17-55-57.png
Bash Add report screenshots, update records, commit and push
Mình đã thêm 2 ảnh vào `evidence/stress/` (chép nguyên, ảnh gốc vẫn ở `~/Pictures/Screenshots`), ghi vào `stress.md` §5 và cập nhật AI-02 #20. Commit `09ff2c2` và `c4c37c3`, đã push, working tree sạch.

**Hai ảnh:**
- `aggregate_report.png` (17:55:24): Aggregate Report đã nạp `.jtl`, 0 % lỗi, 168,1 req/s.
- `html_report_dashboard.png` (17:55:57): HTML report, Total 67 250 mẫu, p95 1 243 ms.

**Một điểm cần biết khi phân tích:** vài percentile trong bảng Aggregate Report lệch nhẹ so với HTML report. Ví dụ `03 Login` p99 là 1 121 trong bảng, 1 129,92 trong report. Lý do là listener trong GUI tính percentile theo cách riêng, và dòng TOTAL của nó (67 351 mẫu) có cả 101 mẫu setUp. Mình đã ghi chú trong §5: khi phân tích chỉ trích số từ HTML report hoặc `jtl_stats.py`, ảnh Aggregate Report chỉ dùng làm bằng chứng.

**Plan Stress bị JMeter lưu lại khi đóng GUI, mình đã khôi phục:**
- Ô Filename của Aggregate Report đã bị ghi đường dẫn tuyệt đối tới file `.jtl` chính thức. Nếu giữ, lần chạy CLI sau sẽ ghi thêm mẫu vào file kết quả đó. GUI cũng thêm vài thuộc tính `enabled="true"` không ảnh hưởng gì.
- Mình đã khôi phục plan về bản đã commit; ô Filename lại trống.
- Bản bị lưu được giữ tại `/tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/stress-diag/plan_saved_by_gui.jmx` để bạn xem.
- Lần sau khi JMeter hỏi lưu lúc đóng, bấm **No**.

**Vẫn cần bạn quyết định** 4 điểm từ lượt trước:
1. Giữ lần chạy này làm lần chính thức (mình khuyên giữ).
2. Chốt ba kết luận: chưa đạt điểm gãy, bão hòa ở bậc 2, tải ổn định tối đa ở bậc 1.
3. Mức tải cho Soak (mình khuyên 20 thread).
4. Ghi nút thắt ghi SQLite thành issue ở bước Bug.

**Bước tiếp theo:** chốt 4 điểm trên, rồi sang bước thông số của Spike.
```

- **Used in:** `evidence/stress/aggregate_report.png`, `html_report_dashboard.png`, `stress.md` §5; AI-02 #20

---

## Prompt071 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 17:57 30/11/2026
- **Output received:** 17:57 30/11/2026
- **Feature / step:** Stress – kết luận
- **Purpose:** SV chốt 4 quyết định sau lần chạy (giữ lần chạy, kết luận, tải Soak, issue SQLite)
- **Prompt (verbatim):**

```text
đồng ý các đề xuất
```

- **AI output (verbatim):**

```text
Bash Locate lines to update
Bash Record decisions, commit, fill AI-02 and check time
Bash Fix time, commit AI-02 and push
Mình đã ghi 4 quyết định vào [stress.md](test-plans/design/stress.md) §6 (dòng Run 1–4) và cập nhật phần kết luận ở §5. Phần Stress đã xong.

**Đã chốt:**
1. **Giữ lần chạy này làm lần chính thức.** Lần chạy kiểm tra không quay vẫn ra đúng hiện tượng sụt, nên kết quả không phải do việc quay.
2. **Kết luận:**
   - Điểm gãy: chưa đạt tới, 0 lỗi ở mọi bậc.
   - Điểm bão hòa: bậc 2 (40 thread).
   - Tải ổn định tối đa: bậc 1 (20 thread, 266 req/s). Sụt đã bắt đầu ở cuối bậc 1.
3. **Soak chạy 20 thread với `think_scale` 0,02.** Các thông số còn lại sẽ chốt ở bước thông số của Soak. Đã ghi vào mục Soak trong PLAN.md.
4. **Nút thắt ghi SQLite** sẽ được ghi vào bug report ở bước Bug, sau Spike. Đã ghi vào mục Bug trong PLAN.md.

**AI-02 #20:** đã điền cột quyết định của SV.

**Commit:** `9a2b645` (`[Stress][result]`) và `8927211` (`[forms]`). Đã push, working tree sạch.

**Bước tiếp theo:** chạy bước thông số của Spike bằng skill `performance-testing`. Mình sẽ đề xuất tải nền, cường độ và độ dài đợt tăng vọt, cách đo thời gian hồi phục, và listener thứ ba. Mức tải sẽ dựa trên năng lực đo được ở Stress (≈ 146 req/s) chứ không theo lần đo năng lực 20 s ở §1.0.
```

- **Used in:** `stress.md` §5, §6 (Run 1–4); PLAN.md; AI-02 #20

---

## Prompt072 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:00 30/11/2026
- **Output received:** 18:04 30/11/2026
- **Feature / step:** Spike – thông số
- **Purpose:** Thông số Spike bằng skill, dựa trên số đo của Stress
- **Prompt (verbatim):**

```text
dùng skill /performance-testing sinh plan cho phần Spike
```

- **AI output (verbatim):**

```text
Skill
Bash Check spike design state and spike requirements
Bash Read the existing spike.md
Bash Read the scenario template and parameter rubric
Mình đọc phần thông số của Stress và các nguồn đã có cho Spike để làm theo cùng cấu trúc.
Bash Read Stress parameter tables and Spike sources
Bash See how the Stress parameter step was committed
Bash View the first Stress parameter proposal format
Write /home/hg/source/software-testing/week05/test-plans/design/spike.md
Bash Fix the code span and a citation, check Load pace figure
Bash Verify listener filter text and fix the pace citation
Mình kiểm tra trong tài liệu JMeter 5.6.3 trên máy xem listener Response Time Graph có tùy chọn lọc label và khoảng thời gian không.
Bash Read the Response Time Graph docs
Bash Add listener source, commit and push the Spike parameters
Bash Check time and add AI-02 row #21
Bash Fix times, commit and push AI-02
**Bước: thông số Spike.** Plan `.jmx` chưa được sinh. Theo skill, thông số phải được bạn chốt trước, giống cách đã làm với Stress. Sau khi bạn chốt, lượt sau mình sinh `test-plans/23120046_Spike_20261130.jmx`.

### Đề xuất (chi tiết và nguồn trong [spike.md](test-plans/design/spike.md))
Mức tải dựa trên **số đo của lần chạy Stress chính thức**: 20 thread được 266 req/s; từ 40 thread trở lên throughput dừng ở ≈ 146 req/s. Không dựa vào lần đo năng lực 20 s ở §1.0.

| Thông số | Đề xuất | Nguồn |
| --- | --- | --- |
| Cách tạo đợt tăng vọt | 2 Thread Group chạy song song: **nền** chạy suốt test, **tăng vọt** bắt đầu trễ hơn | k6 spike; ISTQB §1.2 (sau đỉnh phải "return to a steady state") |
| Nền | 5 thread, ramp-up 5 s, tải ≈ 70 req/s | Giả định (≈ 26 % tải ổn định tối đa); ramp-up theo JMeter §3.1 |
| Tăng vọt | 95 thread, **ramp-up 0** | 100 tài khoản − 5; k6 "non-existent ramp-up" |
| `think_scale` | 0,02, như Stress | Giả định. Với 100 tài khoản, `think_scale` 1 chỉ tạo được ≈ 29 req/s |
| Thời lượng | trước đỉnh 60 s, đỉnh 30 s, hồi phục 180 s, tổng **4 phút 30 giây** | k6 "very brief"; các con số là giả định |
| Tải đỉnh (tính) | 1 400 req/s, gấp 5,3 lần tải ổn định tối đa | ISTQB §4.2.5 |
| Listener | **Response Time Graph** | JMeter §18.3.13. Biểu đồ vẽ giá trị trung bình nên chỉ dùng để minh họa |
| Timeout, lệnh chạy | 5 s / 30 s; lệnh như Stress, đổi sang thư mục `spike` | Như Stress |

**Cách đánh giá (§2):**
- `p95_pre` là p95 của cửa sổ 10–60 s, trước đợt tăng vọt.
- **Hồi phục** khi có 3 cửa sổ 5 s liên tiếp không lỗi và p95 ≤ 2 × `p95_pre`.
- **Đạt** khi không có lỗi sau đợt tăng vọt và hồi phục trong vòng 180 s.
- Không chạy baseline riêng: mốc so sánh là giai đoạn trước đỉnh của chính lần chạy.

**Lưu ý trước:** hệ thống chạy theo mô hình đóng, nên khi đỉnh xảy ra throughput đo được sẽ chỉ quanh năng lực của backend (≈ 146–440 req/s), còn độ trễ thì tăng. Gần như chắc chắn sẽ không có lỗi. Điều đáng xem là backend có hồi phục sau khi đường ghi SQLite đã bị chậm hay không.

**Commit (đã push):** `146b8be` (`spike.md`), `139fb19` (AI-02 #21).

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Chỉ ghi `spike.md`, chưa sinh `.jmx` | – |
| Bước trước đã commit | 2 | Working tree sạch sau `8927211` | – |
| Mọi con số có nguồn hoặc ghi giả định | 2 | Cột Justification ghi k6, ISTQB, JMeter §3.1 / §18.3.13, `server.js` l. 74, `.jtl` của Stress, hoặc **Assumption** | – |
| Không lấy file thiết kế làm nguồn | 2 | Số đo dẫn tới `.jtl` của Stress; `load.md` chỉ được nhắc khi giải thích dải think-time | – |
| Lý do không mâu thuẫn với thiết kế | 2 | Mức tải được nâng bằng `think_scale` như Stress; mức nền thấp hơn điểm bắt đầu chậm | – |
| Thời lượng khớp với dạng tải | 2 | Nền = 60 + 30 + 180 = 270 s; đỉnh có độ trễ 60 s và kéo dài 30 s | – |
| Tiêu chí đạt được đặt trước lần chạy | 1 | Đã có đề xuất ở §2 | Chờ quyết định 3 |
| Tải yêu cầu được tính ra | 2 | 70 / 1 400 req/s | – |
| Số tài khoản ≥ số thread | 2 | 5 + 95 = 100 = số dòng `users.csv` | – |
| Mọi dòng của template đều có giá trị | 1 | Cột AI proposal đã đủ | Cột Final value chờ bạn |
| Nội dung của SV để SV quyết | 2 | Cột Final value để trống | – |

Gate: passed (các tiêu chí 1 điểm chỉ chờ bạn quyết định).

### Cần bạn quyết định
1. **Cách tạo đợt tăng vọt**
   - (a) 2 Thread Group thường.
   - (b) Open Model Thread Group theo tốc độ đến. Request vẫn được gửi đều dù backend chậm, nên giống tăng vọt thật hơn. Nhưng tính năng này còn *experimental* và phải kiểm lại "mỗi thread một tài khoản".
   - **Khuyên (a).**
2. **Mức nền**
   - Phương án: 5 thread (≈ 70 req/s); 10 thread (≈ 140 req/s, sát năng lực đã bão hòa, khó thấy hồi phục); 20 thread (ở mức này Stress đã bắt đầu chậm sau 75 s).
   - **Khuyên 5 thread.**
3. **Dung sai để coi là đã hồi phục**
   - Phương án: × 1,2 (con số đang ghi trong `sources.md`); × 2; max(× 2, 100 ms).
   - `p95_pre` dự kiến ≈ 6 ms. Khi đó × 1,2 = 7,2 ms, chỉ hơn 1,2 ms, gần bằng mức làm tròn 1 ms của mỗi mẫu, nên dễ báo "chưa hồi phục" chỉ vì dao động ngẫu nhiên. Còn 100 ms thì quá dễ đạt.
   - **Khuyên × 2, cần 3 cửa sổ liên tiếp.**
4. **Thời lượng**
   - Phương án: 60 / 30 / 180 s (tổng 4 phút 30 giây), hoặc kéo dài hồi phục lên 300 s (tổng 6 phút 30 giây).
   - **Khuyên 60 / 30 / 180 s.**

**Bước tiếp theo:** bạn chốt 4 quyết định trên. Mình sẽ điền cột Final value, rồi sinh plan Spike từ plan Load đã review: chỉ đổi thread group, `think_scale`, thời lượng và listener, đặt `serialize_threadgroups = false`.
```

- **Used in:** `test-plans/design/spike.md` §1–§3, §6; AI-02 #21

---

## Prompt073 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:13 30/11/2026
- **Output received:** 18:14 30/11/2026
- **Feature / step:** Spike – chốt thông số
- **Purpose:** SV đồng ý 4 quyết định thông số Spike
- **Prompt (verbatim):**

```text
đồng ý các đề xuất'
```

- **AI output (verbatim):**

```text
Bash Fill the Final value column and the decisions in spike.md
Bash Fill Final values and decisions using pipe-split cells
Bash Find other mentions of the 1.2 tolerance
Bash Update the tolerance row in sources.md, commit and push
Bash Fill AI-02 #21 decisions, commit and push
Mình đã ghi 4 quyết định vào [spike.md](test-plans/design/spike.md), thông số Spike đã chốt xong. Plan `.jmx` chưa được sinh: theo skill mỗi lượt chỉ làm một bước, nên việc sinh plan để lượt sau.

**Thông số đã chốt:**

| | Giá trị |
| --- | --- |
| Cách tạo đợt tăng vọt | 2 Thread Group thường chạy song song |
| Nền | 5 thread, ramp-up 5 s, ≈ 70 req/s |
| Tăng vọt | 95 thread, ramp-up 0, bắt đầu ở giây 60, kéo dài 30 s |
| Thời lượng | trước đỉnh 60 s, đỉnh 30 s, hồi phục 180 s, tổng 4 phút 30 giây |
| `think_scale` | 0,02 |
| Hồi phục | 3 cửa sổ 5 s liên tiếp không lỗi và p95 ≤ 2 × `p95_pre` |
| Đạt | không lỗi sau đợt tăng vọt và hồi phục trong 180 s |
| Listener | Response Time Graph |

**Thay đổi ngoài `spike.md`:** trong `sources.md`, dung sai hồi phục ghi trước đây là × 1,2 đã đổi thành × 2 theo quyết định 3.

**Commit (đã push, working tree sạch):**
- `88aefba`: `spike.md` và `sources.md`;
- `ab1023e`: AI-02 #21, đã điền cột quyết định của bạn.

**Bước tiếp theo:** sinh plan Spike từ plan Load đã review. Mình chỉ thay thread group (nền + tăng vọt), `think_scale`, thời lượng và listener, đặt `serialize_threadgroups = false`, giữ nguyên toàn bộ workflow. Bạn nhắn "sinh plan Spike" khi muốn làm tiếp.
```

- **Used in:** `spike.md` §1–§3, §6; `sources.md`; AI-02 #21

---

## Prompt074 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:17 30/11/2026
- **Output received:** 18:18 30/11/2026
- **Feature / step:** Spike – sinh plan
- **Purpose:** Sinh plan Spike (nền + tăng vọt) từ plan Load đã review
- **Prompt (verbatim):**

```text
dùng skill /performance-testing sinh plan Spike
```

- **AI output (verbatim):**

```text
Skill
Bash Find the Stress generator script
Bash Read the Stress generator script
Bash Find the Response Time Graph property names in the JMeter jar
Thuộc tính của Response Time Graph lấy được từ chính file jar của JMeter 5.6.3. Mình xem phần listener trong plan Load để thay cho đúng.
Bash Show the Load plan listener XML
Bash Write and run the Spike generator script
Bash Regenerate and parse-check the Spike plan
Bash Compare the Spike plan with the Load plan and the design file
Plan Spike đạt các phép so sánh. Theo cách đã làm với Stress, mình thêm bảng nguồn cho các thông số Spike vào `sources.md`.
Bash Read the Stress sources subsection format
Bash Add Spike sources rows, update spike.md, commit and push the plan
Bash Add AI-02 row #22, commit and push
**Bước: sinh plan Spike.** Plan đã sinh và commit đúng như lúc sinh, chưa chạy thử. Chạy thử thuộc bước review.

### Plan `test-plans/23120046_Spike_20261130.jmx`
Plan được chép từ plan Load đã review bằng script, giống cách làm Stress. Chỉ phần tải và listener thay đổi:

| Thành phần | Giá trị trong plan |
| --- | --- |
| Test Plan | `serialize_threadgroups` = **false**, để 2 nhóm thread chạy cùng lúc |
| `Spike base – W6 virtual users` | `${__P(base_threads,5)}` thread, ramp-up `${__P(base_rampup,5)}` s, delay 0. Duration = `pre_burst + burst_hold + recovery` = 270 s, tính bằng `__groovy` |
| `Spike burst – W6 virtual users` | `${__P(burst_threads,95)}` thread, ramp-up `${__P(burst_rampup,0)}`, startup delay `${__P(pre_burst,60)}` s, duration `${__P(burst_hold,30)}` s |
| `think_scale` | mặc định 0,02 |
| Listener | **Response Time Graph (Spike report view)**: khoảng 1 000 ms, lọc label `^0[1-7] .*`, ô Filename để trống. Tên thuộc tính lấy từ file jar của JMeter 5.6.3 |
| Comment plan | Lệnh chạy chính thức, giống hệt `spike.md` §1.3 |

**Kiểm tra lúc sinh (đọc file, chưa chạy):**
- Lệnh `diff` tên phần tử của skill: chỉ khác ở tên test plan, 2 thread group và listener.
- Mỗi sampler `01`–`07` xuất hiện 2 lần (một lần mỗi nhóm), mỗi sampler setUp 1 lần.
- So từng byte: cây con của cả 2 nhóm, phần biến, HTTP Defaults và setUp đều giống plan Load. Khác biệt duy nhất ở đây là `think_scale` mặc định 0,02.
- Lệnh chạy trong comment plan giống hệt `spike.md` §1.3.

**Các file khác:**
- `sources.md` có thêm bảng nguồn cho 8 thông số Spike.
- `spike.md` ghi tên plan.

**Commit (đã push, working tree sạch):**
- `16f72ec`: plan, `spike.md` và `sources.md`;
- `2b09496`: AI-02 #22, tổng 31 artifact.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Sinh plan, ghi nguồn; không chạy thử, không sửa sau khi sinh | – |
| Bước trước đã commit | 2 | `ab1023e`, working tree sạch | – |
| Nội dung của SV để SV quyết | 2 | Mọi giá trị mặc định là giá trị bạn đã chốt ở `spike.md` §1 | – |
| Workflow giữ nguyên (kịch bản mới) | 2 | `diff` tên phần tử và so từng byte cây con với plan Load | – |
| Các nhóm thread chạy cùng lúc | 2 | `serialize_threadgroups` = false | Kiểm bằng lần chạy ở bước review |
| Mỗi tham số là property có giá trị mặc định đã chốt | 1 | Đủ với mọi tham số chạy. Riêng khoảng 1 000 ms của listener là giá trị cố định, vì listener trong GUI không đọc được `${__P(...)}` | Chỉ là ghi chú, không cần sửa |
| Listener một chế độ xem, ô Filename trống, không dùng `-f` | 2 | Response Time Graph, khác Load (Summary Report) và Stress (Aggregate Report) | – |
| Lệnh chạy trong plan và trong file thiết kế giống nhau | 2 | So khớp từng ký tự | – |

Gate: passed

### Cần bạn quyết định
Không có quyết định mới.

### Bước tiếp theo
Review plan Spike: chạy các phép kiểm của skill trên bản sao nháp, mỗi lần một backend mới. Ngoài các phép kiểm chung, có 3 phép kiểm riêng cho Spike:
- đợt tăng vọt bắt đầu đúng giây 60 với ramp-up 0, và dừng ở giây 90;
- 5 + 95 thread dùng 100 tài khoản khác nhau giữa 2 nhóm;
- khi nhóm tăng vọt dừng, các request đang chạy dở kết thúc ra sao.

Bạn nhắn "review plan Spike" khi muốn làm tiếp.
```

- **Used in:** `test-plans/23120046_Spike_20261130.jmx`, `spike.md`, `sources.md`; AI-02 #22

---

## Prompt075 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:23 30/11/2026
- **Output received:** 18:27 30/11/2026
- **Feature / step:** Spike – review plan
- **Purpose:** Review plan Spike bằng các lần chạy kiểm tra
- **Prompt (verbatim):**

```text
dùng skill /performance-testing review plan Spike
```

- **AI output (verbatim):**

```text
Skill
Mình dùng lại các script kiểm tra đã viết cho lần review Stress, chỉnh lại cho Spike.
Bash Read the Stress review helper scripts
Bash See how the lockout copy disabled the fresh check
Bash Prepare the Spike review scratch folder and scripts
Phép kiểm 1 và 2: smoke rồi chạy lại ngay mà không khởi động lại backend (trạng thái cũ).
Bash Run the smoke and stale-state checks
Bash Run the shortened spike with XML output
Bash Analyse burst timing, accounts, threads and think-time
Bash Run the lockout check
Bash Run the official command text twice
Bash Compare the run-command report with the script
Bash Write §4 review results and commit
Bash Add AI-02 row #23, commit and push
**Bước: review plan Spike.** Plan đạt mọi phép kiểm, nên mình không sửa gì trong `.jmx` và bảng "AI sai gì" không có dòng nào. Mọi lần chạy đều trên bản sao nháp, mỗi lần một backend mới, không commit kết quả. Chi tiết ở [spike.md §4](test-plans/design/spike.md).

| Phép kiểm | Kết quả |
| --- | --- |
| Smoke | 101 mẫu setUp + 42 mẫu đo, 0 lỗi. Nhóm tăng vọt bắt đầu đúng ở giây `pre_burst` |
| Thời điểm đợt tăng vọt (chạy thu ngắn 40 s) | 95 thread khởi động trong khoảng 15,01–15,08 s, tức ramp-up 0 đúng. Mẫu cuối của nhóm kết thúc ở 25,13 s, chỉ 0,13 s sau khi hết đợt. Số thread active: 5 → 100 → 5 |
| Mỗi thread một tài khoản | 100 thread của 2 nhóm dùng 100 tài khoản khác nhau: nhóm nền 001–005, nhóm tăng vọt 006–100 |
| Think-time | Khoảng nghỉ ngắn nhất đúng bằng cận dưới. Dài nhất vượt cận trên tối đa **56 ms** trong đợt tăng vọt (ở Stress là 29 ms). Đây là giới hạn bạn đã chốt ở Stress |
| Assertion fail khi câu trả lời sai | **Không chạy lại**, xem quyết định 1 |
| Khóa tài khoản | Thread nền dùng tài khoản 001 bị trả `LOCKED (403)`, là lỗi đầu tiên trong `.jtl`, vòng lặp kết thúc ở đó. Thread tăng vọt vẫn chạy đủ `01`–`07` |
| Trạng thái cũ | Test dừng với `DATABASE NOT FRESH` |
| Lệnh chạy, chạy 2 lần | Lần 1 chạy được; report khớp `jtl_stats.py`, 0 sai lệch. Lần 2 báo thư mục chưa trống, không chạy gì, exit code vẫn là 0 (giống Stress) |
| Cùng workflow; con số; lệnh ghi ở 2 nơi | Đạt (đã kiểm lúc sinh plan) |
| Listener Response Time Graph | Chưa kiểm trong GUI. Sẽ thấy khi bạn mở `.jtl` của lần chạy chính thức |

**Ghi chú:** nhóm tăng vọt dừng giữa vòng lặp, nên số mẫu của nó giảm dần từ `01` đến `07` (1 052 → 962). Đây là hành vi bình thường, không phải lỗi.

**Commit (đã push, working tree sạch, cổng 3000 trống):**
- `087f254`: ghi kết quả review vào `spike.md` §4;
- `c3ff2fc`: AI-02 #23, tổng 32 artifact.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Chỉ ghi `spike.md` §4 | – |
| Bước trước đã commit | 2 | `2b09496`, working tree sạch | – |
| Mọi phép kiểm của skill đã chạy hoặc ghi N/A kèm lý do | 2 | 11 dòng trong §4.1, có lệnh và giờ chạy | – |
| Assertion đã được chứng minh fail khi câu trả lời sai | 1 | Phần assertion giống hệt plan Load đến từng byte; với Stress bạn đã chọn coi như đã kiểm | Chờ quyết định 1 |
| Đã kiểm khóa tài khoản và trạng thái cũ | 2 | Lúc 18:25:24 và 18:23:57 | – |
| Mọi phát hiện đều có trong bảng review | 2 | §4.2 ghi rõ "No finding" kèm lý do | – |
| Chỉ áp các sửa đã đồng ý, rồi kiểm lại | N/A | Không sửa plan | – |

Gate: passed (tiêu chí 1 điểm chỉ chờ bạn quyết định).

### Cần bạn quyết định
1. **Có chạy lại phép kiểm assertion không**
   - Phần assertion của 2 nhóm giống hệt plan Load đến từng byte.
   - Phương án: (a) coi như đã kiểm ở `load.md` §4.1, giống quyết định của Stress; (b) chạy lại 4 trường hợp dữ liệu sai, khoảng 2 phút.
   - **Khuyên (a).**

### Bước tiếp theo
Bạn chạy chính thức Spike, khoảng 4 phút 30 giây. Lệnh nằm ở `spike.md` §1.3; các bước giống Stress:
1. khởi động lại backend;
2. kiểm tra `results/spike/` và `reports/spike/` đang trống;
3. mở `htop -p <PID>` cạnh JMeter;
4. chạy lệnh;
5. đếm số lần 403;
6. tắt backend.

Lúc chạy, trên console số thread active (`Active`) phải đi 5 → 100 (ở giây 60) → 5 (sau giây 90). Khi đóng JMeter GUI, nhớ chọn **No** để không lưu plan.
```

- **Used in:** `spike.md` §4; AI-02 #23

---

## Prompt076 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 18:47 30/11/2026
- **Output received:** 18:47 30/11/2026
- **Feature / step:** Spike – lệnh chạy
- **Purpose:** In lệnh chạy chính thức Spike từng bước
- **Prompt (verbatim):**

```text
các lệnh chạy spike
```

- **AI output (verbatim):**

````text
Lệnh lấy từ [spike.md §1.3](test-plans/design/spike.md). Giống lần Stress, mình chia ra 3 terminal.

### 1. Khởi động lại backend (terminal 1)
```bash
cd ~/source/software-testing/week05/eshop-sut/backend
node server.js > /dev/null 2>&1 &
BPID=$!
echo $BPID
ss -ltnp | grep ':3000 '
```
- Khởi động lại sẽ tạo database mới: chưa có tài khoản test, không có tài khoản bị khóa. Nếu bỏ bước này, setUp dừng test với lỗi `DATABASE NOT FRESH`.
- Lệnh `ss` phải cho thấy cổng 3000 đang lắng nghe, với PID trùng `$BPID`.

### 2. Mở monitor tài nguyên (terminal 2)
```bash
htop -p <PID ở bước 1>
```
- Đặt cửa sổ này cạnh cửa sổ JMeter để chụp chung một khung hình.

### 3. Kiểm tra thư mục kết quả đang trống (terminal 3)
```bash
cd ~/source/software-testing/week05
ls -A results/spike reports/spike
```
- Kết quả đúng là "No such file or directory" hoặc không in gì. Nếu thư mục chưa trống, JMeter chỉ báo lỗi chứ vẫn trả exit code 0, nên phải tự nhìn.

### 4. Chạy chính thức (terminal 3, khoảng 4 phút 30 giây)
```bash
jmeter -n -t test-plans/23120046_Spike_20261130.jmx -l results/spike/23120046_Spike_20261130.jtl -e -o reports/spike -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
```
- Mọi thông số đã là giá trị mặc định trong plan: nền 5 thread, đợt tăng vọt 95 thread ở giây 60–90, hồi phục 180 s, `think_scale` 0,02. Các flag `-J` có ý nghĩa giống lần Stress.
- Trên console, dòng `Active:` phải đi như sau:

| Thời điểm | `Active` |
| --- | --- |
| 0–60 s | 5 |
| 60–90 s | 100 (tăng vọt ngay, không có ramp-up) |
| sau 90 s | 5 |

- Ảnh chụp JMeter và `htop` trong cùng một khung hình nên có ít nhất 2 tấm: một tấm trong đợt tăng vọt (`Active: 100`) và một tấm sau đó (`Active: 5`).
- Chờ JMeter tự tạo report xong.

### 5. Đếm số lần đăng nhập bị từ chối (403)
```bash
grep -c ',03 Login,403,' results/spike/23120046_Spike_20261130.jtl
```
- Nếu kết quả là 0 thì không cần ghi các bước reset khóa tài khoản.

### 6. Tắt backend (terminal 1)
```bash
kill $BPID
ss -ltnp | grep ':3000 '
```
- Lệnh `ss` không in gì nghĩa là cổng 3000 đã trống.

### 7. Mở report view và HTML report (terminal 3)
```bash
jmeter -t test-plans/23120046_Spike_20261130.jmx
```
- Chọn listener **Response Time Graph (Spike report view)**.
- Ô *Filename* → **Browse…** → chọn `results/spike/23120046_Spike_20261130.jtl`.
- Mở tab **Graph** rồi bấm **Display Graph** để vẽ biểu đồ. Chụp màn hình.
- Khi đóng JMeter, bấm **No** để không lưu plan.

```bash
xdg-open reports/spike/index.html
```
- Lệnh này mở HTML report trong trình duyệt. Chụp màn hình.

Nếu lần chạy bị ngắt: xóa `results/spike/` và `reports/spike/`, rồi chạy lại từ bước 1.

Chạy xong, bạn báo mình để ghi vào `spike.md` §5 và commit.

Quyết định về phép kiểm assertion (mình khuyên (a): coi như đã kiểm ở plan Load) vẫn đang chờ bạn. Bạn trả lời cùng lúc báo chạy xong cũng được.
````

- **Used in:** not used (hướng dẫn trong chat)

---

## Prompt077 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:18 30/11/2026
- **Output received:** 19:23 30/11/2026
- **Feature / step:** Spike – chạy chính thức
- **Purpose:** Ghi kết quả lần chạy Spike, chạy kiểm tra sau khi khởi động lại, commit
- **Prompt (verbatim):**

```text
đã chạy xong Spike, ghi kết quả và commit, chọn (a)
```

- **AI output (verbatim):**

````text
Bash Inspect Spike run outputs and screenshots
Đã có `.jtl` và report. Trong `~/Pictures/Screenshots` không có ảnh mới, nên mình tìm ảnh ở chỗ khác rồi tính số liệu.
Bash Find screenshots and compute Spike statistics
Bash Per-label stats before, during and after the burst
Bash Read the database state after the Spike run, read-only
Bash Run a 40 s base-only check on a fresh backend
Bash Extract candidate frames from the Spike recording
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/f_137.png
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/f_212.png
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/f_400.png
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/f_460.png
Bash Check frames between 19:17 and 19:18 for the GUI graph
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/strip.png
Ở giây 430 của video, Response Time Graph đã được vẽ. Mình lấy khung hình đầy đủ ở đoạn đó.
Bash Extract full frames of the Response Time Graph
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/g_433.png
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/g_425.png
Bash Crop the Settings tab from the recording
Read /tmp/claude-1000/-home-hg-source-software-testing/2900822b-4e5c-454c-a022-8c323cba82eb/scratchpad/spike-review/frames/settings_415.png
Bash Cross-check the report and save evidence frames
Plan Spike lại bị JMeter GUI lưu đè. Mình xem diff.
Bash Inspect the GUI change to the Spike plan
Bash Back up the GUI-saved Spike plan and restore it
Mình ghi quyết định (a) của bạn cho phần review trước, thành một commit riêng.
Bash Record the review decision and commit
Bash Find the exact assertion row text
Bash Check recent commits and the current spike.md sections
Bash Read the updated criteria, review rows and decisions
Bash Check AI-02 rows and totals after the parallel session
Mình ghi kết quả vào `spike.md` §5 và thêm dòng 4 vào bảng §4.2 cho chi tiết thiếu ở hướng dẫn Response Time Graph.
Bash Write the Spike official run results and decisions
Bash Tick the Spike item and commit the official run
Mình thêm dòng AI-02 #24, chỉ thêm dòng của mình và cập nhật tổng.
Bash Add AI-02 row #24, commit and push
**Bước: lần chạy chính thức Spike.** Kết quả đã ghi vào [spike.md §5](test-plans/design/spike.md) và commit. Lần chạy hợp lệ và không có lỗi, nhưng sau đợt tăng vọt **hệ thống không hồi phục**: p95 dừng ở ≈ 30 ms suốt 180 s, trong khi trước đỉnh chỉ 5 ms.

**Về lựa chọn (a) cho phép kiểm assertion:** một phiên làm việc khác đã làm review lần 2 của Spike lúc 18:37–18:44 và đã ghi lựa chọn này là quyết định Review 5, nên mình không ghi lại. Phiên đó cũng đổi ngưỡng hồi phục thành max(2 × `p95_pre`, p95 cao nhất của các cửa sổ trước đỉnh). Mình tính kết quả theo ngưỡng mới này.

### Kết quả (từ `.jtl` bằng `jtl_stats.py`; report khớp script, 0 sai lệch)
- **Lần chạy:** 19:12:03–19:16:33, 33 036 mẫu đo, **0 lỗi**, **0 lần login bị 403**. setUp đạt 101/101.

| Giai đoạn | Thread | req/s | p95 Total |
| --- | ---: | ---: | ---: |
| Trước đỉnh (10–60 s) | 5 | 68,8 | **5,0 ms** (`p95_pre`) |
| Đỉnh 60–80 s | 100 | ≈ 740 | 140–205 ms |
| Đỉnh 80–90 s | 100 | 485 → 145 | 1,1 → 1,5 s (sụt giống Stress) |
| Sau đỉnh (90–270 s) | 5 | 61,7 | **30 ms** |

- **Ngưỡng hồi phục:** max(2 × 5, 6) = **10 ms**. Sau giây 90 không cửa sổ 5 s nào xuống dưới ngưỡng này (thấp nhất 25,6 ms) và p95 không có xu hướng giảm.
- **Label nào chậm sau đỉnh:**
  - các label ghi SQLite chậm 5–8 lần (`01` 6,4 → 48,7 ms);
  - các label chỉ đọc chậm 5–7 lần, vì chúng chờ chung một kết nối `sqlite3` với lệnh ghi;
  - `06 Add to cart` (giỏ hàng trong bộ nhớ) không đổi.
- Lần chạy đối chứng của phiên kia cho thấy riêng nhóm nền giữ phẳng 4–5 ms suốt 270 s, nên mức chậm này do đợt tăng vọt gây ra.
- **Lần chạy kiểm tra sau đó** (nháp, không commit): backend mới, chỉ nhóm nền, 40 s → p95 trở về 5,0 ms. Như vậy khởi động lại backend xóa được mức chậm. Nguyên nhân cụ thể (process, file database hay đĩa) vẫn là giả thuyết, để dành cho phần phân tích ở Task 2.
- **Đề xuất kết luận:** Spike **không đạt** vì không hồi phục, dù không có lỗi nào. Mức chậm vẫn dưới 100 ms, tức người dùng chưa cảm nhận được; report sẽ nêu cả hai ý.

### Hai sự cố trong lúc làm
- **Plan lại bị JMeter GUI lưu đè** khi đóng (ô Filename trỏ tới `.jtl` chính thức). Mình đã khôi phục plan bằng `git checkout`; bản bị lưu được giữ trong scratch.
- **Hướng dẫn của mình ở bước 7 thiếu bước Apply** (dòng 4 trong bảng §4.2, lỗi của mình). Tài liệu JMeter ghi phải bấm *Apply interval* và *Apply filter* trước *Display Graph*. Vì thiếu hai nút đó, ảnh biểu đồ hiện có điểm cách nhau 10 s và có thêm 2 đường `00 setUp`.

### Ảnh
Không có ảnh chụp màn hình mới, nên mình lấy 4 khung hình nguyên bản từ video `/home/hg/2026-11-30 19-10-58.mp4` vào `evidence/spike/`:
- trong đỉnh (`Active: 100`);
- sau đỉnh (`Active: 5`);
- Response Time Graph;
- HTML report.

**Commit (đã push, working tree sạch, cổng 3000 trống):** `4f2be72` (`[Spike][run]`) và `f5a6c03` (AI-02 #24, tổng 34 artifact).

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Ghi kết quả chạy; lần chạy nháp chỉ để kiểm tra việc khởi động lại | – |
| Đã áp các sửa của SV | 2 | Lựa chọn (a) đã có sẵn là Review 5 | – |
| Số liệu lấy từ lần chạy thật, không sửa | 2 | Số tính bằng script kèm lệnh; ảnh là khung hình gốc | – |
| `.jtl`, report và ảnh chụp chung một commit | 1 | `4f2be72` | Ảnh biểu đồ nên chụp lại (quyết định 3) |
| Đã đếm 403 | 2 | 0 | – |
| Kết luận chỉ là đề xuất | 2 | §5 ghi "(proposed)" | Chờ quyết định 1–2 |

Gate: passed (tiêu chí 1 điểm chỉ chờ bạn quyết định).

### Cần bạn quyết định (`spike.md` §6, dòng Run 1–4)
1. **Giữ lần chạy này làm lần chính thức?** **Khuyên giữ.**
2. **Kết luận:** 0 lỗi; không hồi phục trong 180 s → Spike **không đạt**. **Khuyên đồng ý.**
3. **Ảnh Response Time Graph**
   - (a) chụp lại sau khi bấm Apply: điểm cách nhau 1 s, chỉ 7 đường `01`–`07`;
   - (b) giữ ảnh hiện tại và ghi chú lý do.
   - **Khuyên (a).** Nên mở **bản sao** của plan để đóng GUI không lưu đè được:
     ```bash
     cd ~/source/software-testing/week05
     cp test-plans/23120046_Spike_20261130.jmx /tmp/spike_view.jmx
     jmeter -t /tmp/spike_view.jmx
     ```
     Sau đó: *Browse…* chọn `results/spike/23120046_Spike_20261130.jtl` → tab Settings → **Apply interval** → **Apply filter** → **Display Graph** → chụp màn hình.
4. **Mức chậm kéo dài sau đỉnh**
   - Phương án: gộp vào issue về nút thắt ghi SQLite ở bước Bug; tạo issue riêng; hoặc chỉ nêu trong report.
   - **Khuyên gộp vào issue SQLite.**

### Bước tiếp theo
Bạn trả lời 4 quyết định trên, và nếu chọn (a) ở quyết định 3 thì gửi ảnh biểu đồ mới. Sau đó sang Soak, bắt đầu bằng bước thông số.
````

- **Used in:** `spike.md` §4.2, §5, §6; `results/spike/`, `reports/spike/`, `evidence/spike/`; AI-02 #24

---

## Prompt078 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:24 30/11/2026
- **Output received:** 19:24 30/11/2026
- **Feature / step:** Spike – bằng chứng
- **Purpose:** Thay khung hình report bằng ảnh chụp của SV
- **Prompt (verbatim):**

```text
đã thêm hai ảnh chụp màn hình, thêm vào làm bằng chứng
```

- **AI output (verbatim):**

````text
Bash Find the two new screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 19-19-29.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 19-19-44.png
Bash Replace report frames with the student's screenshots, update records, commit
Mình đã thêm 2 ảnh vào `evidence/spike/` (chép nguyên, ảnh gốc vẫn ở `~/Pictures/Screenshots`). Chúng thay cho 2 khung hình mình trích từ video, vì cùng màn hình nhưng có độ phân giải gốc nên rõ hơn:

- `response_time_graph.png`: ảnh lúc 19:19:29;
- `html_report_dashboard.png`: ảnh lúc 19:19:44 (Total 33 036 mẫu, 0 lỗi, p95 180 ms).

Hai ảnh lúc đang chạy (trong đỉnh và sau đỉnh) vẫn là khung hình từ video. Đã cập nhật `spike.md` §5 và AI-02 #24. Commit `0e63b1c` và `ff2f7e5`, đã push, working tree sạch.

**Ảnh biểu đồ chưa đúng thiết kế.** Ảnh 19:19:29 vẫn được chụp trước khi bấm Apply, nên các điểm cách nhau 10 s và có 2 đường `00 setUp`. Hình dạng đợt tăng vọt và mức chậm kéo dài sau đó vẫn nhìn rõ. Đây là quyết định 3 bên dưới.

**4 quyết định từ lượt trước vẫn chờ bạn** (`spike.md` §6, dòng Run 1–4):
1. Giữ lần chạy này làm lần chính thức (mình khuyên giữ).
2. Kết luận: 0 lỗi, không hồi phục trong 180 s, nên Spike không đạt (mình khuyên đồng ý).
3. Ảnh Response Time Graph: (a) chụp lại sau khi bấm *Apply interval* rồi *Apply filter*; (b) giữ ảnh hiện tại và ghi chú. Mình khuyên (a), mở bản sao của plan để đóng GUI không lưu đè được:
   ```bash
   cd ~/source/software-testing/week05
   cp test-plans/23120046_Spike_20261130.jmx /tmp/spike_view.jmx
   jmeter -t /tmp/spike_view.jmx
   ```
4. Mức chậm kéo dài sau đỉnh: gộp vào issue về nút thắt ghi SQLite ở bước Bug (mình khuyên gộp).
````

- **Used in:** `evidence/spike/response_time_graph.png`, `html_report_dashboard.png`, `spike.md` §5; AI-02 #24

---

## Prompt079 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:26 30/11/2026
- **Output received:** 19:26 30/11/2026
- **Feature / step:** Spike – kết luận
- **Purpose:** SV chốt 4 quyết định sau lần chạy; kiểm ảnh Response Time Graph
- **Prompt (verbatim):**

```text
tôi đồng ý với các quyết định trên
check lại ảnh tôi mới chụp màn hình có đúng chưa
```

- **AI output (verbatim):**

```text
Bash Find the newest screenshot
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 19-25-48.png
Bash Record the Spike run decisions and commit
Bash Keep row 4 cause proposed, update AI-02 and push
Ảnh lúc 19:25 mới đạt một nửa: bộ lọc label đã đúng, nhưng khoảng thời gian vẫn là 10 s, nên mình chưa thêm ảnh này vào bằng chứng. Còn 4 quyết định bạn đồng ý thì đã được ghi.

### Kiểm tra ảnh 19:25:48
| Điểm kiểm | Kết quả |
| --- | --- |
| Mở bản sao `/tmp/spike_view.jmx` | ✅ Plan thật không bị đụng tới |
| Ô Filename trỏ tới `.jtl` của Spike | ✅ |
| Chỉ có 7 đường `01`–`07`, không còn `00 setUp` | ✅ Bộ lọc đã áp dụng |
| Mỗi điểm 1 s | ❌ Vẫn 10 s: các điểm đặt ở 19:12:00, 19:12:10, …, đợt tăng vọt chỉ có 4 điểm |

**Cách sửa:** biểu đồ chỉ đổi khoảng thời gian sau khi bấm *Apply interval* rồi vẽ lại.
1. Sang tab **Settings**, ô **Interval (ms)** phải là `1000`. Nếu chưa phải thì gõ `1000`.
2. Bấm **Apply interval**.
3. Bấm **Apply filter**: chỉ để chắc chắn, bộ lọc thật ra đã đúng.
4. Bấm **Display Graph**, sang tab **Graph**. Trục thời gian phải dày hơn hẳn, khoảng 270 điểm, đỉnh nhọn hơn.
5. Chụp màn hình. Đóng JMeter thì **No**: đây là bản sao nên lưu hay không cũng không ảnh hưởng plan thật.

Nếu sau khi làm vậy vẫn chỉ ra điểm cách nhau 10 s, bạn báo mình. Khi đó có thể giữ ảnh 19:25 và ghi chú trong report rằng biểu đồ vẽ theo khoảng 10 s. Biểu đồ chỉ dùng để minh họa; kết luận dựa trên p95 tính bằng script với cửa sổ 5 s.

### Đã ghi 4 quyết định (`spike.md` §6, dòng Run 1–4)
1. Giữ lần chạy này làm lần chính thức.
2. Kết luận: 0 lỗi, không hồi phục trong 180 s, nên **Spike không đạt**.
3. Chụp lại Response Time Graph: chờ ảnh mới.
4. Mức chậm sau đỉnh gộp vào issue về nút thắt ghi SQLite ở bước Bug. Đã ghi vào mục Bug trong PLAN.md.

Dòng 4 của bảng §4.2 (lỗi của mình trong hướng dẫn mở biểu đồ): phần sửa đã ghi "Decided by: Student". Riêng lý do "model limitation" vẫn để là đề xuất, vì bạn chưa chốt lý do đó. Nếu bạn đồng ý lý do này, nói mình một câu để mình bỏ chữ "(proposed)".

**Commit (đã push, working tree sạch):**
- `199ea9f`: ghi các quyết định;
- `5378ebd`: trả lý do của dòng 4 về trạng thái đề xuất, vì commit trước mình lỡ bỏ chữ "(proposed)";
- `3ea2f35`: AI-02 #24.

**Bước tiếp theo:** bạn gửi ảnh biểu đồ mới để mình thay vào `evidence/spike/response_time_graph.png`. Sau đó sang Soak, bắt đầu bằng bước thông số.
```

- **Used in:** `spike.md` §5, §6 (Run 1–4); PLAN.md; AI-02 #24

---

## Prompt080 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:30 30/11/2026
- **Output received:** 19:31 30/11/2026
- **Feature / step:** Spike – bằng chứng
- **Purpose:** Kiểm ảnh Response Time Graph mới (điểm 1 s, 7 đường) và thay vào bằng chứng
- **Prompt (verbatim):**

```text
gòi nè
[1 image(s) attached]
```

- **AI output (verbatim):**

```text
Bash Find the 19:30 screenshot
Bash Replace the graph screenshot, update records, commit and push
Ảnh lúc 19:30 đã đúng, mình đã thay vào `evidence/spike/response_time_graph.png`:

| Điểm kiểm | Kết quả |
| --- | --- |
| Mở từ bản sao `/tmp/spike_view.jmx` | ✅ |
| Mỗi điểm cách nhau 1 s | ✅ Trục ghi 19:12:03, 19:12:06, …, dày điểm |
| Chỉ 7 đường `01`–`07` | ✅ Không còn `00 setUp` |
| Hình dạng khớp số liệu | ✅ Trước đỉnh phẳng gần 0. Từ 19:13:03 tăng lên 80–160 ms, đỉnh ≈ 1,6 s lúc 19:13:27–19:13:33, khớp đoạn sụt ở giây 80–90. Sau đỉnh là đường phẳng hơi cao hơn mức trước đỉnh, đúng mức ≈ 30 ms không hồi phục |

Đã cập nhật `spike.md` §5 và dòng 4 của bảng §4.2 (ghi đã chụp lại lúc 19:30), cùng AI-02 #24. Commit `d3302fe` và `c2de1da`, đã push, working tree sạch.

**Spike đã xong:** plan → review → chạy chính thức → kết luận (không đạt vì không hồi phục) → bằng chứng đầy đủ.

**Còn 1 điểm nhỏ:** lý do của dòng 4 trong bảng §4.2 (mình đề xuất "model limitation": mình đã đọc tài liệu nói phải bấm Apply mà không đưa vào hướng dẫn) vẫn đang để là đề xuất. Nếu bạn đồng ý, mình sẽ bỏ chữ "(proposed)".

**Bước tiếp theo:** Soak, bắt đầu bằng bước thông số. Mức tải đã chốt ở Stress là 20 thread với `think_scale` 0,02. Thời lượng theo đề là 10–15 phút. Soak cần thêm file CSV tài nguyên ghi bằng `scripts/monitor-backend.sh`.
```

- **Used in:** `evidence/spike/response_time_graph.png`, `spike.md` §4.2, §5; AI-02 #24

---

## Prompt081 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:31 30/11/2026
- **Output received:** 19:33 30/11/2026
- **Feature / step:** Soak – thông số
- **Purpose:** Thông số Soak bằng skill, dựa trên số đo của Stress và Spike
- **Prompt (verbatim):**

```text
dùng skill /performance-testing sinh plan Soak
```

- **AI output (verbatim):**

```text
Skill
Bash Check repo state, Soak requirements and the monitor script
Soak dùng một Thread Group, mức tải đã chốt ở Stress (quyết định Run 3: 20 thread, `think_scale` 0,02). Mình viết `soak.md` theo template của skill.
Write /home/hg/source/software-testing/week05/test-plans/design/soak.md
Mình kiểm tra trong tài liệu JMeter 5.6.3 xem Aggregate Graph có bộ lọc label như mình ghi không.
Bash Read the Aggregate Graph docs
Bash Fix the listener row, commit and push soak.md
Bash Check whether soak.md changed after the commit
Bash Check the last AI-02 artifact number and totals
Bash Add AI-02 row #25, commit and push
**Bước: thông số Soak.** Plan `.jmx` chưa được sinh. Theo skill, thông số phải được bạn chốt trước, giống Stress và Spike.

### Đề xuất (chi tiết và nguồn trong [soak.md](test-plans/design/soak.md))
| Thông số | Đề xuất | Nguồn |
| --- | --- | --- |
| Dạng tải | 1 Thread Group, số thread không đổi | Skill ("One Thread Group … e.g. Soak"); k6 soak |
| Thread | **20**, với `think_scale` 0,02 | Tải ổn định tối đa đo được ở Stress (266 req/s), đã chốt ở quyết định Run 3 |
| Ramp-up | 20 s | JMeter §3.1 |
| Thời lượng | **900 s = 15 phút** (ổn định 14 phút 40 giây) | Đề §6 "10–15 minutes". k6 nói soak thường kéo dài hàng giờ, nên 15 phút là một giới hạn |
| Tải yêu cầu (tính) | 279 req/s, ≈ 240 000 mẫu | ISTQB §4.2.5 |
| Think-time, timeout | Như các plan khác | – |
| Listener | **Aggregate Graph**, view thứ 4 | JMeter §18.3.12. Listener này **không lưu cài đặt vào `.jmx`**, nên phải đặt bộ lọc label trong GUI mỗi lần mở |
| Log tài nguyên | `scripts/monitor-backend.sh evidence/soak/resources.csv`, mỗi giây | CLAUDE.md; đề yêu cầu "memory ceiling" |

**Cách đánh giá (§2), theo từng cửa sổ 60 s:**
- **Cửa sổ ổn định** = 0 lỗi và p95 Total ≤ 100 ms (cùng ngưỡng "tải ổn định tối đa" của Stress).
- **Đạt** khi các cửa sổ 2–15 đều ổn định. Cửa sổ 1 có ramp-up nên không xét.
- **Ngưỡng chịu tải (endurance threshold)** báo bằng số:
  - req/s ổn định tối đa;
  - RSS tối đa và xu hướng tăng (MB/phút);
  - CPU trung bình và tối đa.
- Dự kiến RSS sẽ tăng dần, vì giỏ hàng nằm trong bộ nhớ và không bị xóa sau checkout (HW04 BUG-13).

**Rủi ro cần biết trước:** ở 20 thread, Stress đã bắt đầu chậm từ giây 75. Vì vậy Soak rất có thể **không** ổn định suốt 15 phút. Nếu vậy, kết quả sẽ chỉ ra thời điểm bắt đầu mất ổn định và ngưỡng thật nằm dưới 20 thread. Bạn đã chọn mức này ở quyết định Run 3 chính là để kiểm điều đó.

**Commit (đã push, working tree sạch):** `23fa786` (`soak.md`) và `7bac1b8` (AI-02 #25, tổng 35 artifact).

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Chỉ ghi `soak.md`, chưa sinh `.jmx` | – |
| Bước trước đã commit | 2 | `c2de1da`, working tree sạch | – |
| Mọi con số có nguồn hoặc ghi giả định | 2 | Cột Justification ghi JMeter §3.1 / §18.3.12, đề §6, k6, ISTQB, `.jtl` của Stress / Spike, hoặc **Assumption** | – |
| Không lấy file thiết kế làm nguồn | 2 | Số đo dẫn tới `.jtl`. `stress.md` §6 chỉ được nhắc để ghi lại quyết định đã chốt | – |
| Lý do không mâu thuẫn với thiết kế | 2 | Mức tải = tải ổn định tối đa của Stress, cách nâng tải bằng `think_scale` như Stress | – |
| Thời lượng khớp với dạng tải | 2 | Duration 900 s = ramp-up 20 s + ổn định 880 s | – |
| Tiêu chí đạt được đặt trước lần chạy | 1 | Đã có đề xuất ở §2 | Chờ quyết định 2 |
| Tải yêu cầu được tính ra | 2 | 279 req/s | – |
| Số tài khoản ≥ số thread | 2 | 20 ≤ 100 | – |
| Mọi dòng của template đều có giá trị | 1 | Cột AI proposal đã đủ | Cột Final value chờ bạn |

Gate: passed (các tiêu chí 1 điểm chỉ chờ bạn quyết định).

### Cần bạn quyết định
1. **Thời lượng**
   - Phương án: 15 phút (mức trên của đề, đủ dài để thấy xu hướng bộ nhớ) hoặc 10 phút.
   - **Khuyên 15 phút.**
2. **Tiêu chí "ổn định" cho mỗi cửa sổ 60 s**
   - (a) 0 lỗi và p95 ≤ 100 ms, cùng ngưỡng với Stress.
   - (b) 0 lỗi và p95 ≤ 2 × p95 của cửa sổ 2 (≈ 18 ms), tức đo độ trôi so với chính lúc đầu Soak. Ngưỡng này chặt hơn nhiều: đợt chậm kiểu Stress ở giây 75 sẽ bị tính là không ổn định ngay.
   - **Khuyên (a)**, để thống nhất với cách đã xác định tải ổn định tối đa ở Stress.
3. **Listener**
   - (a) Aggregate Graph: view thứ 4, khác cả 3 plan kia, nhưng bộ lọc phải đặt trong GUI.
   - (b) Response Time Graph với khoảng 10 s: thấy được xu hướng theo thời gian, nhưng trùng loại với Spike.
   - **Khuyên (a).** Xu hướng theo thời gian đã có trong các biểu đồ theo thời gian của HTML report và bảng 60 s của script.

**Bước tiếp theo:** bạn chốt 3 quyết định. Mình sẽ điền cột Final value, rồi ở lượt sau sinh plan Soak từ plan Load đã review.
```

- **Used in:** `test-plans/design/soak.md` §1–§3, §6; AI-02 #25

---

## Prompt082 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:33 30/11/2026
- **Output received:** 19:34 30/11/2026
- **Feature / step:** Soak – chốt thông số
- **Purpose:** SV đồng ý 3 quyết định thông số Soak
- **Prompt (verbatim):**

```text
đồng ý các đề xuất
```

- **AI output (verbatim):**

```text
Bash Fill the Soak final values and decisions, update AI-02, commit and push
Mình đã ghi 3 quyết định vào [soak.md](test-plans/design/soak.md), thông số Soak đã chốt xong. Plan `.jmx` chưa được sinh: theo skill mỗi lượt chỉ làm một bước, nên việc sinh plan để lượt sau.

**Thông số đã chốt:**

| | Giá trị |
| --- | --- |
| Dạng tải | 1 Thread Group, 20 thread, `think_scale` 0,02, ramp-up 20 s |
| Thời lượng | 900 s = 15 phút |
| Tải yêu cầu | ≈ 279 req/s |
| Cửa sổ ổn định (60 s) | 0 lỗi và p95 Total ≤ 100 ms |
| Đạt | các cửa sổ 2–15 đều ổn định |
| Ghi bằng số, không chấm đạt/không đạt | req/s ổn định tối đa, RSS tối đa và xu hướng (MB/phút), CPU |
| Listener | Aggregate Graph (bộ lọc label đặt trong GUI) |
| Log tài nguyên | `scripts/monitor-backend.sh evidence/soak/resources.csv` |

**Commit (đã push, working tree sạch):**
- `ac1daa5`: `soak.md`, đã điền cột Final value và §6;
- `c33fe00`: AI-02 #25, đã điền cột quyết định của bạn.

**Bước tiếp theo:** sinh plan Soak từ plan Load đã review. Mình chỉ đổi Thread Group (20 thread, 900 s), `think_scale` và listener (Aggregate Graph), giữ nguyên toàn bộ workflow. Bạn nhắn "sinh plan Soak" khi muốn làm tiếp.
```

- **Used in:** `soak.md` §1–§3, §6; AI-02 #25

---

## Prompt083 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:34 30/11/2026
- **Output received:** 19:35 30/11/2026
- **Feature / step:** Soak – sinh plan
- **Purpose:** Sinh plan Soak từ plan Load đã review
- **Prompt (verbatim):**

```text
dùng skill /performance-testing sinh plan Soak
```

- **AI output (verbatim):**

```text
Skill
Mình sinh plan Soak từ plan Load đã review. Trước tiên xem Thread Group của plan Load để chỉ đổi đúng các giá trị mặc định.
Bash Read the Load thread group and its properties
Bash Generate the Soak plan and run the same-workflow checks
Plan Soak đạt các phép so sánh với plan Load. Mình kiểm tra còn sót chữ "Load" nào trong comment không, rồi thêm bảng nguồn vào `sources.md`.
Bash Look for leftover Load wording in the plans
Bash Add Soak sources rows, commit and push the plan
Bash Add AI-02 row #26, commit and push
**Bước: sinh plan Soak.** Plan đã sinh và commit đúng như lúc sinh, chưa chạy thử. Chạy thử thuộc bước review.

### Plan `test-plans/23120046_Soak_20261130.jmx`
Plan được chép từ plan Load đã review bằng script, giống Stress và Spike:

| Thành phần | Giá trị trong plan |
| --- | --- |
| Thread Group | `Soak – W6 virtual users`: `${__P(threads,20)}`, ramp-up `${__P(rampup,20)}`, duration `${__P(duration,900)}` |
| `think_scale` | mặc định 0,02 |
| `serialize_threadgroups` | giữ `true` như plan Load, vì chỉ có 1 nhóm chính |
| Listener | **Aggregate Graph (Soak report view)**, ô Filename để trống. Comment ghi rõ bộ lọc label phải đặt trong GUI, vì listener này không lưu cài đặt vào `.jmx` |
| Comment plan | Lệnh chạy chính thức (giống hệt `soak.md` §1.3) và lệnh ghi log tài nguyên `scripts/monitor-backend.sh evidence/soak/resources.csv` |

**Kiểm tra lúc sinh (đọc file, chưa chạy):**
- Lệnh `diff` tên phần tử của skill: chỉ khác ở tên test plan, Thread Group và listener.
- Mỗi sampler `01`–`07` có 1 lần, các sampler setUp 1 lần.
- So từng byte: cây con của Thread Group, phần biến, HTTP Defaults và setUp đều giống plan Load. Khác biệt duy nhất ở đây là `think_scale` mặc định 0,02.
- Lệnh chạy trong comment plan giống hệt `soak.md`.

**Các file khác:**
- `sources.md` có thêm bảng nguồn cho 8 thông số Soak.
- `soak.md` ghi tên plan.

**Commit (đã push, working tree sạch):**
- `16a2719`: plan, `soak.md` và `sources.md`;
- `52ce01d`: AI-02 #26, tổng 36 artifact.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Sinh plan, ghi nguồn; không chạy thử | – |
| Bước trước đã commit | 2 | `c33fe00`, working tree sạch | – |
| Nội dung của SV để SV quyết | 2 | Mọi giá trị mặc định là giá trị bạn đã chốt ở `soak.md` §1 | – |
| Workflow giữ nguyên (kịch bản mới) | 2 | `diff` tên phần tử và so từng byte với plan Load | – |
| Mỗi tham số là property có giá trị mặc định đã chốt | 2 | `threads`, `rampup`, `duration`, `think_scale` | – |
| Listener một chế độ xem, ô Filename trống, không dùng `-f` | 2 | Aggregate Graph: view thứ 4, khác cả 3 plan kia | Bộ lọc label phải đặt trong GUI; kiểm ở bước review |
| Lệnh chạy trong plan và trong file thiết kế giống nhau | 2 | So khớp từng ký tự | – |

Gate: passed

### Cần bạn quyết định
Không có quyết định mới.

### Bước tiếp theo
Review plan Soak: chạy các phép kiểm của skill trên bản sao nháp, mỗi lần một backend mới (smoke, mỗi thread một tài khoản, think-time, khóa tài khoản, trạng thái cũ, lệnh chạy hai lần). Riêng với Soak, có thêm:
- kiểm script `monitor-backend.sh` ghi được CSV;
- kiểm `jtl_stats.py --window 60 --resources` đọc được file CSV đó;
- kiểm listener Aggregate Graph: phép kiểm "Report view" mà phiên kia đã thêm vào skill, phải làm trước lần chạy chính thức.

Bạn nhắn "review plan Soak" khi muốn làm tiếp.
```

- **Used in:** `test-plans/23120046_Soak_20261130.jmx`, `soak.md`, `sources.md`; AI-02 #26

---

## Prompt084 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:48 30/11/2026
- **Output received:** 19:49 30/11/2026
- **Feature / step:** Soak – review plan
- **Purpose:** Review plan Soak (đã được phiên khác làm, chỉ đọc trạng thái)
- **Prompt (verbatim):**

```text
dùng skill /performance-testing review plan Soak
```

- **AI output (verbatim):**

````text
Skill
Bash Check the repo and prepare the Soak review scratch folder
Bash Read the Soak review state and decisions
Bash Check the probe .jtl exists and drop my unused scratch folder
**Bước: review plan Soak.** Bước này **đã được làm xong** ở một phiên làm việc khác, lúc 19:36–19:47, và đã commit (`a83c788`, `436fb0e`, `01c76a5`). Phiên đó cũng đã ghi các quyết định review của bạn. Mình không chạy lại các phép kiểm để tránh trùng lặp; lượt này mình không sửa file nào và không commit gì. Mình chỉ xóa một thư mục nháp vừa tạo mà chưa dùng.

### Kết quả review đã có ([soak.md §4](test-plans/design/soak.md))
| Phép kiểm | Kết quả |
| --- | --- |
| Smoke; trạng thái cũ | 0 lỗi; chạy lại không khởi động backend thì test dừng ở `DATABASE NOT FRESH` |
| Mỗi thread một tài khoản | 20 thread dùng 20 tài khoản khác nhau |
| Think-time | Đúng dải; chỉ 9 trên ≈ 49 700 khoảng nghỉ vượt cận trên |
| Khóa tài khoản | `LOCKED (403)` là lỗi đầu tiên trong `.jtl` |
| Lệnh chạy, chạy 2 lần | Lần 1 chạy được, report khớp script; lần 2 báo thư mục chưa trống |
| Cùng workflow; con số | Đạt |
| Assertion | Coi như đã kiểm ở plan Load (quyết định Review 3) |
| **Mức tải** (chạy thử 5 phút, có ghi log tài nguyên) | 0 lỗi. Giữ 270–278 req/s, p95 5–7 ms đến giây ≈ 100, **rồi sụt còn ≈ 163 req/s, p95 ≈ 170 ms** cho tới hết. Script đọc được file CSV tài nguyên |

**Bảng "AI sai gì" có 2 dòng, cả hai đã được bạn chốt:**
- Dòng 1: mức 20 thread lấy từ một khoảng giữ tải chỉ 60 s của Stress, nên không thấy được đợt sụt ở giây ≈ 100. Quyết định Review 1 là giữ 20 thread: Soak sẽ đo mức này trụ được bao lâu và mức còn lại sau khi sụt.
- Dòng 2: cách đọc "req/s ổn định tối đa" khi lần chạy rơi khỏi vùng ổn định. Quyết định Review 2 là báo 3 con số: thời điểm sụt, mức trước khi sụt, và mức giữ được sau khi sụt.

**Còn lại 1 việc:** quyết định Review 4, kiểm listener trong GUI trước lần chạy chính thức. Việc này bạn làm.

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Đọc trạng thái, không chạy trùng, không sửa file | – |
| Bước trước đã commit | 2 | `68855ea`, working tree sạch | – |
| Mọi phép kiểm của skill đã chạy hoặc ghi N/A kèm lý do | 1 | 11/12 dòng đã có kết quả | Dòng "Report view" chờ bạn |
| Đã kiểm khóa tài khoản và trạng thái cũ | 2 | §4.1, lúc 19:37:29 và 19:36:34 | – |
| Mọi phát hiện đều có trong bảng review | 2 | §4.2 dòng 1–2, đã có quyết định của bạn | – |

Gate: passed (tiêu chí 1 điểm chỉ chờ bạn làm phép kiểm "Report view").

### Bước tiếp theo
**1. Kiểm Aggregate Graph trong GUI** (quyết định Review 4). Mở bản sao để không lưu đè plan:
```bash
cd ~/source/software-testing/week05
cp test-plans/23120046_Soak_20261130.jmx /tmp/soak_view.jmx
jmeter -t /tmp/soak_view.jmx
```
- Chọn **Aggregate Graph (Soak report view)** → **Browse…** → chọn `scratch/soak-review/probe.jtl`.
- Gõ `^0[1-7] .*` vào ô **Column label selection** → bấm **Apply filter** → **Display Graph**.
- Đúng là: bảng và biểu đồ chỉ có `01`–`07`, không có `00 setUp`.
- Bạn báo mình kết quả để mình ghi vào §4.1.

**2. Sau đó chạy chính thức Soak** (15 phút). Lệnh nằm ở `soak.md` §1.3. Khác với các lần trước:
- ngay sau khi khởi động backend và trước khi chạy JMeter, mở thêm một terminal để ghi log tài nguyên:
  ```bash
  scripts/monitor-backend.sh evidence/soak/resources.csv
  ```
- chạy xong JMeter thì dừng log bằng Ctrl+C.
````

- **Used in:** not used (review ở prompt 19:35 30/11/2026 của phiên khác)

---

## Prompt085 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:51 30/11/2026
- **Output received:** 19:51 30/11/2026
- **Feature / step:** Soak – report view
- **Purpose:** Hỏi file cần mở để kiểm Aggregate Graph
- **Prompt (verbatim):**

```text
tôi cần mở file nào
```

- **AI output (verbatim):**

````text
Bạn cần mở **2 file**:

**1. Plan, mở trong JMeter GUI**, là bản sao chứ không phải plan thật:
```bash
cd ~/source/software-testing/week05
cp test-plans/23120046_Soak_20261130.jmx /tmp/soak_view.jmx
jmeter -t /tmp/soak_view.jmx
```

**2. File kết quả để nạp vào listener.** Trong GUI, chọn **Aggregate Graph (Soak report view)** → bấm **Browse…** → chọn:
```
/home/hg/source/software-testing/week05/scratch/soak-review/probe.jtl
```
Đây là kết quả của lần chạy thử 5 phút ở bước review, không phải lần chạy chính thức.

**Sau đó:**
- gõ `^0[1-7] .*` vào ô **Column label selection**;
- bấm **Apply filter**, rồi **Display Graph**;
- kiểm tra bảng và biểu đồ chỉ có `01`–`07`, không có `00 setUp`.

Đóng JMeter thì bấm **No**. Vì đang mở bản sao trong `/tmp` nên lỡ bấm Yes cũng không ảnh hưởng plan thật.
````

- **Used in:** not used (hướng dẫn trong chat)

---

## Prompt086 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 19:53 30/11/2026
- **Output received:** 19:53 30/11/2026
- **Feature / step:** Soak – report view
- **Purpose:** Kiểm ảnh Aggregate Graph trên `probe.jtl`; sửa số mẫu của lần đo thử
- **Prompt (verbatim):**

```text
graph đúng chưa
[1 image(s) attached]
```

- **AI output (verbatim):**

````text
Biểu đồ đúng: chỉ có 7 cột `01`–`07`. Bảng phía trên cũng không còn dòng `00 setUp`.

Mình để ý một chỗ lệch: tổng TOTAL trong bảng là 57 984, còn `soak.md` §4.1 ghi lần chạy thử có "58 085 measured samples". Mình kiểm lại bằng script.
Bash Recount the probe samples with and without setUp
Bash Locate the rows to update
Bash Record the report-view check, fix the count, update AI-02, commit and push
Biểu đồ **đúng**, nên plan Soak đã sẵn sàng cho lần chạy chính thức.

| Điểm kiểm | Kết quả |
| --- | --- |
| Mở bản sao `/tmp/soak_view.jmx` | ✅ Plan thật không bị đụng tới |
| Nạp `probe.jtl` | ✅ |
| Bộ lọc `^0[1-7] .*` | ✅ Bảng và biểu đồ chỉ có `01`–`07`, không có `00 setUp` |
| Số liệu khớp script | ✅ TOTAL 57 984 mẫu, 0 % lỗi, p90 / p95 / p99 = 108 / 146 / 198 ms, giống `jtl_stats.py` |

**Một lỗi số liệu, mình đã sửa:** `soak.md` §4.1 (do phiên review trước ghi) nói lần chạy thử có "58 085 mẫu đo". Thực ra đó là số dòng của file `.jtl`, gồm cả 101 mẫu setUp. Số mẫu đo đúng là **57 984**, khớp với bảng trong ảnh của bạn.

Đã ghi kết quả kiểm vào §4.1 và đổi quyết định Review 4 thành "đã xong". Cập nhật cả AI-02 #27. Commit `c37176f` và `5c3f2ab`, đã push, working tree sạch.

**Bước tiếp theo: chạy chính thức Soak (15 phút).** Mình không quay video lần này. Bạn cần 3 terminal, mở thêm terminal thứ 4 cho log tài nguyên:

```bash
# Terminal 1: backend mới
cd ~/source/software-testing/week05/eshop-sut/backend
node server.js > /dev/null 2>&1 &
BPID=$!; echo $BPID

# Terminal 2: htop -p <PID>

# Terminal 4: log tài nguyên, bật trước JMeter
cd ~/source/software-testing/week05
scripts/monitor-backend.sh evidence/soak/resources.csv

# Terminal 3: kiểm thư mục trống rồi chạy
cd ~/source/software-testing/week05
ls -A results/soak reports/soak
jmeter -n -t test-plans/23120046_Soak_20261130.jmx -l results/soak/23120046_Soak_20261130.jtl -e -o reports/soak -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
```

**Khi JMeter chạy xong:**
1. Bấm Ctrl+C ở terminal 4 để dừng log tài nguyên.
2. Đếm số lần đăng nhập bị từ chối:
   ```bash
   grep -c ',03 Login,403,' results/soak/23120046_Soak_20261130.jtl
   ```
3. Tắt backend: `kill $BPID`.

Nên chụp vài ảnh JMeter cạnh `htop`: một ảnh trước giây ≈ 100, khi tải còn ổn định, và một ảnh sau đó. Chạy xong, bạn báo mình để ghi kết quả.
````

- **Used in:** `soak.md` §4.1, §6 (Review 4); AI-02 #27

---

## Prompt087 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:33 30/11/2026
- **Output received:** 20:36 30/11/2026
- **Feature / step:** Soak – chạy chính thức
- **Purpose:** Ghi kết quả lần chạy Soak và ngưỡng chịu tải, dừng logger / backend còn chạy, commit
- **Prompt (verbatim):**

```text
đã chạy xong Soak, ghi kết quả và commit
```

- **AI output (verbatim):**

````text
Bash Inspect Soak run outputs and screenshots
Bash Check the backend folder and the monitor process tree
Bash Stop the monitor and the backend by PID
Bash Compute Soak statistics with resources
Bash Read the resource summary code and the first 5 s windows
Đợt sụt bắt đầu ở cửa sổ **75–80 s**, giống hệt Stress. Mình tính số liệu trước và sau khi sụt, cùng phần tài nguyên chỉ trong thời gian chạy.
Bash Before/after-drop stats and run-only resource figures
Bash Read the Soak judging rows
Bash Confirm the drop rule, sustained level and report cross-check
Kết quả đã rõ. Mình xem 2 ảnh chụp màn hình lúc 19:59:04 và 20:00:30.
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 19-59-04.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 20-00-30.png
Bash Find the RSS dip during the run
Bash Write the Soak official run results and save the screenshots
Bash Fix the cart count, tick the Soak item, commit and push the run
Bash Check the last AI-02 row and totals
Bash Add the AI-02 row for the Soak run, commit and push
**Bước: lần chạy chính thức Soak.** Kết quả đã ghi vào [soak.md §5](test-plans/design/soak.md) và commit. Soak **không đạt**: mức 20 thread chỉ trụ được 75 s, sau đó backend giữ ổn định ở mức thấp hơn đến hết 15 phút.

**Backend và `monitor-backend.sh` vẫn còn chạy sau khi test kết thúc**, nên file CSV tài nguyên bị ghi thêm đến 20:33. Mình đã dừng cả hai theo PID, sau khi kiểm thư mục làm việc của backend.

### Kết quả (từ `.jtl` bằng `jtl_stats.py`; report khớp script, 0 sai lệch)
- **Lần chạy:** 19:57:14–20:12:14, 128 554 mẫu đo, **0 lỗi**, **0 lần 403**. setUp đạt 101/101. Không có phản hồi nào quá 10 s; chậm nhất 415 ms.
- **Cửa sổ ổn định:** không cửa sổ 60 s nào từ cửa sổ 2 đến 15 đạt p95 ≤ 100 ms (p95 216–260 ms). Vì vậy đề xuất kết luận **Soak không đạt**.

| Ngưỡng chịu tải | Giá trị |
| --- | --- |
| Thời điểm sụt | **75 s**, cùng thời điểm với bậc 1 của Stress |
| Trước khi sụt (20–75 s) | **275 req/s**, p95 7 ms |
| Mức giữ được (75–900 s) | **134 req/s, p95 249 ms, 0 lỗi** suốt 13,75 phút, không xấu thêm |
| Bộ nhớ (RSS) | Tối đa **108,6 MB**, tăng **+0,55 MB/phút**. Đứng ở 101–103 MB đến phút 9, rồi lên 108 MB |
| CPU | 28 % trước khi sụt, **13 %** sau khi sụt: backend phải chờ, không phải đang tính toán |

### Ba điểm mình tự phát hiện
1. **Số tài nguyên của script bị sai.** `--resources` gộp toàn bộ 37 phút trong file CSV, nên ra CPU 5,6 % và xu hướng RSS −1,25 MB/phút. Mình đã tính lại theo đúng cách của script, nhưng chỉ lấy các dòng nằm trong thời gian chạy. Những con số trong bảng trên là bản tính lại này (quyết định 2).
2. **Swap gần đầy** (3,94 / 4,00 GiB) trong cả hai ảnh của bạn. Lúc 20:00:37, RSS tụt xuống 64,6 MB rồi tăng lại trong vài giây, có thể do kernel đẩy một phần bộ nhớ ra swap. Mình đã ghi đây là giả thuyết.
3. Mình ghi nhầm số mục giỏ hàng thành ≈ 128 000, rồi sửa lại trước khi commit: đúng là ≈ 18 400, mỗi lần `06 Add to cart` một mục.

**Ảnh:** 2 ảnh của bạn đã thêm vào `evidence/soak/`. Ảnh lúc 19:59:04 cho thấy cả đoạn trước và sau khi sụt trong một khung.

**Commit (đã push, working tree sạch, cổng 3000 trống):** `c4fcc8b` (`[Soak][run]`, gồm cả đánh dấu xong trong PLAN.md) và `55d912e` (AI-02 #28).

### AI tự review
| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Chỉ làm bước hiện tại | 2 | Ghi kết quả chạy; dừng các process còn chạy để chốt file CSV | – |
| Số liệu lấy từ lần chạy thật, không sửa | 2 | Có lệnh; `.jtl` và CSV giữ nguyên | – |
| `.jtl`, report và ảnh chụp chung một commit | 1 | `c4fcc8b` | Thiếu ảnh Aggregate Graph và HTML report (quyết định 3) |
| Đã đếm 403 | 2 | 0 | – |
| Kết luận chỉ là đề xuất | 2 | §5 ghi "(proposed)" | Chờ quyết định 1 |

Gate: passed (tiêu chí 1 điểm chỉ chờ bạn).

### Cần bạn quyết định (`soak.md` §6, dòng Run 1–3)
1. **Kết luận và ngưỡng chịu tải:** Soak không đạt; 275 req/s giữ được 75 s, sau đó 134 req/s ổn định không lỗi; RSS tối đa 108,6 MB, tăng 0,55 MB/phút. **Khuyên đồng ý.**
2. **Số tài nguyên**
   - (a) Thêm tùy chọn `--from` / `--to` vào `jtl_stats.py` để cắt file CSV theo đúng thời gian chạy (sửa skill, commit riêng), rồi tính lại bằng chính script.
   - (b) Giữ bảng hiện tại, tính ngoài script.
   - **Khuyên (a):** con số nằm trong report phải ra được từ script kèm lệnh, và Task 2 cũng sẽ dùng script này.
3. **Ảnh report view:** bạn chụp 2 ảnh.
   - Aggregate Graph với file `.jtl` chính thức: mở bản sao `/tmp/soak_view.jmx`, *Browse…* chọn `results/soak/23120046_Soak_20261130.jtl`, gõ bộ lọc `^0[1-7] .*`, *Apply filter*, *Display Graph*.
   - HTML report:
     ```bash
     xdg-open reports/soak/index.html
     ```

**Bước tiếp theo:** sau quyết định 2(a) và 2 ảnh, phần Task 1 (Load, Stress, Spike, Soak) coi như xong. Tiếp theo là Task 2: phân tích bằng AI với skill `analyzing-performance-results`.
````

- **Used in:** `soak.md` §5, §6; `results/soak/`, `reports/soak/`, `evidence/soak/`; PLAN.md; AI-02 #28

---

## Prompt088 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:38 30/11/2026
- **Output received:** 20:40 30/11/2026
- **Feature / step:** Soak – kết luận
- **Purpose:** SV chốt kết luận; sửa `jtl_stats.py` để `--resources` chỉ tính trong thời gian chạy
- **Prompt (verbatim):**

```text
2 ảnh gần nhất tôi dã chụp màn hình rồi -> kiểm tra lại và bổ sung bằng chứng
đồng ý với đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Find the two newest screenshots and repo state
Bash Search for screenshots taken after the run
Bash Read the script header, main and time handling
Bash Read load_rows and the skill's resources text
Bash Clip resource rows to the run span and recompute
Bash Check skill files and the output line
Bash Document the change in SKILL.md and commit the skill fix
Bây giờ mình cập nhật `soak.md` §5: bảng tài nguyên lấy thẳng từ script kèm lệnh, và ghi 2 quyết định bạn vừa đồng ý.
Bash Replace the resource table and record decisions in soak.md
Bash Fill decision Run 2 and check leftover text
Bash Commit the Soak result update and the AI-02 row
Theo quy ước, mỗi lần sửa skill cần có một dòng AI-02 `#Sn` riêng. Mình thêm dòng đó.
Bash Add the AI-02 skill row, commit and push
Mình đã ghi 2 quyết định và sửa xong script. Riêng **2 ảnh report bạn nói đã chụp thì mình không tìm thấy**.

### Về 2 ảnh
Trong `~/Pictures/Screenshots`, 2 ảnh mới nhất là lúc **19:59:04** và **20:00:30**. Đó là ảnh JMeter cạnh `htop` trong lúc chạy, đã có trong `evidence/soak/` từ commit trước. Mình đã tìm cả `~/Pictures`, `~/Desktop` và `~/Downloads`: không có ảnh nào sau 20:12, lúc lần chạy kết thúc. Có thể lúc chụp ảnh chưa được lưu. Bạn chụp lại giúp:
- **Aggregate Graph:**
  - mở bản sao bằng `jmeter -t /tmp/soak_view.jmx`;
  - **Browse…** chọn `results/soak/23120046_Soak_20261130.jtl`;
  - gõ bộ lọc `^0[1-7] .*` → **Apply filter** → **Display Graph**, rồi chụp màn hình.
- **HTML report:** mở bằng `xdg-open reports/soak/index.html`, rồi chụp màn hình.

Chụp xong, bạn báo mình để thêm vào `evidence/soak/`.

### Đã làm theo quyết định của bạn
1. **Kết luận:** Soak không đạt. Ngưỡng chịu tải: 275 req/s giữ được 75 s, sau đó 134 req/s ổn định không lỗi (p95 249 ms) đến hết 15 phút.
2. **Sửa `jtl_stats.py`** (`da47663`, commit `[skill]` riêng): `--resources` giờ chỉ dùng các dòng log nằm trong thời gian chạy, hoặc trong khoảng `--from` / `--to`, và có thêm cột `rows_outside_run` cho biết số dòng bị loại.
   - Số mới khớp số mình đã tính tay: cả lần chạy CPU 13,8 / 38 %, RSS tối đa 108,6 MB, +0,689 MB/phút.
   - Cửa sổ 2–15: +0,552 MB/phút.
   - `soak.md` §5 giờ dùng số của script, kèm lệnh cho từng khoảng thời gian.

**Commit (đã push, working tree sạch):**
- `da47663`: sửa script và skill;
- `eb7ad0b`: cập nhật `soak.md`;
- `068e614`: AI-02 #28;
- `a403e2c`: AI-02 #S12 cho phần sửa script.

**Bước tiếp theo:** thêm 2 ảnh report khi bạn chụp xong. Sau đó Task 1 hoàn tất và chuyển sang Task 2 với skill `analyzing-performance-results`.
```

- **Used in:** `skills/analyzing-performance-results/scripts/jtl_stats.py`, `SKILL.md`; `soak.md` §5, §6; AI-02 #28, #S12

---

## Prompt089 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:46 30/11/2026
- **Output received:** 20:46 30/11/2026
- **Feature / step:** Soak – bằng chứng
- **Purpose:** Thêm ảnh Aggregate Graph và HTML report của lần chạy Soak
- **Prompt (verbatim):**

```text
đã chụp 2 ảnh report Soak, thêm vào bằng chứng
```

- **AI output (verbatim):**

```text
Bash Find the two new report screenshots
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 20-44-42.png
Read /home/hg/Pictures/Screenshots/Screenshot From 2026-11-30 20-46-08.png
Bash Add the two report screenshots, update records, commit and push
Mình đã kiểm 2 ảnh, cả hai đều đúng, và đã thêm vào `evidence/soak/` (chép nguyên, ảnh gốc vẫn ở `~/Pictures/Screenshots`).

| File | Nội dung | Kiểm |
| --- | --- | --- |
| `aggregate_graph.png` (20:46:08) | Aggregate Graph mở từ bản sao `/tmp/soak_view.jmx`, nạp `.jtl` chính thức | ✅ Chỉ có `01`–`07`, TOTAL 128 554 mẫu, 0 % lỗi, 7 cột. Plan thật không bị đụng tới |
| `html_report_dashboard.png` (20:44:42) | HTML report | ✅ Bộ lọc `^0[1-7] .*`, Total 128 554 mẫu, 0 lỗi, p95 243 ms, khớp script |

Vài percentile trong bảng GUI lệch tối đa 1 ms so với report, ví dụ `03 Login` p99 là 225 trong GUI, 226 trong report. Nguyên nhân là cách tính riêng của listener, giống lần Stress. Mình đã ghi chú trong `soak.md`; khi phân tích sẽ chỉ trích số từ report hoặc script.

Đã cập nhật `soak.md` §5 (dòng ảnh chụp và quyết định Run 3 đã xong) và AI-02 #28. Commit `67ee707` và `596b41f`, đã push, working tree sạch.

**Task 1 đã hoàn tất cả 4 kịch bản:**

| Kịch bản | Kết luận | Con số chính |
| --- | --- | --- |
| Load | Đạt | 50 user, 0 lỗi, p95 trong giới hạn |
| Stress | Không đạt điểm gãy; bão hòa ở 40 thread | ≈ 146 req/s tối đa; ổn định ở 20 thread |
| Spike | Không đạt (không hồi phục trong 180 s) | 0 lỗi; sau đỉnh p95 ≈ 30 ms so với 5 ms trước đỉnh |
| Soak | Không đạt | 275 req/s giữ được 75 s, sau đó 134 req/s ổn định, p95 249 ms; RSS tối đa 108,6 MB, +0,55 MB/phút |

**Bước tiếp theo:** Task 2, phân tích bằng AI với skill `analyzing-performance-results`. Bắt đầu bằng bước tính số liệu: lưu bảng thống kê của từng file `.jtl` vào `analysis/stats/`.
```

- **Used in:** `evidence/soak/aggregate_graph.png`, `html_report_dashboard.png`, `soak.md` §5; AI-02 #28

---

## Prompt090 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:03 30/11/2026
- **Output received:** 21:18 30/11/2026
- **Feature / step:** Task 2 – AI analysis (phiên Claude Code riêng ở `~/hw05-ai-analysis`, ngoài repo)
- **Purpose:** AI tự phân tích 4 file `.jtl` thô + log tài nguyên Soak: thống kê theo label, đọc từng kịch bản, nút thắt, ngưỡng, tối ưu hóa
- **Prompt (verbatim):**

```text
<pasted_content id="4c2a">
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
</pasted_content id="4c2a">
```

- **AI output (verbatim):**

````text
I'll start by reading `CONTEXT.md` and listing what's in this directory.
Bash List directory and read CONTEXT.md
Bash Read hardware spec, package.json, file headers
Bash Read backend source with line numbers
Bash Read the Load test plan
Bash Extract key elements from Load plan
Bash Show JSR223 assertion scripts in Load plan
Bash Data files and thread group config of all plans
Read the context, the backend code and the test plans. Next I'll write a Python script in `output/` that computes the statistics from the raw `.jtl` files.
Bash Quick overview of labels, codes, failures per run
No pandas available, so I'll use the standard library only.
Bash Write and run overview script
Main finding so far: none of the 01–07 samples in any of the four runs failed (no error at all). Now the full statistics script.
Write /home/hg/hw05-ai-analysis/output/analyze.py
Bash Run analysis script and show first part
Bash Show middle part of analysis output
Bash Show last part of analysis output
Bash Locate the regime change in each run
Bash Spike collapse detail, write capacity, RSS detail
Bash Per-second CPU/RSS around soak onset
Bash Fix syntax and rerun resources detail
Bash Soak trend after onset and Load connect stats
Bash Check whether reads wait behind in-flight writes
Write /home/hg/hw05-ai-analysis/output/ai_analysis.md
Checking the numbers in the document against the script output turned up a few inaccuracies (spike bin ranges, tolerance B, the `07` value in T1). Fixing them now.
Edit /home/hg/hw05-ai-analysis/output/ai_analysis.md
Edit /home/hg/hw05-ai-analysis/output/ai_analysis.md
Edit /home/hg/hw05-ai-analysis/output/ai_analysis.md
Edit /home/hg/hw05-ai-analysis/output/ai_analysis.md
Edit /home/hg/hw05-ai-analysis/output/ai_analysis.md
The remaining lint warnings only concern table separator style and don't affect the content. Now I'll print the final document so I can reproduce it verbatim.
Bash Print the final analysis document
Bash Check max Connect time per run
Edit /home/hg/hw05-ai-analysis/output/ai_analysis.md
Written for: whoever reads the homework report (the student and their grader), in English as requested. The full document is saved to `output/ai_analysis.md` and reproduced verbatim below.

# Performance analysis of the EShop backend: Load, Stress, Spike and Soak runs

All figures below were computed from the raw files in this folder (`results/*/*.jtl`, `resources/soak_resources.csv`) by the scripts in `output/`. The scripts use only the Python standard library:

| Script | What it produces |
|---|---|
| `output/analyze.py` | Per-run and per-label statistics, time series, stress steps, spike phases and recovery, soak trend and resources. Its full output is in `output/analysis_results.txt` |
| `output/regime.py`, `output/regime_detail.py` | Where the fast-to-slow change happens in each run, write capacity, latency histograms |
| `output/overlap_check.py` | Whether reads wait behind in-flight writes |
| `output/resources_detail.py`, `output/final_checks.py` | Per-second CPU/RSS around the change, soak trend after it, TCP connects in the Load run |
| `output/overview.py` | First look at labels, codes and failure messages |

Reproduce with `python3 output/analyze.py > output/analysis_results.txt` (and likewise for the other scripts) from the folder root.

---

## 0. Method (applies to every number in this document)

- **Response time** is the `elapsed` column of the `.jtl`: milliseconds from just before the request is sent until the last byte of the response is received. It includes connect time. `Latency` (time to first byte) is equal to `elapsed` within 0.01 ms on average in every run, so the choice does not matter here. `Connect` > 0 occurs in only 0.1–13 % of samples (keep-alive) and is ≤ 7 ms.
- **Rows kept:** labels `01 …` to `07 …`. **Rows dropped:** the 101 setUp rows of each run (`00 setUp check fresh database` × 1 and `00 setUp register` × 100). Nothing else is dropped. In particular no failed rows are dropped, because there are none (see §1).
- **Timestamps:** `timeStamp` is the sample **start** (epoch ms), and the sample end is `timeStamp + elapsed`. Clock times are local time (UTC+7) on 30/11/2026. The Load file is named `…20261129` but its samples run from 02:49:10 to 02:55:00 on 30/11 local time.
- **Percentiles:** nearest-rank method, i.e. the value at rank ⌈p/100 · n⌉ of the ascending list of `elapsed` values, with no interpolation. JMeter's HTML report uses a different estimator, so its values can differ by about 1 ms.
- **Throughput of a whole run** (and of each label in that run) = number of samples ÷ (last sample end − first sample start), taken over that run's 01–07 rows. The same window is used for every label of a run, so the per-label values add up to the total. The windows are: Load 349.964 s, Stress 400.128 s, Spike 269.969 s, Soak 900.069 s.
- **Phases and time bins** select samples by **start** time. Throughput in a window = samples started in the window ÷ window length. Each run's `t0` = start of its first `01` sample (= start of the measured thread group).
- **Write requests:** requests whose handler commits an SQLite write: `01` (UPDATE users), `02` (UPDATE users), `03` (UPDATE users, fire-and-forget) and `07` (INSERT orders).
- **CPU** in `soak_resources.csv` is % of **one** core. RSS is reported in MB (= KiB / 1024).

---

## 1. Statistics per run and per label (whole run)

**Errors:** none. In all four runs every one of the 233,495 measured samples has `success=true`, `responseCode=200` and an empty `failureMessage`, so there are no response codes or failure messages of failed requests to report. By the rule of three, the 95 % upper bound on the true error rate is 3/n: 0.064 % for Load (n = 4,655), 0.0045 % for Stress, 0.0091 % for Spike, 0.0023 % for Soak and 0.0013 % over all runs.

### Load (50 threads, think_scale 1). Window 349.964 s

| Label | Samples | Errors | Error % | Mean (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Throughput (req/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 Forgot password | 689 | 0 | 0.00 | 3.4 | 4 | 5 | 7 | 16 | 1.97 |
| 02 Reset password | 679 | 0 | 0.00 | 3.8 | 5 | 5 | 10 | 15 | 1.94 |
| 03 Login | 672 | 0 | 0.00 | 1.5 | 2 | 2 | 3 | 7 | 1.92 |
| 04 Search products | 665 | 0 | 0.00 | 1.1 | 2 | 2 | 3 | 11 | 1.90 |
| 05 Product detail | 659 | 0 | 0.00 | 1.2 | 2 | 2 | 3 | 5 | 1.88 |
| 06 Add to cart | 652 | 0 | 0.00 | 1.3 | 2 | 2 | 3 | 11 | 1.86 |
| 07 Checkout | 639 | 0 | 0.00 | 4.5 | 5 | 6 | 9 | 34 | 1.83 |
| **Total** | 4,655 | 0 | 0.00 | 2.4 | 4 | 5 | 6 | 34 | 13.30 |

### Stress (staircase 20→100 threads, think_scale 0.02). Window 400.128 s

| Label | Samples | Errors | Error % | Mean (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Throughput (req/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 Forgot password | 9,665 | 0 | 0.00 | 651.7 | 1,426 | 1,497 | 1,764 | 2,420 | 24.15 |
| 02 Reset password | 9,665 | 0 | 0.00 | 533.5 | 1,245 | 1,294 | 1,492 | 2,327 | 24.15 |
| 03 Login | 9,651 | 0 | 0.00 | 191.0 | 589 | 741 | 1,128 | 1,685 | 24.12 |
| 04 Search products | 9,571 | 0 | 0.00 | 45.7 | 67 | 264 | 945 | 2,155 | 23.92 |
| 05 Product detail | 9,567 | 0 | 0.00 | 35.8 | 41 | 119 | 801 | 1,962 | 23.91 |
| 06 Add to cart | 9,566 | 0 | 0.00 | 15.0 | 24 | 59 | 330 | 1,103 | 23.91 |
| 07 Checkout | 9,565 | 0 | 0.00 | 433.9 | 1,086 | 1,269 | 1,397 | 1,483 | 23.90 |
| **Total** | 67,250 | 0 | 0.00 | 273.2 | 1,004 | 1,243 | 1,487 | 2,420 | 168.07 |

### Spike (5 base threads + 95 for 30 s, think_scale 0.02). Window 269.969 s

| Label | Samples | Errors | Error % | Mean (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Throughput (req/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 Forgot password | 4,792 | 0 | 0.00 | 137.0 | 214 | 249 | 1,611 | 2,129 | 17.75 |
| 02 Reset password | 4,731 | 0 | 0.00 | 74.3 | 118 | 138 | 1,168 | 1,435 | 17.52 |
| 03 Login | 4,708 | 0 | 0.00 | 46.1 | 104 | 132 | 370 | 1,333 | 17.44 |
| 04 Search products | 4,705 | 0 | 0.00 | 30.7 | 91 | 116 | 160 | 1,456 | 17.43 |
| 05 Product detail | 4,701 | 0 | 0.00 | 28.9 | 86 | 110 | 164 | 1,313 | 17.41 |
| 06 Add to cart | 4,701 | 0 | 0.00 | 13.5 | 34 | 49 | 117 | 825 | 17.41 |
| 07 Checkout | 4,698 | 0 | 0.00 | 81.9 | 139 | 167 | 1,141 | 1,422 | 17.40 |
| **Total** | 33,036 | 0 | 0.00 | 59.2 | 126 | 180 | 1,127 | 2,129 | 122.37 |

### Soak (20 threads for 900 s, think_scale 0.02). Window 900.069 s

| Label | Samples | Errors | Error % | Mean (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Throughput (req/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 Forgot password | 18,378 | 0 | 0.00 | 164.4 | 284 | 303 | 340 | 415 | 20.42 |
| 02 Reset password | 18,370 | 0 | 0.00 | 98.0 | 177 | 196 | 232 | 292 | 20.41 |
| 03 Login | 18,366 | 0 | 0.00 | 63.6 | 161 | 187 | 226 | 317 | 20.41 |
| 04 Search products | 18,363 | 0 | 0.00 | 30.8 | 123 | 155 | 196 | 278 | 20.40 |
| 05 Product detail | 18,360 | 0 | 0.00 | 22.0 | 81 | 127 | 189 | 272 | 20.40 |
| 06 Add to cart | 18,359 | 0 | 0.00 | 7.3 | 24 | 44 | 87 | 185 | 20.40 |
| 07 Checkout | 18,358 | 0 | 0.00 | 94.9 | 203 | 223 | 255 | 314 | 20.40 |
| **Total** | 128,554 | 0 | 0.00 | 68.7 | 202 | 243 | 295 | 415 | 142.83 |

The per-label counts fall from `01` to `07` only because of each thread's last, unfinished iteration. The total drop equals the thread count: 50 in Load, 100 in Stress, 94 in Spike and 20 in Soak. In Spike, the six threads not counted ended exactly at an iteration boundary.

---

## 2. Reading each run

### Key finding that governs Stress, Spike and Soak: the backend has two states

Every run starts in a **fast state**. There, a write request (`01`/`02`/`07`) takes a median of **4 ms** and reads take 1–2 ms. In the three high-rate runs the backend then switches abruptly into a **slow state**. In the slow state one write commit costs about **14–15 ms** (≈ 3.5× more) even without queueing, and the server can complete only about **82–86 write requests/s**. It never returns to the fast state for the rest of the run.

| Run | First slow second | Active threads then | Work completed before it (since the backend was restarted) |
|---|---|---:|---|
| Stress | t0+76 s (17:36:14) | 20–22 (step 2 had not started yet) | 18,287 requests, 10,455 write requests, 2,601 orders |
| Soak | t0+76 s (19:58:30.6) | 20 | 18,268 requests, 10,441 write requests, 2,598 orders |
| Spike | collapse at t0+83 s (19:13:26), 23 s into the burst | 100 | ≈ 12,000 write requests, ≈ 2,970 orders |
| Load | never | 50 | only 2,679 write requests in the whole run |

How the change was detected (`output/regime.py`): the first second from which the 10-s rolling median of `01`/`02`/`07` elapsed stays ≥ 10 ms. In Spike the burst's own queueing crosses that limit at once, so there the collapse is read from per-second throughput instead (`output/regime_detail.py`): completed writes drop from 413–431/s to 55–90/s at t0+83 s.

Evidence that this is a state change and not ordinary queueing:

- **It appears without any increase in load.** In Stress and Soak it happens at 20 threads during a steady hold, 4 s before Stress step 2 starts. Throughput falls from 271–278 req/s per second to 122–166 req/s per second within one second.
- **It persists at low load.** After the Spike burst, 5 threads (35 writes/s, far below capacity) see write latencies of 15–16 ms at the median: `02` p50 4 → 16 ms, `07` 4 → 16 ms, `01` 4 → 16 ms.
- **Writes are strictly serialized.** In that low-load slow state, `01` latencies cluster at 15, 29, 43 and 57 ms, i.e. at multiples of one ~14 ms commit (`regime_detail.py` histogram), because `01` sometimes waits for 1, 2 or 3 other commits.
- **The server is waiting, not computing.** In Soak, backend CPU drops from 26–30 % to 11–15 % of one core in the same second (19:58:31). CPU per request stays about the same (1.03 ms in the fast state, 0.94 ms in the slow state).
- **Only the write path slows.** `06 Add to cart` (no database) keeps p50 = 1 ms in both states, so the load generator and the HTTP stack did not slow down.
- In Stress the fast state briefly came back for 4 s (t0+85–88 s: write median 4 ms, 361–376 req/s) before settling in the slow state. The trigger therefore looks like an intermittent property of the commit path, not a permanent property of the data.

What causes the change cannot be determined from these files. §3 discusses the candidate causes. The practical consequence: **sustainable capacity is the slow-state capacity**, because every run that does more than about 10k commits ends up in that state.

### 2.1 Load: stable, far from any limit

- **Steady state** (samples started 50–350 s, 50 threads, window 300 s): 4,279 samples, 0 errors, **14.26 req/s**, mean 2.3 ms, p95 5 ms, p99 6 ms, max 16 ms.
- **Offered load = delivered load.** The plan's mean think time per iteration is 4.5+2+3+4.5+4.5+6 = 24.5 s, so 50 threads × 7 requests / (24.5 s + 0.017 s of response time) = 14.28 req/s. The measured 14.26 req/s matches, so the system keeps up with all of it.
- **No drift.** First half (50–200 s) and second half (200–350 s): mean 2.4 vs 2.2 ms, p95 5 vs 5 ms, throughput 14.33 vs 14.19 req/s. Every 25-s bin from 50 s on has p95 4–5 ms. The only outlier is the first `07 Checkout` sample (34 ms, at 0–25 s), which looks like warm-up.
- **Differences between labels** (steady state, mean / p95):

  | Group | Labels | Mean / p95 |
  |---|---|---|
  | Writes | `01` | 3.2 / 4 ms |
  | | `02` | 3.8 / 5 ms |
  | | `07` | 4.4 / 6 ms |
  | Reads and in-memory | `03` | 1.4 / 2 ms |
  | | `04` | 1.1 / 2 ms |
  | | `05` | 1.2 / 2 ms |
  | | `06` | 1.3 / 2 ms |

  The ~2.5–3 ms gap is the cost of one synchronous SQLite commit. `03 Login` also writes, but its UPDATE is sent without waiting for it before the response ([backend/server.js:47-52](../backend/server.js#L47-L52)), so its latency is only the SELECT.
- **The run never left the fast state.** It made 8.1 write requests/s × 350 s = 2,679 writes, about 25 % of the ~10.4k writes after which the other runs switched. At this rate the switch would be expected after roughly 10,450 / 8.1 ≈ 21 min, so a longer Load run would probably show slower (but not saturated) writes. This is an extrapolation, not a measurement.

### 2.2 Stress: saturation at the first step, no break point

Each step's hold window is the 60 s during which all threads of that step run: [80(k−1)+20, 80k) s from t0.

| Step | Threads | Window (s) | Throughput (req/s) | Δ vs previous | Write requests/s | Errors | Mean (ms) | p95 (ms) | p99 (ms) | Max (ms) | Verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 20 | 20–80 | 266.6 | – | 157 (before 76 s) | 0 | 5.2 | 9 | 95 | 236 | Stable in fast state until t0+76 s (20–70 s: 274.8 req/s, p95 7 ms). Then the state change: throughput drops to ~145 req/s |
| 2 | 40 | 100–160 | 143.2 | −46.3 % | 81.9 | 0 | 208.7 | 581 | 657 | 942 | Saturated |
| 3 | 60 | 180–240 | 149.1 | +4.2 % | 85.3 | 0 | 335.0 | 901 | 999 | 1,387 | Saturated |
| 4 | 80 | 260–320 | 150.3 | +0.8 % | 85.6 | 0 | 459.7 | 1,195 | 1,409 | 2,161 | Saturated |
| 5 | 100 | 340–400 | 145.3 | −3.3 % | 84.8 | 0 | 611.3 | 1,499 | 1,766 | 2,420 | Saturated |

p95 per label per step (ms):

| Step | 01 | 02 | 03 | 04 | 05 | 06 | 07 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 (20) | 14 | 9 | 7 | 6 | 7 | 2 | 10 |
| 2 (40) | 676 | 521 | 446 | 406 | 301 | 55 | 536 |
| 3 (60) | 1,044 | 828 | 677 | 578 | 464 | 69 | 835 |
| 4 (80) | 1,353 | 1,147 | 941 | 419 | 66 | 69 | 1,134 |
| 5 (100) | 1,765 | 1,495 | 1,207 | 159 | 41 | 81 | 1,417 |

- **Saturation point:** throughput stops growing from **step 2 (40 threads)**. Steps 2–5 deliver 143–150 req/s (±2.5 %), i.e. ≈ 21 workflows/s and ≈ 82–86 write requests/s, while threads go up 2.5×. Strictly, capacity was already exceeded at 20 threads once the state changed at t0+76 s: 10-s bins at 70–100 s fall from 275 to 148 req/s before step 2 had ramped up.
- **The run is a closed system at constant capacity.** Little's law N = X·(R+Z), with Z = 0.49 s mean think time per iteration, gives 20.1, 39.7, 60.9, 78.0 and 100.9 threads for steps 1–5 (configured: 20/40/60/80/100). Every 20 extra threads add ≈ 0.93 s of queueing per iteration (≈ 20 / 21.5 workflows/s). Mean response time grows linearly (5 → 209 → 335 → 460 → 611 ms), and almost all of the extra time lands in `01`, `02`, `03` and `07`.
- **Break point** (first errors): **not reached**. There were 0 errors up to 100 threads. The largest response time was 2,420 ms, far below the 30 s response timeout and the 5 s connect timeout, so the break point lies beyond 100 threads at think_scale 0.02.
- **Maximum stable load:**
  - Fast state: ≈ 275 req/s at 20 threads with p95 7 ms, but only for the first ~10k commits.
  - Sustainable: **≈ 145–150 req/s (≈ 21 workflows/s, ≈ 85 write commits/s)**. Every step holds this with 0 errors and a p95 that is flat inside the step (e.g. step 5 10-s bins: p95 1,441–1,597 ms). Only latency is traded for threads.
  - With 40+ threads that rate comes with p95 ≥ 0.6 s. To keep latency low, the offered load has to stay below ~150 req/s: at 20 threads (Soak) p95 is ~250 ms. In the slow state the knee is around 21 workflows/s × (0.49 s think + ~0.05 s unqueued response time) ≈ 11 threads.
- **Reads look fast only in the median.** Under saturation `04`/`05` have p50 1–7 ms but p95/p99 up to 578 / 1,340 ms. `output/overlap_check.py` shows why. In step 5, 1,147 of the 1,212 `04` samples started with no `01`/`02`/`07` in flight and had p50 1 ms. The rest, which started while 10–90 writes were in flight, had p50 159–1,251 ms. Reads therefore queue behind writes on the same connection. Threads move in a convoy, so most reads arrive during the gaps between write waves.

### 2.3 Spike: no errors; the queue drains in seconds, but the pre-spike level is not restored

| Phase (sample start) | Threads | Throughput (req/s) | Errors | Mean (ms) | p95 (ms) | p99 (ms) | Max (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pre-burst 10–60 s | 5 | 68.8 | 0 | 2.5 | 5 | 7 | 12 |
| Burst 60–90 s (all) | 100 | 598.3 | 0 | 101.6 | 218 | 1,328 | 2,129 |
| Burst 60–82 s (fast state) | 100 | 742 | 0 | 59–83 per 1-s bin | 129–332 per 1-s bin | – | 592 |
| Burst 83–90 s (slow state) | 100 | 62–163 per 1-s bin (one 405 blip) | 0 | 210–1,294 per 1-s bin | up to 1,901 | – | 2,129 |
| Post-burst 90–120 s | 5 | 59.5 | 0 | 11.9 | 33 | 57 | 1,139 (a request left over from the burst) |
| Post-burst 120–270 s | 5 | 62.1 | 0 | 10.6 | 30 | 47 | 72 |

- **Errors:** 0 before, during and after the burst.
- **During the burst:** for the first 22 s the fast-state backend absorbed **742 req/s (422 write requests/s ≈ 2.4 ms per commit)** with mean ≈ 65 ms. That is mostly queueing on the serialized writes: the burst-window p95 is 1,396 ms for `01` vs 62 ms for `06`. At t0+83 s the backend switched to the slow state, and throughput collapsed to ~70–160 req/s with 1–2 s response times until the burst threads stopped. The 5 base threads suffered equally (base-only mean 102 ms, p95 218 ms during 60–90 s). Because `01` took 1.4–1.7 s at the end, 61 of the 95 burst threads were stopped right after their last `01` (the 01→02 count drop is 61).
- **Recovery with tolerance A**, return to the pre-burst level: every 5-s bin must have mean ≤ 1.2 × the worst pre-burst bin (≤ 3.5 ms), p95 ≤ 1.2 × the worst pre-burst bin (≤ 7.2 ms) and throughput ≥ 0.8 × the lowest pre-burst bin (≥ 54.1 req/s), and must stay that way to the end. **Not reached** within the 180 s observed. All 36 post-burst 5-s bins fail: in the 35 bins from 95 s the mean is 9.2–14.1 ms and p95 25–44 ms, i.e. ≈ 4× the pre-burst mean and 6× its p95; the 90–95 s bin has mean 18.5 ms. Throughput (59–65 req/s) passes the tolerance but is 10 % lower than before, as expected in a closed loop with longer response times.
- **Recovery with tolerance B**, queue drained: every 5-s bin from that point on must stay within ±50 % of the medians of the 30 bins of the 120–270 s plateau (median mean 10.75 ms → limit 16.1 ms; median p95 30 ms → limit 45 ms). **Reached from the 95–100 s bin onwards.** The last burst sample ended at t0+91.15 s, and the per-second mean was back to ~10 ms by t0+93 s (19:13:37), i.e. **≈ 2–4 s after the burst ended**.
- **Interpretation:** the spike leaves no backlog, but it pushed the backend over the ~10–12k commit mark. The post-burst writes cost 15–16 ms instead of 4 ms, and that did not change for the remaining 180 s.

### 2.4 Soak: stable for 15 min at ~134 req/s once in the slow state; bounded CPU; slow memory growth

**Response time and throughput per 60-s bin** (selected):

| Minute | Throughput (req/s) | Mean (ms) | p95 (ms) | Errors |
|---|---:|---:|---:|---:|
| 0–1 | 231.1 (ramp-up 0–20 s, fast state) | 2.9 | 7 | 0 |
| 1–2 | 172.1 (state change at 76 s) | 46.7 | 216 | 0 |
| 2–15 (13 bins) | 131.2–137.6 | 75.3–82.8 | 234–260 | 0 |

- **Maximum stable request rate:** **133.8 req/s (19.1 workflows/s, 76.5 write requests/s)** from minute 2 to the end. Over minutes 2–15 the trends are flat:
  - mean: slope +0.034 ms/min (R² 0.005)
  - p95: slope +0.40 ms/min (R² 0.05)
  - throughput: slope −0.03 req/s per min (R² 0.006)

  0 errors in 128,554 samples. Twenty threads already exceed slow-state capacity (their demand in the fast state was 275 req/s), so 133.8 req/s is the ceiling at this concurrency, not a load-generator limit. The fast-state rate of 275 req/s held only for the first ~76 s.
- **Per-label p95 in the slow state** (620–900 s), in ms:

  | 01 | 02 | 03 | 04 | 05 | 06 | 07 |
  |---:|---:|---:|---:|---:|---:|---:|
  | 306 | 203 | 190 | 161 | 131 | 47 | 227 |
- **CPU, % of one core** (backend process, 899 one-second samples during the run):
  - whole run: mean 13.8 %, p50 13 %, p95 27 %, max 38 %
  - fast state (19:57:35–19:58:30): 28.4 %
  - slow state (19:59:30–20:12:14): 12.6 %
  - idle before and after the run: ~0 %

  The process never used more than 0.38 of a core, so it is **not CPU-bound**. CPU per request = 13.6 % / 142.8 req/s ≈ 0.95 ms.
- **Memory (RSS):**

  | Point in time | RSS |
  |---|---|
  | Before the run | 57.8 → 63.3 MB |
  | Warm-up, within the first ~25 s of load | 63.8 → 98–100 MB |
  | Until ~20:06 | flat at 101–103 MB |
  | From ~20:06 to the end | rising to **108.6 MB peak** (108.0 MB at the end) |
  | 20:12:18–19, 4–5 s after the load stopped | drops to 66.7 MB |

  - **Memory ceiling:** 108.6 MB RSS = 0.73 % of the machine's RAM. VSZ max 1,332 MB.
  - **Trend:** linear fit of RSS over 20 s–end: **+0.54 MB/min** (R² 0.37). By window: 20–320 s −0.08 MB/min, 320–620 s +0.39 MB/min, 620–900 s **+0.58 MB/min** (R² 0.82).
  - **Retained after the run:** 66.7 − 63.3 = **+3.4 MB ≈ 0.23 MB/min** over the 15-min run.
  - The rising RSS is mostly garbage that is freed after the load stops. The +3.4 MB that stays matches the never-emptied in-memory carts: 18,359 `06 Add to cart` items × ≈ 190 bytes ([backend/server.js:14](../backend/server.js#L14), [backend/server.js:290-295](../backend/server.js#L290-L295)). At this rate memory is no risk within hours, but it grows without bound.
- **Changes over time:** (1) warm-up memory growth in the first 25 s; (2) the fast-to-slow state change at 76 s, after which throughput falls 42 %, mean response time rises from 2.9 to ~80 ms and CPU falls by half; (3) a slow RSS rise in the last ~6 min. Nothing else drifts.

---

## 3. Bottleneck: where the time goes and why

### 3.1 Serialized, synchronous SQLite write commits on a single connection (main bottleneck)

**Where the time goes:**

| Run and window | Response time per workflow iteration | Share in the labels that commit or wait behind commits (`01`, `02`, `03`, `07`) |
|---|---|---|
| Soak, whole run | 481 ms | 420 ms = 87 % |
| Stress step 5 | 4,173 ms | 4,052 ms = 97 % |
| Load (no queueing) | – | write labels are 3.2–4.4 ms vs 1.1–1.5 ms for the others |

The extra ≈ 3 ms on write labels is the commit itself.

**Why (code):**

- One connection for the whole process: `new sqlite3.Database(dbPath)` at [backend/database.js:5](../backend/database.js#L5), exported at [backend/database.js:119](../backend/database.js#L119) and used by every handler. All statements run one at a time on that connection.
- No `PRAGMA` anywhere in [backend/database.js](../backend/database.js) or [backend/server.js](../backend/server.js). SQLite therefore runs with its compiled defaults: rollback journal (`journal_mode=DELETE`) and `synchronous=FULL`. Each auto-committed write creates a `-journal` file, fsyncs it, writes the database, fsyncs again and deletes the journal. I could not check offline whether the bundled `sqlite3` 6.x build changes these defaults, because `node_modules` is not in this folder.
- One workflow iteration makes **4 write transactions**:
  - `01`: UPDATE reset_token at [backend/server.js:73-83](../backend/server.js#L73-L83), after a SELECT at [backend/server.js:70](../backend/server.js#L70)
  - `02`: UPDATE password at [backend/server.js:89-97](../backend/server.js#L89-L97)
  - `03`: UPDATE login_attempts at [backend/server.js:47-50](../backend/server.js#L47-L50). This one runs on **every** successful login, even when nothing changes
  - `07`: INSERT order at [backend/server.js:301-308](../backend/server.js#L301-L308)

**Why (results):**

- **Constant write capacity.** At saturation the write-request rate is 81.9–85.6/s regardless of 40, 60, 80 or 100 threads (Stress) and 76.5/s at 20 threads (Soak). That is a fixed ≈ 11.7–13 ms of commit service time per write.
- **Serialization fingerprint.** `01` latencies cluster at multiples of ~14 ms at low load (Spike post-burst).
- **Low CPU.** 12.6 % of one core while saturated, so the time is spent waiting for I/O (fsync), not executing JavaScript or SQL.
- **Reads queue behind writes.** A `04` that starts while ≥ 10 writes are in flight has p50 145 ms (Soak) to 1,251 ms (Stress step 5), vs 1 ms when no write is in flight (§2.2).
- **Why `01` is the slowest label everywhere.** It has no think time in front of it, so it is sent the moment `07` finishes, straight into the write convoy (median 96 writes in flight when it starts in step 5). It also passes through the serialized connection **twice** (SELECT, then UPDATE).

### 3.2 The state change: per-commit cost ×3.5 after ~10–12k commits

As shown in §2, the per-commit cost rises from ~4 ms (fast state; the Spike burst even sustained 422 commits/s, i.e. ≤ 2.4 ms each) to ~14–15 ms, which halves capacity from ≥ 742 req/s to ~150 req/s. What the data establishes:

- it starts after ≈ 10.4k write requests (Stress, Soak) to ≈ 12.0k (Spike) since the backend restart;
- it does not depend on concurrency (it starts at 20 threads);
- it does not reverse at low load (Spike: 180 s at 5 threads);
- it affects only the commit path;
- it is reset between runs. Each run, started after a backend restart that re-seeds the database ([backend/database.js:15-20](../backend/database.js#L15-L20)), begins in the fast state.

The data cannot separate the possible causes. A cause inside SQLite seems unlikely: at ~2,600 orders the `orders` B-tree is ≈ 70 pages (~280 KB) and `users` has 102 rows, all well inside SQLite's default 2 MB page cache, and no query in the workflow scans `orders`. The most plausible location is **below SQLite, in the fsync path**: filesystem journal or SSD write-cache behaviour after many thousand small synchronous commits (each commit also creates and deletes a journal file). The 4-s return to the fast state in Stress (t0+85–88 s) fits an external, intermittent cause. **Confidence: low for the cause; high that it sits on the synchronous-commit path**, because only write labels slow down and CPU falls.

### 3.3 Minor or non-bottlenecks (checked, not limiting now)

- **Full-table scans on `users.email`** ([backend/server.js:35](../backend/server.js#L35), [backend/server.js:70](../backend/server.js#L70), [backend/server.js:90](../backend/server.js#L90); there is no index in [backend/database.js:50-61](../backend/database.js#L50-L61)). Only 102 rows, and the reads cost 1–2 ms with no queue in front of them (Load).
- **`LIKE '%…%'` search with string concatenation** ([backend/server.js:144](../backend/server.js#L144)). Only 5 products, p50 1 ms. It is a SQL-injection hole, not a performance problem at this size.
- **JWT sign/verify** ([backend/server.js:51](../backend/server.js#L51), [backend/server.js:105](../backend/server.js#L105)) and the in-memory cart: `06` has p50 1 ms in every run. Its tail (p99 up to 401 ms in Stress step 5) appears only under saturation and is small compared with the writes. Its cause (event-loop bursts when a convoy of database callbacks completes, or the load generator sharing the machine) cannot be resolved from these files.
- **Memory:** the `userCarts` growth (§2.4) is a slow leak, not a latency bottleneck.
- **Measurement caveat:** JMeter ran on the same machine. The backend used ≤ 0.38 of one of 12 logical CPUs, and the slowdowns are specific to some labels, so the load generator is unlikely to have distorted the findings.

---

## 4. Proposed thresholds (this system, this machine, current code)

Percentiles are nearest-rank, computed per label over the stated window, on `elapsed`.

| # | Threshold | Value | Reason | Based on |
|---|---|---|---|---|
| T1 | p95 at expected load (≈ 14 req/s, 50 users, think_scale 1) | `01` ≤ 50 ms, `02` ≤ 35 ms, `07` ≤ 35 ms, `03`/`04`/`05` ≤ 20 ms, `06` ≤ 5 ms | Measured fast-state p95 is 4–6 ms (writes) and 2 ms (others). A run longer than ~21 min would enter the slow state, so the limits follow the slow-state p95 at low concurrency (5 threads, 62 req/s): `01` 48, `02` 30, `07` 30, `03` 18, `04`/`05` 15, `06` 1 ms. They pass in both states but catch real regressions (e.g. any added commit or lock wait) | Load steady state; Spike 120–270 s |
| T2 | p95 at sustained near-capacity load (20 threads, think_scale 0.02, ~134 req/s, 15 min) | `01` ≤ 350, `02` ≤ 230, `03` ≤ 225, `04` ≤ 185, `05` ≤ 160, `06` ≤ 60, `07` ≤ 260 ms | ≈ 1.1 × the worst 60-s-bin p95 per label over minutes 2–15 (318 / 209 / 205 / 167 / 146 / 51 / 234 ms) | Soak |
| T3 | Error rate | 0 % assertion failures in Load and Soak; < 0.1 % in Stress/Spike | 0 failures in 233,495 samples across all runs. The 95 % upper bound is 0.064 % even for the smallest run (Load) | All runs |
| T4 | Throughput at expected load | ≥ 14 req/s at 50 users (= offered load, no backlog) | The system delivered 14.26 of 14.28 req/s offered | Load |
| T5 | Sustainable capacity | ≥ 140 req/s (≈ 20 workflows/s) at 40–100 threads with 0 errors; plan production at ≤ 120 req/s (≈ 80 % of the 150 req/s ceiling) | Steps 2–5 delivered 143–150 req/s flat; the Soak plateau was 131–138 req/s | Stress, Soak |
| T6 | Latency at maximum stress | p95 ≤ 2.0 s overall and max < 5 s at 100 threads | Step 5: p95 1,499 ms, `01` p95 1,765 ms, max 2,420 ms; well under the 30 s timeout | Stress step 5 |
| T7 | Spike | 0 errors; burst-window p95 ≤ 250 ms overall (`01` ≤ 1.5 s); back to the post-burst plateau (p95 ≤ 50 ms) within 10 s of burst end | Measured: p95 218 ms, `01` 1,396 ms; queue drained in ≈ 2–4 s | Spike |
| T8 | Backend resources over 15 min at 20 threads | RSS ≤ 128 MB; retained growth ≤ 0.5 MB/min; CPU p95 ≤ 50 % of one core | Measured: peak 108.6 MB, +0.23 MB/min retained (+0.58 MB/min RSS at the end), CPU p95 27 %, max 38 % | Soak resources |

If the optimizations in §5 are applied, T1/T2/T5 should be re-baselined from a new run. They describe the current code.

---

## 5. Proposed optimizations

Ordered by expected impact. "Confidence" covers both whether the change is correct and whether the predicted effect will happen.

### O1. Enable WAL with `synchronous=NORMAL` (and a busy timeout)

- **Change:** in [backend/database.js:14](../backend/database.js#L14), as the first statements inside `db.serialize(() => { … })`, before the `DROP TABLE`s at line 15:
  ```js
  db.run('PRAGMA journal_mode = WAL');
  db.run('PRAGMA synchronous = NORMAL');
  db.run('PRAGMA busy_timeout = 5000');
  ```
- **Expected effect:**
  - Commits no longer fsync, and no journal file is created or deleted per transaction. Pages are appended to the `-wal` file, and fsync happens only at checkpoints (by default every ~1000 WAL pages).
  - Per-commit cost should fall from 4 ms (fast) / 14–15 ms (slow) to below 1 ms.
  - Affected labels: `01`, `02`, `07` directly; `03`, `04`, `05` (and the `06` tail) indirectly, because they stop queueing behind fsyncs.
  - The write ceiling of ~85 commits/s should rise until CPU becomes the limit. CPU per request is ≈ 0.95–1.03 ms, so a single core would allow very roughly 700–1,000 req/s (an estimate, not measured).
  - Since the state change of §3.2 is tied to synchronous commits, it should disappear or matter far less.
- **Evidence:**
  - Write capacity is constant at 82–86/s under 40–100 threads while CPU is 12.6 %.
  - Write labels are the slowest in every run.
  - No `PRAGMA` exists in the code.
  - The fast/slow difference is entirely in the commit path.
- **Confidence:** high that it helps a lot. Medium on the size of the gain, since the fsync cost was inferred, not measured.
- **Trade-off:** with `synchronous=NORMAL`, a power loss can lose the last few commits (no corruption), which is acceptable for this test system.

### O2. Remove one commit per workflow: skip the no-op UPDATE on successful login

- **Change:** at [backend/server.js:46-50](../backend/server.js#L46-L50), run the reset only when needed:
  ```js
  if (user.login_attempts !== 0 || user.locked_until) db.run("UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id = ?", [user.id]);
  ```
- **Expected effect:** write transactions per workflow drop from 4 to 3. In the commit-bound state, capacity is about 85 commits/s ÷ 3 ≈ 28 workflows/s ≈ 200 req/s, instead of 21 workflows/s ≈ 150 req/s (**≈ +33 %**). Queueing on `01`, `02`, `07` and `03` falls accordingly (Stress steps 2–5, Soak). It also delays reaching the ~10k-commit state change by about 33 %.
- **Evidence:** `03`'s UPDATE runs on every iteration (24 iterations/s in Stress); the test accounts never fail a login, so every one of these updates is a no-op. Capacity scales with commits per iteration (§3.1).
- **Confidence:** high. Same behaviour for users; the arithmetic follows directly from the measured commit rate.

### O3. Make `forgot-password` a single statement

- **Change:** at [backend/server.js:70-84](../backend/server.js#L70-L84), replace the SELECT followed by UPDATE with `db.run("UPDATE users SET reset_token = ? WHERE email = ?", [resetToken, email], function (err) { if (this.changes === 0) return res.status(404)…; res.json(…) })`.
- **Expected effect:** `01` passes through the serialized connection once instead of twice. Under saturation it should look like `02` (Stress step 5 p50 1,271 vs 1,459 ms; Soak p95 ≈ 200 vs 306 ms). Total throughput changes little, because the SELECT is cheap; the gain is in `01`'s latency.
- **Evidence:** `01` is consistently slower than `02`, although both do one UPDATE on the same table. Soak p50 is 226 vs 117 ms; Spike post-burst shows clusters at +14 ms steps.
- **Confidence:** medium-high on the direction; medium on the size, which depends on whether O1 is also applied.

### O4. Connection handling: a separate read connection only together with WAL; no general "pool"

- **Change:** after O1, open a second `sqlite3.Database(dbPath, sqlite3.OPEN_READONLY)` in [backend/database.js](../backend/database.js) and use it for the pure reads: [backend/server.js:35](../backend/server.js#L35), [:145](../backend/server.js#L145), [:160](../backend/server.js#L160) (and [:70](../backend/server.js#L70) if O3 is not applied). Keep one write connection.
- **Expected effect:** in WAL mode, readers do not wait for the writer, so the p95/p99 of `03`, `04` and `05` (e.g. Stress step 5 `04` p99 1,340 ms, Soak `04` p95 161 ms) should approach their unqueued 1–2 ms.
- **Evidence:** reads started with no writes in flight have p50 1 ms; with ≥ 10 in flight, p50 145–1,251 ms (§2.2, `overlap_check.py`).
- **Confidence:** medium.
- **Not recommended:** a general connection pool, or extra Node processes, **without** WAL. SQLite allows one writer, and in rollback mode readers and writers block each other. With no `busy_timeout` set, a second connection would get `SQLITE_BUSY`, which turns today's latency into HTTP 500 errors. More connections cannot add write capacity under any journal mode.

### O5. Stop the cart memory growth

- **Change:** clear the cart after a successful checkout (`delete userCarts[userId];` inside the success branch at [backend/server.js:306](../backend/server.js#L306)), and/or cap the items per cart at [backend/server.js:290-295](../backend/server.js#L290-L295).
- **Expected effect:** the +3.4 MB retained per 18k add-to-cart calls (≈ 0.23 MB/min in Soak) goes to ≈ 0. Peak RSS falls slightly. No latency effect expected (`06` p50 is already 1 ms).
- **Evidence:** RSS after the soak is 3.4 MB above the level before it. The only state that accumulates per request in the process is `userCarts` ([backend/server.js:14](../backend/server.js#L14)), and checkout never empties it ([backend/server.js:297-309](../backend/server.js#L297-L309)).
- **Confidence:** high that the growth stops; low importance at the tested durations.

### O6. Index `users(email)`

- **Change:** after the `CREATE TABLE users` at [backend/database.js:61](../backend/database.js#L61), add `db.run('CREATE INDEX idx_users_email ON users(email)')`. A `UNIQUE` index would also block duplicate registrations, which changes behaviour.
- **Expected effect:** negligible on today's numbers. `users` has 102 rows; `03`/`04`/`05` already take 1–2 ms when not queued; the email scan inside `02`'s UPDATE ([backend/server.js:90](../backend/server.js#L90)) is microseconds next to a 4–15 ms commit. It matters only if the user table grows to thousands of rows.
- **Evidence:** the email lookups at [backend/server.js:35](../backend/server.js#L35), [:70](../backend/server.js#L70) and [:90](../backend/server.js#L90) have no index.
- **Confidence:** high that it is correct and harmless; **low that it changes any measured label**. An index on `orders(user_id)` would serve only `/api/orders/my-orders` ([backend/server.js:313](../backend/server.js#L313)), which the workflow does not call, so no effect is expected on these tests.

### O7. Parameterize the search query (security fix, performance-neutral)

- **Change:** at [backend/server.js:144-145](../backend/server.js#L144-L145), use `db.all("SELECT * FROM products WHERE name LIKE ?", ['%' + searchQuery + '%'], …)`.
- **Expected effect:** no measurable change on `04` (5 rows, p50 1 ms). A leading-wildcard `LIKE` cannot use a B-tree index either way, so FTS5 is the option if the catalogue grows. This closes a SQL-injection hole.
- **Confidence:** high on correctness; no performance gain claimed.

### Considered and rejected

- **Larger `UV_THREADPOOL_SIZE`:** the single connection serializes statements, so more threadpool threads would only wait longer on the same lock.
- **Caching product search/detail:** reads are not the bottleneck (p50 1–2 ms); their tail comes from waiting behind writes, which O1/O4 address.
- **Node clustering:** more processes means more SQLite connections competing for the single write lock (see O4).

### Follow-up measurement to confirm §3.2 and O1

Repeat the Soak with OS disk statistics recorded once per second (e.g. `iostat -x 1`, `pidstat -d 1`): once as is, and once with O1. If the state change at ~10k commits goes away with WAL, and fsync latency rises at that point without WAL, the cause is confirmed to be in the fsync path.
````

- **Used in:** `analysis/ai_analysis.md` §2 (nguyên văn), `analysis/ai_session/` (prompt, context, script của AI)

---

## Prompt091 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:34 30/11/2026
- **Output received:** 21:34 30/11/2026
- **Feature / step:** Task 2 – AI analysis (phiên riêng ở `~/hw05-ai-analysis`)
- **Purpose:** SV yêu cầu lưu kết quả phân tích vào một file md; AI trả lời file `output/ai_analysis.md` đã có, không tạo file mới
- **Prompt (verbatim):**

```text
lưu kết quả này vào 1 file md
```

- **AI output (verbatim):**

```text
Bash Confirm the analysis markdown file exists and is current
Kết quả này đã có sẵn trong file Markdown [output/ai_analysis.md](output/ai_analysis.md), nên tôi không tạo file mới. File dài 382 dòng (38 KB) và giống hệt nguyên văn tài liệu ở câu trả lời trước, kể cả các chỉnh sửa cuối cùng.

Các script đã dùng để tính số liệu cũng nằm trong `output/`:
- `analyze.py`: script chính, toàn bộ đầu ra của nó được lưu ở `analysis_results.txt`.
- `regime.py`, `regime_detail.py`, `overlap_check.py`, `resources_detail.py`, `final_checks.py`, `overview.py`: các phân tích bổ sung.

Nếu bạn muốn một bản thứ hai ở chỗ khác hoặc tên khác, ví dụ ở thư mục gốc, hãy cho tôi biết đường dẫn.
```

- **Used in:** không tạo file mới; ghi ở `analysis/ai_analysis.md` §1

---

## Prompt092 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:35 30/11/2026
- **Output received:** 21:35 30/11/2026
- **Feature / step:** Task 2 – AI analysis (phiên riêng ở `~/hw05-ai-analysis`)
- **Purpose:** SV yêu cầu lưu nguyên văn 2 prompt đầu tiên và output vào một file md riêng
- **Prompt (verbatim):**

```text
lưu 2 prompt đầu tiên, nguyên văn cả message và output vào 1 file md riêng
```

- **AI output (verbatim):**

```text
Write /tmp/claude-1000/-home-hg-hw05-ai-analysis/e8ea9f3f-463b-4e23-b8b2-f075037fc2a0/scratchpad/part1.md
Write /tmp/claude-1000/-home-hg-hw05-ai-analysis/e8ea9f3f-463b-4e23-b8b2-f075037fc2a0/scratchpad/part2.md
Bash Assemble the prompt log markdown file
Tôi đã lưu vào [output/prompt_log.md](output/prompt_log.md) (442 dòng). File gồm bốn phần theo thứ tự:

1. **Prompt 1:** nguyên văn prompt phân tích bằng tiếng Việt mà bạn dán vào, đặt trong khối code để các tiêu đề và đường kẻ `---` bên trong không lẫn vào cấu trúc file.
2. **Output 1:** câu trả lời cuối cùng của tôi, gồm dòng "Written for: …" và toàn bộ tài liệu phân tích. Phần tài liệu được ghép trực tiếp từ `output/ai_analysis.md`, nên giống từng ký tự với bản đã in ra.
3. **Prompt 2:** "lưu kết quả này vào 1 file md".
4. **Output 2:** câu trả lời của tôi cho prompt đó.

File không có các lệnh tool tôi đã chạy và các ghi chú tiến độ ngắn giữa chừng ở phiên đầu. Nếu bạn cần cả phần đó thì nói tôi biết.
```

- **Used in:** `analysis/ai_session/session_prompt_log.md` (bản chép `output/prompt_log.md` của phiên đó); `analysis/ai_analysis.md` §1

---

## Prompt093 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:47 30/11/2026
- **Output received:** 20:47 30/11/2026 (UNFINISHED – run the skill again after this turn to complete)
- **Feature / step:** Task 2 – Statistics (skill analyzing-performance-results)
- **Purpose:** Tính số liệu Task 2 từ 4 file `.jtl` bằng `jtl_stats.py` (lượt bị dừng giữa chừng, tiếp tục ở Prompt094)
- **Prompt (verbatim):**

```text
dùng skill /analyzing-performance-results tính số liệu Task 2
```

- **AI output (verbatim):**

```text
Skill
I'll start by locating Task 2 and the project's performance-test files.
Bash List workspace and find instruction files
Bash Read week05 instructions and layout
Bash Read Task 2 in brief and plan
Task 2's statistics step: I'll gather the result files, the label filter and the step/phase timings from the design files.
Bash List results, analysis, design files, git state
Bash Read analysis stubs, script help, labels
Now the stress step times, spike phases and soak results already recorded in the design files.
Bash List headings of design files
Bash Read stress profile, judging and official run
Bash Read spike profile and official run
Bash Read soak and load criteria and official runs
Bash Run stats script on Load and Spike
No response requested.
```

- **Used in:** `analysis/stats/{load,stress,spike,soak}.md` (commit a2afe81); AI-02 Artifact #29

---

## Prompt094 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:47 30/11/2026
- **Output received:** 20:50 30/11/2026
- **Feature / step:** Task 2 – Statistics (skill analyzing-performance-results)
- **Purpose:** Tiếp tục tính số liệu: chạy script, đối chiếu `statistics.json` của 4 HTML report, ghi file, commit, AI-02
- **Prompt (verbatim):**

```text
tiêp tục
```

- **AI output (verbatim):**

```text
Continuing with the statistics step: I'll run the script on the four `.jtl` files.
Bash Compute Load statistics with and without setUp filter
Load matches the earlier result. Next I'll check what the window and resource output looks like before building the files.
Bash Preview soak window and resources output
Next I'll check the script values against each HTML report's `statistics.json` before writing the files.
Bash Inspect JSON output format and report keys
Output is as expected. I'll put a small generator script in the repo so each statistics file can be reproduced with exact commands, then write one file per scenario under `analysis/stats/`.
Write /home/hg/source/software-testing/week05/scripts/make-task2-stats.sh
Bash Compare script values with each HTML report
Fixing a quoting bug before running: the regex was being passed with literal quote characters.
Bash Fix quoting and generate the four statistics files
All four reports match the script (8 rows each, 0 differences in samples, errors, avg, min, max, median, p90/p95/p99 and throughput). Now I'll write the four statistics files.
Bash Generate the four statistics files
Generated. Now cross-checking every scenario's Total and per-label figures against the HTML reports' `statistics.json`.
Bash Compare script values with each HTML report
Bash Inspect JSON shape of script output
Bash Compare script values with each HTML report
All 32 rows (8 per scenario, Total included) match the HTML reports. Now pulling the key figures per section for the summary.
Bash Extract Total rows and resource lines per section
The Load file came out with an empty "Without the label filter" section and a repeated window heading. Fixing both:
Bash Fix generator and regenerate statistics files
The generated files contain headings I didn't write, so the script must have changed on disk since my last edit. Reading its current content.
Bash Show current generator script and file times
The generator is my version, but `load.md` has the latest timestamp even though my script writes it first. Something else seems to be writing to `analysis/stats/`. Checking the file contents.
Bash Inspect stats files and look for other writers
Now I'll cross-check the per-step and per-period Totals against the values already recorded in the design files.
Bash Extract Total rows per section for cross-check
Mình dừng lại, chưa commit gì, vì có **hai phiên Claude cùng ghi vào `analysis/stats/`**.

**Chuyện gì đang xảy ra:** `ps` cho thấy một tiến trình Claude khác được resume với đúng session id của phiên này (`c1c8d611…`). Tiến trình đó đang chạy `gen.py` trong scratchpad và gọi `jtl_stats.py` (lúc mình kiểm tra là Stress, bậc 240–320 s). Nó đã ghi đè lên 4 file `analysis/stats/{load,stress,spike,soak}.md` mà script của mình vừa sinh ra, và có thể sẽ còn ghi tiếp. Nếu cả hai phiên cùng làm tiếp và cùng commit thì lịch sử commit sẽ bị trộn lẫn.

**Kết quả của phiên này, phòng khi bạn chọn giữ nó:**
- Script sinh số liệu: [scripts/make-task2-stats.sh](scripts/make-task2-stats.sh), chưa commit. Mỗi kịch bản một file, mỗi mục có lệnh chính xác, bộ lọc `--exclude '^00 '`:
  - **Load:** cả lượt chạy, theo cửa sổ 30 s.
  - **Stress:** theo cửa sổ 5 s, mỗi bậc tính cả bậc 80 s và riêng phần hold 60 s.
  - **Spike:** trước đợt tăng vọt, trong đợt tăng vọt, sau đợt tăng vọt, và 180–270 s.
  - **Soak:** theo cửa sổ 60 s và 5 s, các khoảng 20–75 / 75–900 / 60–900 s, kèm `resources.csv`.
  - Kịch bản nào cũng có thêm một mục **không lọc**, dùng để nhận ra số AI đếm cả dòng setUp.
- **Đã kiểm với HTML report** (`reports/*/statistics.json`): khớp cả 32 dòng (4 kịch bản × 7 label + Total), **0 chênh lệch** ở samples, errors, min, median, p90, p95, p99, max, avg và throughput.
- Số chính ra từ `.jtl` (p95 và lỗi tính trên Total; throughput tính trong đúng khoảng thời gian ghi kèm):

| Kịch bản | Số liệu |
| --- | --- |
| Load | 4 655 samples, 0 lỗi, p95 Total 5 ms, 13.30 req/s |
| Stress | Phần hold của bậc 1→5: 266.1 → 143.5 → 146.5 → 147.0 → 145.1 req/s; p95 9 → 581 → 901 → 1 195 → 1 499 ms; 0 lỗi ở mọi bậc |
| Spike | Trước đợt tăng vọt: p95 5 ms, 68.8 req/s. Trong đợt: p95 218 ms, 576.2 req/s. Sau đợt: p95 30 ms, 61.7 req/s. 0 lỗi |
| Soak | Trước điểm sụt (20–75 s): 275.2 req/s, p95 7 ms. Sau điểm sụt (75–900 s): 134.0 req/s, p95 249 ms. 0 lỗi / 128 554 samples |

Các số này trùng với những gì đã ghi trong `stress.md`, `spike.md` và `soak.md` (§5).

Phiên kia đã ghi được header chi tiết hơn: có ghi chú về `statistic_window` và kết quả đối chiếu với report.

**Bạn cần quyết định:**
- **Giữ phiên kia (mình khuyên chọn cách này):** nó đang chạy và có header đầy đủ hơn. Mình sẽ xóa [scripts/make-task2-stats.sh](scripts/make-task2-stats.sh) (chưa commit) và không đụng vào `analysis/stats/` nữa.
- **Giữ phiên này:** bạn dừng phiên kia, rồi mình chạy lại script để sinh lại 4 file, sau đó làm commit `[T2][analysis]` và dòng AI-02.

Bước tiếp theo, sau khi chốt phiên: commit phần số liệu, rồi soạn prompt cho bước AI phân tích. Bước này đưa các file `.jtl` thô cho AI, không đưa các file thống kê này.
Every step, period and soak figure matches what stress.md, spike.md and soak.md already recorded. Next: the commit, then the AI-02 row. First I'll check the AI-02 table format.
Bash Inspect AI-02 section 3 format
Bash List AI-02 artifact rows and prompt numbers
The new AI-02 row will be Artifact #29. Committing the statistics first, then adding the row.
Bash Commit and push the statistics files
Bash Add AI-02 row, commit and push
Now the self-review: I'll read the rubric files.
Bash Read shared and skill review rubrics
Bash Check empty and partial windows, git status
An untracked `scripts/make-task2-stats.sh` showed up that I didn't create. I'll look at it before going further.
Bash Inspect untracked stats script
Tôi đã tính xong số liệu Task 2 cho cả 4 lần chạy chính thức (Load, Stress, Spike, Soak). Số khớp đúng HTML report của JMeter, và đã commit, push.

## Bước "Statistics"

**Kết quả:** 4 file [analysis/stats/load.md](analysis/stats/load.md), [stress.md](analysis/stats/stress.md), [spike.md](analysis/stats/spike.md), [soak.md](analysis/stats/soak.md).
- Mỗi phần ghi kèm nguyên lệnh `jtl_stats.py … --exclude '^00 '` đã chạy, nên ai cũng chạy lại được.
- Bộ lọc `--exclude '^00 '` bỏ các dòng setUp, giống bộ lọc của report.
- Mỗi file còn có một phần **không lọc setUp**. Phần này chỉ dùng ở bước săn chỗ AI đọc sai, để nhận ra khi AI đếm cả các dòng setUp.

**Đối chiếu với report:** so với `reports/<kịch bản>/statistics.json`, 4 report × 8 dòng (7 label + Total) đều **0 chênh lệch** ở samples, lỗi, avg, min, max, median, p90, p95, p99 và throughput.
- Load chưa có `statistic_window=-1`, nhưng mỗi label dưới 20 000 mẫu nên report vẫn dùng đủ mẫu.
- Các số theo bậc (Stress), giai đoạn (Spike) và trước / sau lúc tụt (Soak) trùng với số đã ghi ở mục §5 của `stress.md`, `spike.md`, `soak.md`.

| Kịch bản | Số chính (mẫu đo, không tính setUp) |
| --- | --- |
| Load | 4 655 mẫu, 0 lỗi, p95 Total 5 ms (từng label 2–6 ms), 13.30 req/s. Nếu tính cả setUp: 4 756 mẫu, 13.57 req/s |
| Stress | 67 250 mẫu, 0 lỗi, p95 1 243 ms, 168.07 req/s. Bậc 1 (20 thread): 266.1 req/s, p95 9 ms. Từ bậc 2 trở đi chỉ còn ≈ 143–147 req/s, p95 tăng 581 → 1 499 ms |
| Spike | 33 036 mẫu, 0 lỗi, p95 180 ms. Trước đợt tăng vọt: 68.8 req/s, p95 5 ms. Trong đợt: 576.2 req/s, p95 218 ms. Sau đợt: 61.7 req/s, p95 30 ms |
| Soak | 128 554 mẫu, 0 lỗi, p95 243 ms. Từ 20 đến 75 s: 275.2 req/s, p95 7 ms. Từ 75 đến 900 s: 134.0 req/s, p95 249 ms. RSS tối đa 108.6 MB, tăng +0.552 MB/phút (giây 60–900). CPU trung bình 13.8 %, tối đa 38 % (cả lần chạy) |

Cách đọc từng kịch bản (điểm bão hòa ở bậc 2, Spike không hồi phục trong 180 s, Soak trụ được 75 s rồi giữ ở 134 req/s) giữ nguyên như bạn đã duyệt ở `stress.md`, `spike.md`, `soak.md` §5. Tôi không đổi gì.

Không có cửa sổ nào thiếu mẫu. Cửa sổ cuối của mỗi file chỉ ngắn hơn bình thường (`partial window`), không phải throughput bị tụt.

**Commit:**
- `a2afe81 [T2][analysis] Add the statistics …`
- `c67971e [forms] Add AI-02 row for the Task 2 statistics` (Artifact #29, đang chờ bạn review)

## AI tự review

| Tiêu chí | Điểm | Bằng chứng | Việc cần làm |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ thêm `analysis/stats/` và dòng AI-02 | – |
| The previous step is committed before this one starts | 2 | Trước khi làm, repo không có thay đổi nào chưa commit (commit cuối 596b41f) | – |
| The human's corrections from the last reply are applied | N/A | Bạn chưa có sửa nào cho bước này | – |
| Human-only content is left to the human | 2 | Không có kết luận mới. Cách đọc các kịch bản dùng lại bản bạn đã duyệt | – |
| Commit and log follow the project rules | 2 | Commit `[T2][analysis]` và `[forms]` riêng, đã push. Dòng AI-02 ghi trong cùng lượt | – |
| Computed from the raw results file with the script | 2 | Lệnh ghi phía trên mỗi bảng | – |
| setUp samples are filtered out | 2 | Total của Load là 4 655 mẫu, không phải 4 756 | – |
| Every value has its unit | 2 | Tên cột có đơn vị: `_ms`, `_per_s`, `kb_per_s`, `_mb`, `mb_per_min` | – |
| The scenario-specific reading is given | 2 | Bảng trên và các file thiết kế §5 | – |
| Pass / fail only as a proposal | 2 | Không có kết luận đạt / trượt mới | – |
| Report percentiles are comparable with the script's | 2 | Stress, Spike, Soak có `statistic_window=-1`. Load dưới 20 000 mẫu mỗi label. Đối chiếu 0 chênh lệch | – |
| Empty and partial windows are read correctly | 2 | Không có cửa sổ trống. Cửa sổ cuối được ghi là `partial window` | – |

**Gate: passed**

## Cần bạn quyết định

1. **File lạ `scripts/make-task2-stats.sh`**
   - File này xuất hiện lúc 20:48 (chưa commit). Không phải tôi tạo; có thể một phiên Claude khác đang làm cùng bước này.
   - Nếu chạy, nó sẽ **ghi đè** `analysis/stats/*.md` với nội dung tương tự (Load dùng cửa sổ 30 s thay vì 60 s).
   - Tôi chưa động vào file đó. Bạn chọn:
     - (a) giữ bản đã commit và xóa script;
     - (b) commit script để sau này tạo lại số liệu được;
     - (c) dùng bản của phiên kia.
   - **Đề xuất: (a)**, và chỉ để một phiên làm Task 2.
2. **Dùng AI nào cho bước "AI analysis"**
   - `CLAUDE.md` chưa ghi tool này, và bước này kiểm chính cách AI tự đọc số nên bạn quyết định.
   - Các phương án:
     - (a) Bạn tự gửi 4 file `.jtl` lên ChatGPT hoặc Gemini trong một phiên mới. Lưu ý file Soak 18 MB và Stress 10 MB có thể vượt giới hạn tải lên; nếu chỉ gửi được một phần thì phải ghi rõ đã gửi những dòng nào.
     - (b) Tôi mở một subagent mới, prompt chỉ có 4 câu hỏi và đường dẫn các file.
   - **Đề xuất: (a)**, vì một AI khác cho cách đọc độc lập hơn và đúng tinh thần đề §6 Task 2. Sau khi chọn, tôi sẽ ghi vào `CLAUDE.md`.

**Bước tiếp theo:** "AI analysis". Tôi viết prompt (4 câu hỏi và danh sách file), bạn gửi lên tool đã chọn, rồi tôi lưu nguyên văn output vào `analysis/ai_analysis.md`.
```

- **Used in:** `analysis/stats/{load,stress,spike,soak}.md` (commit a2afe81); AI-02 Artifact #29 (commit c67971e)

---

## Prompt095 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:55 30/11/2026
- **Output received:** 21:56 30/11/2026
- **Feature / step:** Task 1 – Video demo
- **Purpose:** Hỏi tình trạng dựng video demo Task 1
- **Prompt (verbatim):**

```text
các video demo cho task 1 đã được edit chưa
```

- **AI output (verbatim):**

```text
Bash Find video status lines in PLAN.md
Bash Check shot list status and video files
Bash List edited video outputs and check final-cut status
Bash Inspect Load demo build and raw recording durations
Chưa xong. Mới có clip Load được dựng (mới là bản nháp), còn Stress và Spike chưa cắt, và chưa có video Task 1 hoàn chỉnh.

| Clip | File quay gốc | Trạng thái |
| --- | --- | --- |
| Load | `/home/hg/2026-11-30 02-48-03.mp4` (10:15) | **Đã dựng bản nháp** lúc 03:14 ngày 30/11: `/home/hg/Videos/hw05/load/load_demo.mp4`, dài 7:57, 1920×1080, 18 đoạn, có phụ đề tiếng Việt (`load_demo.vi.srt`). Chưa có lời thuyết minh |
| Stress | `/home/hg/2026-11-30 17-32-55.mp4` (9:42) | **Chưa edit** |
| Spike | `/home/hg/2026-11-30 19-10-58.mp4` (7:54) | **Chưa edit** |
| Video Task 1 hoàn chỉnh | – | **Chưa ghép**, chưa lồng tiếng, chưa đăng YouTube. Bảng kiểm bản dựng cuối ở `demo/shot_list.md` §4 còn trống |

Có hai vấn đề với clip Load:
- **Quá dài:** riêng clip Load đã 7:57, trong khi `shot_list.md` dự kiến cả video 3 kịch bản sau khi dựng chỉ khoảng 7:20 (nhắm 6–8 phút). Khi ghép phải cắt hoặc tua nhanh clip Load nhiều hơn, nếu không cả video sẽ thành khoảng 15–20 phút.
- **Dòng AI-02 cũ:** dòng Artifact #16 trong AI-02 vẫn mô tả bản nháp của lần chạy 02:06 (lần đã bị loại, file `load_demo_draft.mp4`). Bản dựng 03:14 từ lần chạy chính thức có thể chưa được ghi vào dòng đó. Tôi sẽ cập nhật khi dựng lại.

Bạn có muốn tôi dùng skill `editing-demo-videos` làm tiếp không? Tôi sẽ cắt clip Stress và Spike, rút ngắn clip Load, rồi ghép thành video Task 1 khoảng 6–8 phút có phụ đề, để bạn lồng tiếng sau. Nếu làm, tôi sẽ tạm dừng Task 2 ở bước "AI analysis".
```

- **Used in:** Câu trả lời trong chat (chỉ clip Load có bản nháp); không thay đổi file

---

## Prompt096 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:58 30/11/2026
- **Output received:** 21:58 30/11/2026
- **Feature / step:** Task 1 – Video demo
- **Purpose:** Hỏi nên gom 3 clip thành 1 video hay đăng 3 clip
- **Prompt (verbatim):**

```text
video demo cho task 1 sẽ được gom vào 1 clip hay up 3 clip?
```

- **AI output (verbatim):**

```text
Bash Find video requirements in brief and plans
Đề cho phép cả hai cách. Đề §6 Task 1 ghi: *"An unlisted YouTube video of at least 6 minutes total (you may split it into one clip per scenario)"*. Nghĩa là có thể nộp 1 video, hoặc 3 clip mỗi kịch bản một clip, miễn tổng thời lượng ≥ 6 phút.

Kế hoạch hiện tại là **ghép thành 1 video**. PLAN.md ghi "Dựng video 1 sau clip Spike (ghép 3 clip, …, nhắm 6–8 phút)". Còn "3 clip" trong `demo/shot_list.md` là 3 lần quay, không phải 3 lần đăng.

**Tôi đề xuất giữ 1 video khoảng 6–8 phút**, vì:
- **Một link:** README và report chỉ cần dán một link. Mục nộp bài của đề (§13–14) cũng ghi "the demo video link", số ít.
- **Dễ kiểm điều kiện ≥ 6 phút:** nhìn một video là thấy ngay. Nếu chia 3 clip thì người chấm phải tự cộng thời lượng.
- **Giải thích W6 một lần:** 7 bước và 3 nhóm endpoint chỉ cần nói ở đầu video. Chia 3 clip thì phải nói lại ở mỗi clip, hoặc clip Stress và Spike sẽ thiếu bối cảnh.

Chia 3 clip có lợi ở chỗ mỗi lần dựng, lồng tiếng và upload nhẹ hơn, và sửa một clip không phải xuất lại cả video. Nếu chọn cách này, nên gom 3 clip vào một playlist YouTube Unlisted để vẫn chỉ có một link.

Bạn chọn cách nào? Tôi sẽ ghi quyết định vào `demo/shot_list.md` và PLAN.md, rồi dựng theo cách đó.
```

- **Used in:** Câu trả lời trong chat; quyết định của SV ghi ở PLAN.md §0 "Lịch quay video" (commit 6e91db7)

---

## Prompt097 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:01 30/11/2026
- **Output received:** 22:20 30/11/2026
- **Feature / step:** Task 1 – Video demo (skill editing-demo-videos)
- **Purpose:** Dựng video Task 1: cắt đoạn không liên quan, không tua nhanh, thẻ "1. Load / 2. Stress / 3. Spike", phụ đề giải thích từng bước
- **Prompt (verbatim):**

```text
yêu cầu video dài 6-8 phút ko là bắt buộc thì ko cần phải speed up phần nào, chỉ cần cắt các phần chuyển sang vs code hoặc chuyển sang các màn hình ko liên quan đến nội dung chính của video, nếu các doạn gõ lệnh quá nhanh thì có thể làm chậm 1 xíu 
rồi ghép các video demo vào, chú thích các mục là 1, Load 2. Stress .... trước phần bắt đầu của mỗi đoạn demo để người xem hiểu được dang xem đoạn demo cho phần nào và thêm sub giải thích ngắn gọn bước đang thực hiện, chú ý mang tính giải thích chứ ko phải in lại câu lệnh gây mất thời gian và khó hiểu và dùng để chú thích bước thực hiện
```

- **AI output (verbatim):**

```text
Skill
Bash Read build_video.py usage header
Bash Read existing Load segments and probe recordings
Two recordings left to review: Stress and Spike (1280×720, silent). The Load cuts from the earlier review can be reused, with the subtitles rewritten. I'll make contact sheets first.
Bash Read contact sheet script usage
Bash Make Stress overview contact sheet
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/stress_overview.png
Bash Measure colour of terminal vs VS Code frames
Bash Histogram of frame chroma for Stress clip
Bash Segment Stress clip into terminal and other
Now I'll look closer at the head (0–125 s) and the tail (515–581 s) of Stress to read what each step shows.
Bash Contact sheet of Stress head, left terminal
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/stress_head.png
The Stress head is clear. Now the tail (end of the run, the 403 check, and anything after):
Bash Contact sheet of Stress tail
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/stress_tail.png
The Stress tail shows the run ending (~8:44), then the grep that counts 403 logins (~9:20–9:29), with VS Code in between. I'll zoom in on the grep result.
Bash Zoom on Stress grep and end-of-run lines
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/stress_grep.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/stress_end.png
Bash Zoom on Stress grep result frames
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/stress_grep2.png
Stress cut points are clear: the 403 count (result 0) is at 9:13–9:27. Now the same classification for the Spike recording:
Bash Classify Spike clip and make overview sheet
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/spike_overview.png
Bash Contact sheet of Spike head
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/spike_head.png
The Spike head is clear. Now the tail: end of run, 403 count, JMeter GUI and HTML report.
Bash Contact sheet of Spike tail
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/spike_tail.png
Bash Find overlays by brightness jumps in mid-screen
Two possible overlays to check: Stress 187–190 s and Spike 66–76 s.
Bash Sheets around suspected overlays
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/s_ov.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/p_ov.png
Both are clutter: Stress 3:07–3:10 is the GNOME screenshot tool, and Spike 1:14 opens the home folder in the file manager (private) before VS Code. I'll find the exact edges at 10 fps.
Bash Find exact edges of the two overlays
Cut points: Stress 187.0–192.6 s (screenshot tool), Spike 73.8–79.1 s (file manager + VS Code). Now the Spike tail in detail, from the end of the run to opening the JMeter GUI:
Bash Zoom on Spike end of run and grep
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/p_end.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/p_grep.png
Bash Sheets of Spike GUI and report parts
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/p_gui.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/p_rep.png
I have all the cut points. To write subtitles that only state what's on screen, I'll read the JMeter console lines at key moments: each Stress step, the Spike phases, and the htop side in Load.
Bash Grab console bottom lines at key times
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/s_cons.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/p_cons.png
Console numbers are readable. Stress steps start at about 123, 203, 283, 363 and 443 s in the recording. Spike's burst runs about 125–156 s. One more check, the Load layout (which side htop is on):
Bash Grab Load frames for layout and mask check
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/load316.png
In Load, htop is on the left and JMeter on the right. The mask at 314–318 s hides the quick-settings panel (Wi-Fi name). I'll check whether that panel also opens in Stress or Spike:
Bash Detect quick-settings panel in top-right region
No quick-settings panel in Stress or Spike, so the only mask needed is the one in Load. Before writing the segment list I'll check how the build script handles cards and slow-down (speed < 1).
Bash Read build_video segment handling
The build script handles both. Writing the segment list for the whole video:
Bash Write segments.tsv for the Task 1 video
57 segments. Building the video now (about 23 minutes of footage, so the encode runs in the background):
Bash Build the Task 1 demo video
The build is running in the background. Once it finishes I'll check one frame per segment boundary and the total length before reporting.
Bash Show build log and output properties
Built: 23:30, 1920×1080, 69.6 MB. Now the check, one frame from the middle of each of the 57 segments:
Bash Extract mid-segment frames into check sheets
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/check1.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/check2.png
Bash Find 6–8 minute target references
Bash Record video decision in PLAN and shot list, commit
Next, the AI-02 row and the timestamp table:
Bash Compute timestamps of key scenes
Bash Add AI-02 row for the video edit, commit, push
The latest commit isn't mine: `[T2][optimize] …` came from another session. Checking that my commit went through:
Bash Check recent commits and AI-02 rows
Bash Renumber my AI-02 row to #34, commit, push
Tôi đã ghép xong video Task 1: 3 phần Load, Stress, Spike trong một video, không tua nhanh đoạn nào, có thẻ tiêu đề trước mỗi phần và phụ đề tiếng Việt. Video chưa có thuyết minh, vì đề §6 yêu cầu giọng của chính bạn.

**File:** `/home/hg/Videos/hw05/task1/task1_demo.mp4`
- Dài 23:30, 1920×1080, 69,6 MB.
- Cùng thư mục: phụ đề rời `task1_demo.vi.srt` và danh sách đoạn cắt `segments.tsv` (sửa file này rồi chạy lại là dựng lại được).
- Bản nháp Load cũ ở `~/Videos/hw05/load/` vẫn giữ nguyên.

**Đã làm:**
- **Cắt bỏ:** các đoạn chuyển sang VS Code; cửa sổ quản lý file làm lộ thư mục home (Spike, 1:14); công cụ chụp màn hình (Stress, 3:07–3:12); các đoạn terminal đứng yên sau khi chạy xong; các lệnh gõ sai hoặc gõ lặp (Stress `ls` ở sai thư mục, Spike lần mở report bị lỗi).
- **Tốc độ:** phần chạy test giữ ×1. Các đoạn gõ lệnh làm chậm còn ×0,75.
- **Che:** bảng cài đặt nhanh có tên Wi-Fi ở Load (bằng một khung đen).
- **Thẻ tiêu đề:** "1. Load", "2. Stress", "3. Spike", mỗi thẻ 3 giây.
- **Phụ đề:** 54 câu, giải thích bước đang làm chứ không in lại lệnh. Mọi số liệu đều đọc từ màn hình (console JMeter, kết quả `grep`, report). Ví dụ: "Bậc 2 – 40 người dùng: throughput không tăng mà tụt còn khoảng 140 request/s".
- **Kiểm tra:** tôi xem một khung hình ở giữa mỗi đoạn (57 đoạn). Cảnh đúng, phụ đề nằm trong dải trắng, dấu tiếng Việt hiển thị đúng, khung che đúng chỗ.

| Thời điểm | Nội dung |
| --- | --- |
| 0:00 | **1. Load**: kiểm tra máy, khởi động lại backend, mở htop |
| 0:49 | Chạy chính thức Load, 50 người dùng |
| 6:31 | Kết thúc: 4 756 mẫu, 0 lỗi → đếm login 403 → HTML report |
| 7:14 | Summary Report trong JMeter GUI |
| 8:00 | **2. Stress**: chuẩn bị |
| 9:43 | Chạy chính thức Stress; bậc 1 lúc 10:19, bậc 2 lúc 11:06, bậc 3 lúc 12:26, bậc 4 lúc 13:46, bậc 5 lúc 15:06 |
| 16:26 | Kết thúc: 67 351 mẫu, 0 lỗi → đếm login 403 = 0 |
| 16:48 | **3. Spike**: chuẩn bị |
| 17:48 | Chạy chính thức Spike; đợt tăng vọt lúc 18:51, sau đợt tăng vọt từ 19:28 |
| 22:21 | Kết thúc: 33 137 mẫu, 0 lỗi → đếm login 403 = 0 |
| 22:34 | Response Time Graph trong JMeter GUI |
| 23:16 | HTML report Spike |

**Còn thiếu:**
- **Thuyết minh giọng bạn:** bắt buộc theo đề. Khi bạn thu xong file âm thanh, tôi có thể canh hình cho khớp lời bằng `transcribe.py` của skill. Nếu lời dài hơn đoạn hình thì sẽ giữ khung hình cuối, không bịa thêm cảnh.
- **Stress không có cảnh mở report:** bản quay Stress dừng sau lệnh `grep`, không có đoạn mở HTML report hay Aggregate Report. Hai cảnh này chỉ có ảnh bạn chụp lúc 17:55 trong `evidence/stress/`. Nếu muốn, tôi chèn 2 ảnh đó dạng ảnh tĩnh, ghi rõ "ảnh chụp sau lần chạy".
- **Biểu đồ Spike là bản cũ:** Response Time Graph trong video là bản điểm 10 s, còn lẫn 2 đường setUp. Ảnh trong `evidence/spike/` đã thay bằng bản điểm 1 s (`spike.md` §4.2). Phụ đề chỉ nói "vọt lên rồi hạ xuống" nên không sai, nhưng hình chưa khớp với ảnh nộp.
- **Đăng YouTube:** việc của bạn, chế độ Unlisted. Thử mở link trong cửa sổ ẩn danh trước khi dán vào README.

**Đã ghi lại:**
- Quyết định "1 video, không tua nhanh" của bạn: PLAN.md (commit `6e91db7`) và `demo/shot_list.md`.
- Dòng AI-02: **Artifact #34**. Lúc đầu tôi đặt là #30, nhưng trùng với #30–#33 mà một phiên Claude khác ghi cho Task 2 trong lúc tôi dựng video, nên đã đổi số (commit `f79a5ad`).

Phiên kia đã làm xong các bước còn lại của Task 2 (AI phân tích, săn chỗ đọc sai, kiểm đề xuất tối ưu), nên bước "AI analysis" tôi đề xuất trước đó không cần làm nữa.
```

- **Used in:** `~/Videos/hw05/task1/task1_demo.mp4` (không commit); PLAN.md §0 (commit 6e91db7); AI-02 Artifact #34

---

## Prompt098 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:41 30/11/2026
- **Output received:** 22:41 30/11/2026
- **Feature / step:** Task 1 – Video demo
- **Purpose:** Hỏi có cần chèn 2 ảnh report Stress vào video không
- **Prompt (verbatim):**

```text
có cần thiết phải chèn 2 ảnh report Stress vào video
```

- **AI output (verbatim):**

```text
Bash Read video requirement list and brief Task 1
Không cần chèn. Đề chỉ yêu cầu video đạt 3 điều (§6 Task 1, "Record a demo video"):

- dài ít nhất 6 phút;
- JMeter và trình theo dõi tài nguyên cùng một khung hình;
- thuyết minh tiếng Việt bằng giọng của bạn.

Phần report đề yêu cầu ở mục khác, không gắn với video:

- **"Use three different report views"** chỉ đòi 3 plan dùng 3 listener khác nhau. Bằng chứng là chính các plan và ảnh `evidence/stress/aggregate_report.png`.
- **"Produce the raw `.jtl` logs and the HTML report folders"** là thư mục `reports/stress/` nộp kèm bài.

Việc mở listener và HTML report trong video (yêu cầu số 9 trong `demo/shot_list.md`) là kế hoạch quay của mình, không phải yêu cầu của đề. Bản quay Stress đã có đủ những gì đề cần: lệnh chạy chính thức, JMeter cạnh htop suốt 5 bậc, kết thúc 0 lỗi.

**Đề xuất:** giữ video như hiện tại. Khi thuyết minh đến cuối phần Stress, bạn có thể nói một câu kiểu "kết quả Stress xem bằng Aggregate Report, ảnh chụp có trong report" để người xem không thắc mắc. Nếu bạn vẫn muốn 3 phần đều có cảnh report, tôi chèn 2 ảnh đó dạng ảnh tĩnh, có ghi rõ "ảnh chụp lúc 17:55, sau lần chạy". Ghi rõ như vậy để video không bị hiểu là cảnh quay trực tiếp (đề §11 yêu cầu video thật).
```

- **Used in:** Câu trả lời trong chat (không bắt buộc theo đề §6); không thay đổi file

---

## Prompt099 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:41 30/11/2026
- **Output received:** 22:43 30/11/2026
- **Feature / step:** Prompt log
- **Purpose:** Ghi log các prompt của phiên này bằng skill logging-ai-prompts
- **Prompt (verbatim):**

```text
/logging-ai-prompts
```

- **AI output (verbatim):**

````text
Bash Find newest session transcripts
My session is `c1c8d611…` (it matches the scratchpad path). The newest transcript belongs to the parallel Task 2 session, so I'll log only my own. Previewing:
Bash Preview prompts to log from this session
The first prompt of this session (the Task 2 statistics) is flagged "unfinished", probably because that turn ended without a text reply. I'll check the script's options before deciding how to log it:
Bash Read extract_prompts options
Bash Read how unfinished turns are detected
Bash Preview with unfinished turns included
Bash Append entries and show TODO fields
Now I'll fill the TODO fields of the 7 new entries:
Bash Fill TODO fields for new entries
The remaining "TODO" is just text quoted inside an output, so it stays. Next I'll add the prompt numbers to my two AI-02 rows (#29, #34), using the times from the log:
Bash Read sent/received times of entries
Row #34 has wrong times (it says 21:20 → 22:25; the log shows 22:01 → 22:20), so I'm correcting that while adding the prompt numbers:
Bash Link prompts in AI-02, commit and push
Committed and pushed. Last step is the self-review against the skill's rubric:
Bash Read logging skill rubric
Tôi đã ghi log 7 prompt của phiên này (Prompt093–Prompt099) vào `prompt_log.md`, rồi commit và push (`d838091`).

| Entry | Gửi | Bước | Ghi vào |
| --- | --- | --- | --- |
| Prompt093 | 20:47 | Task 2: tính số liệu (lượt này bị dừng giữa chừng, ghi `UNFINISHED`) | `analysis/stats/` |
| Prompt094 | 20:47 | Task 2: "tiếp tục" tính số liệu | `analysis/stats/`, AI-02 #29 |
| Prompt095 | 21:55 | Task 1: video đã edit chưa | Trả lời trong chat |
| Prompt096 | 21:58 | Task 1: gom 1 video hay 3 clip | PLAN.md |
| Prompt097 | 22:01 | Task 1: dựng video | `~/Videos/hw05/task1/`, PLAN.md, AI-02 #34 |
| Prompt098 | 22:41 | Task 1: có cần chèn ảnh report Stress | Trả lời trong chat |
| Prompt099 | 22:41 | Lệnh ghi log này | `prompt_log.md` |

- **Chỉ log phiên này:** transcript mới nhất là của phiên Claude đang làm Task 2 song song, nên tôi không đụng vào.
- **Nối số prompt vào AI-02:** dòng #29 giờ ghi Prompt093–Prompt094. Dòng #34 ghi Prompt097, và tôi đã sửa lại giờ cho đúng log (22:01 → 22:20; trước đó ghi nhầm 21:20 → 22:25).
- **Cần làm sau:** Prompt099 đang ghi dở vì lượt này chưa xong. Lần sau chạy `/logging-ai-prompts`, mục này sẽ tự được cập nhật tại chỗ, giữ nguyên số.

| ID | Score | Evidence | Action |
| --- | --- | --- | --- |
| LOG-1 | 2 | Liệt kê 7 prompt, ghi đúng 7 (Prompt093–Prompt099), không trùng | – |
| LOG-2 | 2 | Transcript `c1c8d611…` khớp thư mục scratchpad của phiên này, đều là HW05 ngày 30/11 | – |
| LOG-3 | 2 | Prompt và output do script chèn nguyên văn | – |
| LOG-4 | 2 | Giờ UTC+7 dạng `HH:MM dd/mm/yyyy`; lúc nhận không sớm hơn lúc gửi (Prompt093 gửi và nhận cùng 20:47) | – |
| LOG-5 | 2 | Tiếp sau Prompt092 của phiên kia, không đánh số lại; cột "Used in" không nhắc số chưa ghi | – |
| LOG-6 | 2 | Prompt093 và Prompt099 ghi bằng `--include-incomplete`, có dấu `UNFINISHED` | Chạy lại skill sau lượt này |
| LOG-12 | N/A | Không có prompt nào bạn bảo không ghi log | – |
| LOG-7 | 2 | Đã điền Feature / step, Purpose, Used in cho cả 7 mục | – |
| LOG-8 | 2 | Không yêu cầu ảnh chụp phiên làm việc | – |
| LOG-9 | N/A | Không dùng tool ngoài Claude Code trong phiên này | – |
| LOG-10 | 2 | Chỉ đọc transcript qua `extract_prompts.py` | – |
| LOG-11 | 2 | Tôi tự commit `d838091` và push theo quy tắc của HW05 (scope `[forms]`, thay cho format `docs (ai):` của skill) | – |

**Gate: passed**

**Commit gợi ý:** chỉ cần nếu bạn sửa gì trong log:
```bash
git -C /home/hg/source/software-testing/week05 add prompt_log.md
git -C /home/hg/source/software-testing/week05 commit -m "[forms] <what you changed in the prompt log>"
git -C /home/hg/source/software-testing/week05 push
```
````

- **Used in:** `prompt_log.md` Prompt093–Prompt099

---

## Prompt100 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:47 30/11/2026
- **Output received:** 20:49 30/11/2026
- **Feature / step:** Biểu mẫu AI – log prompt
- **Purpose:** Ghi log Prompt037–052 của phiên này
- **Prompt (verbatim):**

```text
/logging-ai-prompts
```

- **AI output (verbatim):**

```text
Bash Find the session transcript and the log's last entries
Bash Preview the prompts of this session not yet logged
Bash Append this session's prompts to the log
Bash Commit the raw log, then inspect the TODO field format
Bash Find AI-02 rows that reference prompts of this session
Bash Fill the TODO fields of Prompt037–Prompt052
Bash Fix one Used-in field, commit and push the filled log
Next I'll link the AI-02 rows of this session to their PromptNNN numbers. First I'll check rows #17 and #23 for prompt references.
Bash List prompt references in the AI-02 rows of this session
Bash Read sent and received times of the logged prompts
Bash Read received times of the logged prompts
Bash Replace prompt times with PromptNNN in this session's AI-02 rows
Bash Read the logging skill rubric
Bash Check that log numbers increase by one
Bash Inspect the first entries of the log for the numbering check
Bash Look for duplicate entry numbers
Mình đã ghi xong log prompt của phiên này: 16 mục mới, **Prompt037–Prompt052** (09:08–19:47, ngày 30/11/2026). Tất cả đã commit và push.

| Prompt | Bước |
| --- | --- |
| 037–042 | Review và sửa 2 skill hiệu năng và rubric, bản đọc tiếng Việt |
| 043–045 | Review và chốt thông số Stress; đề xuất trả lời các quyết định của review plan Stress |
| 046–050 | Review lại plan Spike, chạy đối chứng chỉ tải nền, file đối chứng, kiểm listener |
| 051–052 | Review plan Soak và chốt các quyết định |

- **Chưa ghi:** lượt hiện tại (`/logging-ai-prompts`, 20:47), vì lượt này chưa chạy xong. Muốn ghi thì gọi lại skill sau lượt này.
- **AI-02:** các dòng của phiên này (#17, #23, #25, #27, #S5–#S8, #S10, #S11) giờ ghi số PromptNNN thay cho giờ gửi. Mình sửa luôn giờ của #S10, #S11 và #27 cho khớp log, ví dụ #S11 thực tế gửi 19:47, không phải 19:48.
- **Không động tới:** câu "graph đúng chưa" lúc 19:53 ở dòng #27 do phiên khác ghi. Hai file chưa commit `analysis/stats/` và `scripts/make-task2-stats.sh` cũng của phiên khác.

**Commit** (đã push, theo quy ước `[forms]` của `CLAUDE.md`):
- `15cfdba` [forms] Log Prompt037–Prompt052
- `47ff0b5` [forms] Fill the step, purpose and use of Prompt037–Prompt052
- `9ce78ee` [forms] Link the AI-02 rows of this session to Prompt037–Prompt052

Nếu bạn sửa gì trong log, commit riêng phần sửa đó, ví dụ `[forms] <nội dung bạn sửa trong log>`.

### Tự đánh giá

| ID | Score | Evidence | Action |
| --- | --- | --- | --- |
| LOG-1 | 2 | `--list` ra 16 prompt, `--write` thêm 16; 52 mục, không trùng số | – |
| LOG-2 | 2 | đúng phiên `68827a70…`, ngày 30/11, đúng bài HW05 | – |
| LOG-3 | 2 | prompt và output do script ghi nguyên văn, không chỉnh tay | – |
| LOG-4 | 2 | giờ UTC+7 dạng `HH:MM dd/mm/yyyy`, giờ gửi luôn trước giờ nhận | – |
| LOG-5 | 2 | Prompt001–Prompt052 liên tục; mục mới nối tiếp Prompt036 | – |
| LOG-6 | 2 | lượt 20:47 chưa xong nên bị bỏ qua, đã báo ở trên | gọi lại skill sau lượt này nếu muốn ghi |
| LOG-12 | N/A | không có prompt nào bạn dặn không ghi | – |
| LOG-7 | 2 | không còn `TODO` trong Prompt037–052 | bạn xác nhận các ô Feature / step, Purpose, Used in |
| LOG-8 | 2 | không yêu cầu ảnh chụp phiên làm việc | – |
| LOG-9 | N/A | chỉ dùng Claude Code | – |
| LOG-10 | 2 | transcript chỉ đọc qua `extract_prompts.py` | – |
| LOG-11 | 2 | đã tự commit và push 3 commit theo quy ước `[forms]` của dự án | – |

**Gate: passed**
```

- **Used in:** `prompt_log.md`; số prompt gắn vào các dòng AI-02 của phiên này

---

## Prompt101 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:52 30/11/2026
- **Output received:** 20:53 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** SV dán 2 quyết định từ phiên khác (script lạ `make-task2-stats.sh`, chọn AI cho bước AI analysis) và hỏi ý kiến
- **Prompt (verbatim):**

```text
<pasted_content id="814c">
File lạ scripts/make-task2-stats.sh
File này xuất hiện lúc 20:48 (chưa commit). Không phải tôi tạo; có thể một phiên Claude khác đang làm cùng bước này.
Nếu chạy, nó sẽ ghi đè analysis/stats/*.md với nội dung tương tự (Load dùng cửa sổ 30 s thay vì 60 s).
Tôi chưa động vào file đó. Bạn chọn:
(a) giữ bản đã commit và xóa script;
(b) commit script để sau này tạo lại số liệu được;
(c) dùng bản của phiên kia.
Đề xuất: (a), và chỉ để một phiên làm Task 2.
Dùng AI nào cho bước "AI analysis"
CLAUDE.md chưa ghi tool này, và bước này kiểm chính cách AI tự đọc số nên bạn quyết định.
Các phương án:
(a) Bạn tự gửi 4 file .jtl lên ChatGPT hoặc Gemini trong một phiên mới. Lưu ý file Soak 18 MB và Stress 10 MB có thể vượt giới hạn tải lên; nếu chỉ gửi được một phần thì phải ghi rõ đã gửi những dòng nào.
(b) Tôi mở một subagent mới, prompt chỉ có 4 câu hỏi và đường dẫn các file.
Đề xuất: (a), vì một AI khác cho cách đọc độc lập hơn và đúng tinh thần đề §6 Task 2. Sau khi chọn, tôi sẽ ghi vào CLAUDE.md.
</pasted_content id="814c">

các quyết định này thì sao
```

- **AI output (verbatim):**

```text
Bash Inspect the unknown script, analysis stats and jtl sizes
Bash Check whether the committed statistics came from the unknown script
That command copied the whole repo into a temp folder by mistake. I'll remove the copy first.
Bash Remove the accidental temp copy of the repo
ListAgents
Mình đồng ý với cả hai đề xuất. Riêng file script, mình khuyên chuyển vào `scratch/` thay vì xóa. Mình chưa thay đổi gì cho hai quyết định này. Lúc kiểm tra, một lệnh của mình lỡ chép cả repo vào một thư mục tạm trong `/tmp`; mình đã xóa bản chép đó, repo không bị ảnh hưởng.

### 1. File lạ `scripts/make-task2-stats.sh`: khuyên (a), nhưng **chuyển** file vào `scratch/` thay vì xóa

**Những gì mình kiểm được:**
- **Không phải phiên này tạo.** Ở phiên này mình chỉ dùng `monitor-backend.sh` trong `scripts/`.
- **Script chưa từng chạy.** Bản số liệu đã commit (`a2afe81`, 20:49:34) khác với thứ script này sinh ra: phần đầu file không có dòng "regenerate with `scripts/make-task2-stats.sh`", và Load dùng cửa sổ 60 s chứ không phải 30 s. Các file `analysis/stats/*.md` hiện giống hệt bản đã commit.
- **Đang có 3 phiên Claude khác mở trên máy**, mở cách đây khoảng 5 phút, một phiên đang chạy. Rất có thể một trong số đó viết file này.

**Vì sao chọn (a):**
- Bản đã commit đã đủ. Skill yêu cầu mỗi phần số liệu ghi kèm lệnh đã chạy ra nó, nên muốn tạo lại số liệu thì chạy lại từng lệnh là được, không cần script này.
- Nếu ai đó chạy script, nó sẽ **ghi đè** số liệu đã commit bằng một bản khác: cửa sổ khác, mốc thời gian Soak khác.
- Hai phiên cùng làm Task 2 sẽ giẫm lên nhau, như vừa xảy ra. Nên chỉ để một phiên làm.

**Vì sao chuyển mà không xóa:** file chưa từng commit, xóa là mất hẳn. Chuyển vào `scratch/` (git-ignored) thì vẫn giữ được, phòng khi đó là việc dở của một phiên khác.

### 2. AI nào làm bước "AI analysis": khuyên (a), **bạn tự gửi lên ChatGPT hoặc Gemini**

**Vì sao không nên dùng subagent:**
- Bước này kiểm xem AI **tự đọc số liệu** đúng hay sai.
- Subagent là cùng một model với mình và chạy ngay trong repo. Nó có thể mở `analysis/stats/`, skill (có sẵn danh sách các lỗi đọc sai thường gặp), hay `stress.md`. Đọc những file đó thì nó "biết trước đáp án", và phần review AI đọc sai mất ý nghĩa.
- Một AI khác, trong phiên mới, chỉ có 4 file `.jtl` và 4 câu hỏi, cho cách đọc độc lập thật sự.

**Khi làm, cần lưu ý:**
- **Dung lượng file:** Load 0,66 MB, Spike 4,9 MB, Stress 10 MB, Soak 18 MB. Nếu công cụ không nhận hết thì ghi rõ đã gửi file nào, những dòng nào. Không gửi bản tóm tắt thay cho file gốc.
- **Ghi lại:** tên công cụ, model, giờ gửi và giờ nhận. Lưu câu trả lời nguyên văn vào `analysis/ai_analysis.md`.
- **Log prompt:** công cụ ngoài không có transcript như Claude Code. Mục trong `prompt_log.md` sẽ để `TODO`, rồi bạn dán prompt và câu trả lời từ lịch sử chat vào.
- **Phân việc:** phiên làm Task 2 viết sẵn prompt (4 câu hỏi và danh sách file), bạn gửi.

**Câu trả lời ngắn cho phiên kia:** "1: (a), nhưng chuyển script vào `scratch/` thay vì xóa, chỉ một phiên làm Task 2; 2: (a), tôi tự gửi lên ChatGPT/Gemini."
```

- **Used in:** câu trả lời (không ghi file)

---

## Prompt102 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:54 30/11/2026
- **Output received:** 20:55 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** Hỏi có thể dùng một session Claude Code mới cho bước AI analysis không
- **Prompt (verbatim):**

```text
ở ý 2 tôi mở một session mới được ko
```

- **AI output (verbatim):**

````text
Bash Check user-level and parent instructions and skills
Được, nhưng session mới phải **mở ở ngoài thư mục `software-testing`**. Nếu mở ngay trong repo, session đó tự nạp `CLAUDE.md`, các skill của dự án và memory. Lúc đó nó đã biết trước các lỗi đọc sai và có thể mở `analysis/stats/`, nên bước "AI tự đọc số" mất ý nghĩa.

Mình đã kiểm: máy không có `~/.claude/CLAUDE.md` chung. Các skill nằm trong `software-testing/.claude/skills`, và memory tính theo thư mục. Vậy một thư mục ở chỗ khác sẽ là phiên "sạch".

**Cách làm:**
1. Tạo thư mục riêng và **chép** (không symlink) 4 file vào đó:
   ```bash
   mkdir -p ~/hw05-ai-analysis
   cp ~/source/software-testing/week05/results/*/23120046_*.jtl ~/hw05-ai-analysis/
   cd ~/hw05-ai-analysis && claude
   ```
2. Dán prompt do phiên Task 2 viết sẵn: 4 câu hỏi và tên 4 file. Thêm một câu "chỉ dùng các file trong thư mục này".
3. Nếu session đó xin đọc file ngoài thư mục (Claude Code sẽ hỏi quyền), bấm **từ chối**.
4. Lưu câu trả lời nguyên văn vào `analysis/ai_analysis.md`, ghi rõ: Claude Code, model gì, giờ gửi và giờ nhận, chạy trong thư mục riêng chỉ có 4 file `.jtl`.

**Lợi so với ChatGPT / Gemini:**
- **Không vướng giới hạn tải file:** AI đọc thẳng file từ ổ đĩa, nên Soak 18 MB và Stress 10 MB vẫn gửi trọn vẹn.
- **Log dễ hơn:** session có transcript, nên skill `logging-ai-prompts` trích được prompt và output nguyên văn, bạn không phải chép tay.

**Thiệt so với ChatGPT / Gemini:**
- Đây vẫn là Claude, cùng họ model với agent sẽ review nó. Cách đọc độc lập kém hơn một AI của hãng khác. Nên ghi điều này vào phần giới hạn trong report.
- Session có thể tự viết code Python để tính, nên số liệu có thể đúng hơn và ít lỗi đọc sai để phân tích. Đó vẫn là kết quả thật, chỉ cần ghi rõ AI đã tính bằng cách nào.

**Khuyên:** chọn session mới theo cách trên, vì nó tránh được giới hạn tải file mà vẫn giữ được việc AI tự đọc. Báo phiên Task 2: "2: một session Claude Code mới ở `~/hw05-ai-analysis`, chỉ có 4 file `.jtl`", để phiên đó ghi vào `CLAUDE.md` và viết prompt.
````

- **Used in:** câu trả lời (không ghi file)

---

## Prompt103 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 20:56 30/11/2026
- **Output received:** 20:59 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** Tạo thư mục ngoài repo có đủ dữ liệu cho phiên phân tích độc lập và một prompt chi tiết
- **Prompt (verbatim):**

```text
tạo một folder bên ngoài folder này chứa các tài liệu liên quan để agent có thể chạy được analysis ko bị ảnh hưởng bởi skill ở folder này và cũng đủ dữ kiện để chạy ko bị lệch những gì đang làm
và một prompt chi tiết
```

- **AI output (verbatim):**

```text
Bash Read the brief's Task 2 section
Mình sẽ gom các sự kiện trung tính cần cho bản phân tích: thời gian chạy, cấu hình tải, phần cứng, nhãn sampler. Không lấy kết luận hay số liệu đã tính.
Bash Collect run times, commands and evidence files of the four runs
Bash Read the hardware spec, Load profile and backend file list
Bash Check plan comments for results or conclusions
Bash Get endpoints, backend dependencies and tool versions
Bash Check what the user-level skills folder contains
Bash List the synced user-level skills
Bash Create the outside analysis folder and copy the raw files
Đã chép xong và kiểm từng byte: 4 file `.jtl` giống hệt bản gốc. Giờ mình viết `CONTEXT.md`, chỉ ghi sự kiện, không ghi kết luận, và `PROMPT.md`.
Write /home/hg/hw05-ai-analysis/CONTEXT.md
Write /home/hg/hw05-ai-analysis/PROMPT.md
Mình kiểm lại cấu hình Stress trong `CONTEXT.md` với chính file plan.
Bash Verify the Stress thread group settings in the plan
Cấu hình khớp với plan. Mình thêm dòng AI-02 cho tài liệu này, chỉ commit file AI-02. `prompt_log.md` đang có thay đổi của phiên khác nên mình không đụng tới.
Bash Check repo state and the latest AI-02 numbering
Bash Add AI-02 row 30, recount, commit and push
Đếm lại thì bảng tổng AI-02 lệch với số dòng thật. Mình kiểm xem lệch ở đâu.
Bash Count AI-02 rows before and after this change
Bash Fix the AI-02 totals to match the 42 rows
Written for: bạn, và session phân tích sẽ đọc thư mục này.

Mình đã tạo thư mục **`~/hw05-ai-analysis/`** (33 MB), nằm ngoài `software-testing/`, kèm `CONTEXT.md` và `PROMPT.md`. Session mở ở đó không nạp `CLAUDE.md`, skill hay memory của dự án. Mình đã kiểm: không có `CLAUDE.md` nào ở các thư mục cha, và skill cấp người dùng chỉ có loại chung (pdf, docx…).

**Trong thư mục có:**

| Đường dẫn | Nội dung |
| --- | --- |
| `results/{load,stress,spike,soak}/*.jtl` | bản chép 4 file kết quả, so từng byte giống hệt bản gốc |
| `resources/soak_resources.csv` | CPU và RSS của backend trong lần soak |
| `test-plans/*.jmx`, `data/*.csv` | 4 plan và dữ liệu, giữ đúng cấu trúc thư mục |
| `backend/server.js`, `database.js`, `package.json` | code backend, để AI đề xuất tối ưu hóa có dẫn dòng code |
| `hardware_spec.txt` | thông số máy |
| `CONTEXT.md` | chỉ ghi sự kiện: trích nguyên văn đề Task 2, hệ thống, ý nghĩa từng nhãn `01`–`07` và `00 setUp`, think-time, timeout, giờ chạy và cấu hình tải của 4 lần chạy (cấu hình Stress đã đối chiếu với plan), lệnh chạy |
| `PROMPT.md` | prompt chi tiết để dán vào session mới |
| `output/` | trống, AI sẽ ghi `ai_analysis.md` vào đây |

**Cố ý không đưa vào:** HTML report, `analysis/stats/`, các file design (có kết luận của mình và bạn), skill. AI có đủ dữ kiện để đọc đúng từng kịch bản, nhưng không thấy trước đáp án.

**Prompt yêu cầu AI 5 việc:**
1. Thống kê theo label, và phải nói rõ tính trên những dòng nào, khoảng thời gian nào, percentile tính thế nào, dùng trường thời gian nào. Đây là chỗ để sau này bắt lỗi đọc sai.
2. Đọc từng kịch bản:
   - Stress: điểm bão hòa, điểm gãy, tải ổn định tối đa;
   - Spike: hồi phục, với dung sai AI tự chọn;
   - Soak: ngưỡng chịu tải bằng số.
3. Nút thắt, kèm bằng chứng.
4. Ngưỡng đề xuất.
5. Tối ưu hóa, kèm `file:line`.

AI ghi kết quả vào `output/ai_analysis.md` và in nguyên văn ra màn hình.

**Cách chạy:**
1. `cd ~/hw05-ai-analysis && claude`
2. Dán phần dưới đường kẻ của `PROMPT.md`.
3. Nếu session xin đọc hay chạy gì ngoài thư mục này, bấm **từ chối**.
4. Chạy xong, chép `output/ai_analysis.md` nguyên văn vào `week05/analysis/ai_analysis.md`, ghi kèm tool, model, giờ gửi và giờ nhận.
5. Muốn ghi log prompt của session đó thì gọi skill `logging-ai-prompts` trên transcript của nó, nằm ở `~/.claude/projects/-home-hg-hw05-ai-analysis/`.

**Cần bạn báo phiên Task 2:** đã chọn phương án "một session Claude Code mới ở `~/hw05-ai-analysis`" và prompt đã có sẵn, để phiên đó không viết lại prompt mà chỉ ghi lựa chọn này vào `CLAUDE.md`. File `scripts/make-task2-stats.sh` mình vẫn để nguyên, chờ phiên đó xử lý theo quyết định 1.

**AI-02** (đã push):
- `14824ae`: thêm dòng #30 cho thư mục và prompt này.
- `3b2c28b`: sửa bảng tổng. Trước khi mình thêm dòng, bảng đã ghi 40 artifact trong khi thực tế có 41 dòng, lệch từ một lần cập nhật của phiên khác. Giờ bảng khớp với 42 dòng: VALID 34, INVALID 1, INCOMPLETE 7.
```

- **Used in:** `~/hw05-ai-analysis/` (bản chép: `analysis/ai_session/CONTEXT.md`, `PROMPT.md`); AI-02 #30

---

## Prompt104 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:01 30/11/2026
- **Output received:** 21:02 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** Viết lại prompt phân tích bằng tiếng Việt
- **Prompt (verbatim):**

```text
prompt bằng tiếng việt giúp toi
```

- **AI output (verbatim):**

```text
Write /home/hg/hw05-ai-analysis/PROMPT.md
Bash Note the Vietnamese prompt in AI-02 row 30, commit and push
Mình đã viết lại `~/hw05-ai-analysis/PROMPT.md` bằng tiếng Việt. Nội dung giữ nguyên như bản tiếng Anh: các quy tắc (chỉ dùng file trong thư mục, không dùng internet, không hỏi lại), yêu cầu ghi rõ cách tính, và đủ 5 việc. Các thuật ngữ như p95, throughput, label, `file:line` vẫn để tiếng Anh.

Có một chỗ bạn cần biết: prompt vẫn yêu cầu AI **viết bản phân tích bằng tiếng Anh**, vì `analysis/ai_analysis.md` trong repo là file tiếng Anh. Nếu bạn muốn AI viết bằng tiếng Việt, sửa từ "bằng tiếng Anh" ở câu cuối của prompt.

`CONTEXT.md` vẫn để tiếng Anh vì file đó dành cho AI đọc. Nếu bạn muốn, mình dịch luôn.

Dòng #30 trong AI-02 đã ghi thêm thay đổi này (commit `9d24e92`, đã push).

Cách dùng: `cd ~/hw05-ai-analysis && claude`, rồi dán phần dưới đường kẻ trong `PROMPT.md`.
```

- **Used in:** `analysis/ai_session/PROMPT.md`; AI-02 #30

---

## Prompt105 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:16 30/11/2026
- **Output received:** 21:17 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** Hỏi các bước sau khi phiên phân tích chạy xong
- **Prompt (verbatim):**

```text
khi session kia chạy xong rồi thì sao
```

- **AI output (verbatim):**

```text
Bash Check the analysis files in the repo and the output folder
Phiên phân tích đã ghi kết quả vào `output/`. Mình kiểm xem nó đã chạy xong chưa.
Bash Check the analysis output files, headings and session transcript
Phiên phân tích đã chạy xong lúc 21:16. Kết quả nằm trong `~/hw05-ai-analysis/output/`: bản phân tích `ai_analysis.md` (382 dòng), 7 script Python mà AI tự viết, và file `analysis_results.txt`. Mình chưa đụng vào các file này.

### Các bước tiếp theo (theo skill `analyzing-performance-results`)

Ở mỗi bước, phần ghi lại là việc của AI, còn mọi phán quyết là của bạn. Mỗi bước một commit.

**1. Lưu output nguyên văn** → `analysis/ai_analysis.md`, commit `[T2][analysis]`
- §1 "Input given to the AI": thư mục `~/hw05-ai-analysis`, danh sách file đã đưa (và những gì cố ý không đưa), `CONTEXT.md` và prompt nguyên văn, tool và model, giờ gửi và nhận. Giờ và model lấy từ transcript bằng script, không ghi theo trí nhớ.
- §2: chép `output/ai_analysis.md` nguyên văn, không sửa chữ nào. Nếu AI đọc sai thì lỗi đó ghi vào file review, không sửa trong output.
- Nên chép thêm các script và `analysis_results.txt` vào repo, ví dụ `analysis/ai_scripts/`. Khi review sẽ cần xem AI đã tính percentile thế nào, tính trên những dòng nào.
- Ghi log prompt bằng `logging-ai-prompts` trên transcript `~/.claude/projects/-home-hg-hw05-ai-analysis/e8ea9f3f….jsonl`, rồi thêm dòng AI-02.

**2. Săn chỗ AI đọc sai** → `analysis/ai_analysis_review.md` §2
- So **từng con số và từng nhận định** với `analysis/stats/`, mỗi dòng ghi giá trị đúng kèm lệnh đã tính ra nó.
- AI này tự viết Python để tính, nên con số có thể đúng nhiều hơn. Lỗi dễ nằm ở **cách đọc**.
- Nhìn qua các tiêu đề, đã có vài nhận định cần kiểm:
  - "Stress: saturation at the first step": trong `stress.md`, bạn chốt điểm bão hòa ở bậc 2;
  - "Soak … ~134 req/s once in the slow state";
  - "per-commit cost ×3.5 after ~10–12k commits": AI cho rằng hệ thống chậm vì số lần commit cộng dồn.
- Mình chưa đánh giá đúng sai, chỉ ghi lại để kiểm.

**3. Ngưỡng AI đề xuất** → `ai_analysis_review.md` §1: mỗi ngưỡng một phán quyết, so với số đo và tiêu chí đã chốt.

**4. Đề xuất tối ưu hóa** (O1–O7) → phân loại *feasible / not applicable / hallucinated*, mỗi loại kèm bằng chứng trong code (`server.js`, `database.js`) và trong kết quả.

Sau đó cập nhật bản đọc tiếng Việt `ai_analysis.vi.md` và `ai_analysis_review.vi.md` cho khớp.

### Bạn cần quyết định: phiên nào làm các bước 1–4

Trước đó đã thống nhất chỉ một phiên làm Task 2. Mình khuyên giao cho **phiên Task 2 đang chạy**, vì phiên đó đã tính `analysis/stats/` và đang giữ Task 2. Làm ở phiên này dễ giẫm lên file của phiên kia.

Bạn có thể nhắn phiên kia:

> AI analysis đã chạy xong trong session Claude Code mới ở `~/hw05-ai-analysis` (prompt `PROMPT.md`, context `CONTEXT.md`; output `output/ai_analysis.md` + script, transcript `~/.claude/projects/-home-hg-hw05-ai-analysis/e8ea9f3f-463b-4e23-b8b2-f075037fc2a0.jsonl`). Làm bước "AI analysis" (lưu nguyên văn vào `analysis/ai_analysis.md`, chép script vào `analysis/ai_scripts/`, log prompt, AI-02), rồi tới săn lỗi đọc sai, ngưỡng, tối ưu hóa.

Nếu bạn muốn phiên này làm luôn thì báo mình. Khi đó phải dừng phiên Task 2 trước.
```

- **Used in:** câu trả lời (không ghi file)

---

## Prompt106 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:18 30/11/2026
- **Output received:** 21:21 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** Lưu output của phiên phân tích nguyên văn, log prompt, AI-02
- **Prompt (verbatim):**

```text
làm luôn ở phiên này đi
```

- **AI output (verbatim):**

```text
Skill
Bash Check repo state and read the current AI analysis file
Next, the timing, model and verbatim prompt of the analysis session, through the logging script only. It writes to a scratch log, not to the real one.
Bash Extract the analysis session's prompt and times into a scratch log
Bash Read the extracted prompt of the analysis session
Bash List the analysis session's tool calls and look for outside paths
Bash Compare the session's final answer with output/ai_analysis.md
Bash Copy the AI session input, scripts and script output into analysis/ai_session
Bash List the analysis folder to find the prompt file
Bash Write the verbatim prompt from the transcript extract
Now I'll write `analysis/ai_analysis.md`: §1 holds the input and how the session ran, §2 holds the output copied byte for byte.
Bash Write ai_analysis.md with the input table and the verbatim output
Write /home/hg/source/software-testing/week05/analysis/ai_analysis.vi.md
Bash Commit and push the verbatim AI analysis
Next is the prompt log for the analysis session, written into the real `prompt_log.md`.
Bash Log the analysis session prompt and commit at once
Bash Fill Prompt090 fields, commit and push
Next is AI-02. This row is the AI analysis itself, and its verdict depends on the misreading-hunt step that comes after. So I'll mark it as waiting for review and keep it out of the totals for now.
Bash Add AI-02 row 31 for the AI analysis, commit and push
Bash Read the AI analysis rubric and the shared criteria
Bash List the shared process criteria
Bash Show the shared rubric table rows
**Bước: AI analysis** (lưu output của AI nguyên văn)

Mình đã lưu bản phân tích của phiên riêng vào repo, nguyên văn, kèm prompt, file bối cảnh và các script AI tự viết. Mình chưa đánh giá nội dung; việc đó là bước sau.

### Đã lưu (đều đã commit và push)

| Commit | Nội dung |
| --- | --- |
| `89e6b02` | `analysis/ai_analysis.md`:<br>• §1 ghi đã đưa cho AI những gì: tool, model, giờ 21:03–21:18, prompt, `CONTEXT.md`, 4 file `.jtl` và log tài nguyên Soak (giống hệt từng byte với file trong repo), những gì cố ý không đưa;<br>• §2 là output của AI, chép **nguyên từng byte** (382 dòng); mình đã kiểm phần cuối file khớp với `output/ai_analysis.md`.<br>`analysis/ai_session/`: prompt, context, 7 script Python của AI và output của chúng |
| `38be0f3`, `2d2156f` | Ghi **Prompt090** vào `prompt_log.md` bằng script trên transcript của phiên kia, và điền các trường TODO |
| `498edce` | AI-02 dòng **#31**: verdict để "chờ review" và chưa tính vào bảng tổng. Verdict sẽ điền sau bước săn lỗi đọc sai |

**Vài điều đã kiểm được:**
- Câu trả lời cuối trong chat giống hệt file output, chỉ thêm một dòng đầu "Written for: …".
- Mô tả các lệnh trong transcript chỉ nhắc tới file trong thư mục của phiên đó.
- AI tự viết script Python, chỉ dùng thư viện chuẩn ("No pandas available").
- `PROMPT.md` đã bị xóa khỏi `~/hw05-ai-analysis/` lúc 21:03, ngay trước khi phiên chạy, có lẽ bạn xóa để AI không đọc được. Vì vậy mình lấy lại prompt nguyên văn từ transcript.
- Bạn đã dán cả file prompt, kể cả đoạn đầu vốn là hướng dẫn cho bạn. Mình ghi đúng như vậy.

### Tự đánh giá

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| The AI got the raw files, in a session that has not seen the script output | 2 | phiên mới ở `~/hw05-ai-analysis`, không có `analysis/stats/`; file thô so bằng `cmp` | – |
| The output is saved verbatim | 2 | kiểm `endswith` khớp; tool, model, giờ, prompt có ở §1 | – |
| The prompt asks for statistics, bottlenecks, thresholds and optimisations | 2 | `ai_session/PROMPT.md` mục 1–5 | – |
| Only the current step was done | 2 | chỉ §1–§2 của `ai_analysis.md`, `ai_session/`, log, AI-02 | – |
| The previous step is committed before this one starts | 2 | `git status` sạch, trừ script lạ của phiên khác | – |
| The human's corrections from the last reply are applied | N/A | không có chỗ nào cần sửa | – |
| Human-only content is left to the human | 2 | không có verdict; AI-02 để "chờ review" | – |
| Open points are questions | 2 | xem phần dưới | – |
| Commit and log follow the project rules | 2 | `[T2][analysis]` và `[forms]` tách riêng; Prompt090 đã ghi | – |

**Gate: passed**

### Bạn cần quyết định

1. **Có dịch §2 sang tiếng Việt không**
   - Ở bước tiếp theo, bạn phải tự chốt từng chỗ AI đọc sai và từng đề xuất tối ưu hóa, trên 382 dòng tiếng Anh.
   - Hiện `ai_analysis.vi.md` mới có §1.
   - Phương án: (a) dịch §2; (b) bạn đọc bản tiếng Anh.
   - **Khuyên (a):** bản dịch không commit, xóa sau khi bạn duyệt xong.
2. **Phiên Task 2 cũ**
   - Phiên này đã nhận làm Task 2, nên hai phiên cùng làm sẽ ghi đè file của nhau.
   - **Khuyên dừng phiên kia.**
   - Còn file `scripts/make-task2-stats.sh` (chưa commit): **khuyên chuyển vào `scratch/`**, không xóa hẳn. Bạn đồng ý thì mình chuyển.

**Bước tiếp theo: săn chỗ AI đọc sai.**
- So từng con số và từng nhận định của §2 với `analysis/stats/`, ghi bảng vào `analysis/ai_analysis_review.md` §2 (giá trị đúng kèm lệnh, lý do đề xuất).
- Sau đó là phán quyết cho các ngưỡng AI đề xuất (§1). Tối ưu hóa O1–O7 để sang bước sau.
```

- **Used in:** `analysis/ai_analysis.md`, `analysis/ai_session/`, Prompt090 trong log, AI-02 #31

---

## Prompt107 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:36 30/11/2026
- **Output received:** 21:37 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** Kiểm thư mục kết quả của phiên phân tích và ghi 2 prompt mới của phiên đó vào log
- **Prompt (verbatim):**

```text
kiểm tra các chỗ agent đã phân tích trong folder kết quả và dán các prompt vào log prompt cho bài tập này (gồm 2 prompt)
```

- **AI output (verbatim):**

```text
Bash Check the analysis folder and session transcripts for new activity
Bash List new prompts of the analysis session and read its own prompt log
Bash Extract all prompts of the analysis session into a scratch log and read prompts 2 and 3
Bash Check the analysis session's own prompt log against the saved files
Bash Log the two new prompts of the analysis session and commit at once
Bash Fill log fields, record follow-ups in ai_analysis.md, copy the session's log, commit
Bash Update AI-02 row 31 with the follow-up prompts, commit and push
Mình đã kiểm những gì agent phân tích làm thêm trong thư mục kết quả và ghi 2 prompt mới của nó vào log bài tập. Bản phân tích không bị thay đổi.

### Agent phân tích đã làm gì thêm trong `~/hw05-ai-analysis/output/`

Sau lần phân tích (Prompt090, 21:03–21:18), bạn gửi thêm 2 prompt:

| Prompt | Giờ | Agent đã làm |
| --- | --- | --- |
| "lưu kết quả này vào 1 file md" | 21:34 | Không tạo file mới; trả lời rằng `output/ai_analysis.md` đã có sẵn |
| "lưu 2 prompt đầu tiên, nguyên văn cả message và output vào 1 file md riêng" | 21:35 | Ghi file `output/prompt_log.md` (442 dòng) |

**Kết quả kiểm tra:**
- **`ai_analysis.md` không đổi:** sha256 vẫn như lúc mình chép vào repo, nên bản trong `analysis/ai_analysis.md` vẫn đúng nguyên văn.
- **`output/prompt_log.md` của agent khớp với bản gốc:**
  - Prompt 1 chứa đúng nguyên văn prompt bạn đã dán;
  - Output 1 chứa đúng toàn bộ `ai_analysis.md`, kèm dòng "Written for…";
  - Prompt 2 và Output 2 khớp transcript.
- **Hai điểm khác bản log của bài tập:**
  - File của agent bỏ các lệnh tool. Log của bài tập trích bằng script nên có đủ.
  - Phần Output 1 không đặt trong khối code, nên các tiêu đề của bản phân tích hiện ra như tiêu đề của chính file log. Chỉ ảnh hưởng hiển thị, không ảnh hưởng nội dung.
- Agent có ghi file nháp vào thư mục scratchpad riêng của phiên nó trong `/tmp`, nằm ngoài thư mục phân tích. Mình không thấy nó đọc file nào của repo.

### Đã ghi vào bài tập (đều đã push)

| Commit | Nội dung |
| --- | --- |
| `125db3a`, `3bbac66` | `prompt_log.md`: thêm **Prompt091** và **Prompt092** bằng script trên transcript, điền các trường bước / mục đích / nơi dùng |
| `8bb52cc` | `analysis/ai_analysis.md` §1: ghi 2 prompt sau và việc output không đổi. Chép file log của agent thành `analysis/ai_session/session_prompt_log.md`. §2 vẫn nguyên văn |
| `e794cc0` | AI-02 dòng #31: thêm 2 prompt này và kết quả kiểm |

Vậy phiên phân tích có tổng cộng 3 mục trong log bài tập: Prompt090 (bản phân tích), Prompt091 và Prompt092 (lưu file).

**Còn treo từ lần trước:**
- Có dịch §2 sang tiếng Việt không.
- Chuyển `scripts/make-task2-stats.sh` vào `scratch/`.

Bạn chốt hai việc này thì mình làm tiếp bước săn chỗ AI đọc sai.
```

- **Used in:** Prompt091–092 trong log, `analysis/ai_session/session_prompt_log.md`, `analysis/ai_analysis.md` §1

---

## Prompt108 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:49 30/11/2026
- **Output received:** 21:50 30/11/2026
- **Feature / step:** Task 2 – AI analysis
- **Purpose:** Không cần dịch §2; hỏi vì sao chuyển script lạ vào `scratch/`
- **Prompt (verbatim):**

```text
ko cần địch sang tiếng việt
tại sao lại cần chuyển scripts/make-task2-stats.sh vào scratch/
```

- **AI output (verbatim):**

```text
Edit /home/hg/source/software-testing/week05/analysis/ai_analysis.vi.md
Ok, không dịch. Mình đã ghi lựa chọn này vào bản đọc `ai_analysis.vi.md`. File đó không commit, nên không có commit nào.

### Vì sao nên chuyển `scripts/make-task2-stats.sh` vào `scratch/`

Không bắt buộc phải chuyển. Nhưng để nguyên trong `scripts/` có 3 rủi ro:

1. **Script sinh ra số liệu khác bản đã commit.** Nó tự nhận là cách "tạo lại" `analysis/stats/*.md`, nhưng thực tế cho ra nội dung khác:
   - Load tính theo cửa sổ 30 s, trong khi bản đã commit dùng 60 s;
   - Soak dùng các mốc thời gian riêng của nó.
   Ai chạy nó, dù là bạn hay một phiên khác, sẽ ghi đè lên số liệu mà bước săn lỗi đọc sai sắp trích dẫn. Khi đó con số trong file review không còn khớp với `analysis/stats/`.
2. **Dễ bị commit nhầm.** Nó là file chưa track nằm ngay trong thư mục của bài. Chỉ cần một phiên nào đó chạy `git add scripts/` hoặc `git add -A` là nó vào repo, và người chấm sẽ thấy một script không ai dùng, lại cho kết quả khác.
3. **Dễ lọt vào file zip nộp bài.** Nếu nén cả thư mục bài, file chưa commit vẫn bị nén theo.

**Vì sao chuyển chứ không xóa:** file chưa từng commit, xóa là mất hẳn. Nó có thể là việc dở của một phiên khác. `scratch/` đã nằm trong `.gitignore`, nên để ở đó thì vẫn còn file mà không ảnh hưởng gì tới bài.

**Các lựa chọn:**
- (a) **Chuyển vào `scratch/`**: an toàn nhất. Mình khuyên cách này.
- (b) Xóa hẳn: cũng được, vì bản số liệu đã commit đã ghi kèm lệnh cho từng phần, muốn tạo lại thì chạy lại lệnh đó.
- (c) Giữ và commit để làm công cụ tạo lại số liệu: chỉ hợp lý nếu sửa script cho ra **đúng** bản đã commit. Việc này tốn công mà không thêm gì cho bài.
- (d) Để nguyên: không sao, miễn là không ai chạy hay commit nó, và bạn nhớ bỏ nó ra trước khi nén bài.

Bạn chọn cách nào thì mình làm. Sau đó mình bắt đầu bước săn chỗ AI đọc sai.
```

- **Used in:** câu trả lời; `analysis/ai_analysis.vi.md`

---

## Prompt109 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 21:50 30/11/2026
- **Output received:** 21:58 30/11/2026
- **Feature / step:** Task 2 – săn chỗ AI đọc sai
- **Purpose:** Chuyển script lạ vào `scratch/`, rồi so mọi con số và nhận định của AI với `.jtl`, verdict các ngưỡng
- **Prompt (verbatim):**

```text
chọn (a), chuyển vào scratch rồi làm tiếp
```

- **AI output (verbatim):**

```text
Bash Move the unknown script to scratch and read the review template
The script is now in `scratch/task2-unknown/` and git status is clean. Next I'll read the AI's whole output to compare it with the statistics.
Read /home/hg/source/software-testing/week05/analysis/ai_analysis.md
Read /home/hg/source/software-testing/week05/analysis/ai_analysis.md
Read /home/hg/source/software-testing/week05/analysis/ai_analysis.md
The AI's analysis is very detailed. I'll compare its numbers with the statistics automatically, starting with the per-label tables of the 4 runs in §1.
Bash Read the structure of the statistics files
Bash Compare the AI's per-label tables with the script statistics
Bash Check the code lines the AI cited
Every line reference the AI cited points at the right code. Next I'll check the timing claims with `jtl_stats.py`: the state change at 76 s, the steady state, and the Spike phases.
Bash Check Load steady state, work before 76 s and the drop in Stress and Soak
The state-change claims hold up: drop at second 76 in both Stress and Soak, 18,287 / 18,268 requests before it, and a brief return at 85–87 s. Next are Spike and the Soak resources.
Bash Check the Spike phases and the Soak windows and resources
Bash Check the Soak CPU and memory claims by period
Bash Read RSS around the soak start and after the run
Bash Read Stress hold-window rows for labels 04, 06 and Total
Bash Recompute the 06 p99 of Stress step 5 with the nearest-rank method
Bash Count write requests in the control run and before the probe's drop
Bash Independently check Latency/Connect, the 01 clusters and reads waiting behind writes
Bash Read the AI's overlap script to see how it defined writes in flight
The AI's script groups writes in flight into buckets of 10, so bucket "0" means 0–9 writes in flight, not none. Next I'll check this with the AI's own grouping.
Bash Count Stress step 5 searches with zero vs fewer than 10 writes in flight
Bash Check the Soak CPU drop and the number of seeded products
Bash Count seeded products and read the student's Soak verdicts
Bash Check the RSS dip during the soak run
Bash Compare base-only and all-thread latency during the Spike burst
I've checked nearly every number in the AI's analysis. Next I'll save the checks that `jtl_stats.py` cannot do into a script, so the results can be reproduced, then write the review table.
Write /home/hg/source/software-testing/week05/analysis/review_checks.py
Bash Run the review checks script
Bash Find when RSS returned to 100 MB and read the step 5 row for 06
Now I'll write `analysis/ai_analysis_review.md` §1 (thresholds) and §2 (misreadings). §3 (optimizations) is left for the next step.
Write /home/hg/source/software-testing/week05/analysis/ai_analysis_review.md
The review file is written. Next I'll update its Vietnamese reading copy, `ai_analysis_review.vi.md`. `CLAUDE.md` requires keeping it in sync, and this is the copy you'll use to decide the verdicts.
Write /home/hg/source/software-testing/week05/analysis/ai_analysis_review.vi.md
Bash Commit and push the misreading review and its check script
Bash Check the current AI-02 totals and last rows
Bash Add AI-02 row 32, recount, commit and push
Bash Read the misreading-hunt rubric
The rubric asks that each kind of misreading be marked as found or not found. I'll add that line to the review file, plus one sentence on the bottleneck the AI named.
Bash Add the misreading-kind summary, commit and push
**Bước: Săn chỗ AI đọc sai** (cùng verdict cho các ngưỡng AI đề xuất)

Mình đã chuyển script lạ vào `scratch/task2-unknown/` và làm xong bước này. Số liệu thô AI tính khá chuẩn. Mình tìm được 9 chỗ cần sửa, chủ yếu nằm ở cách AI diễn giải, chỉ có một con số tính lệch đáng kể. Cả 9 dòng và 8 verdict ngưỡng đều là đề xuất, chờ bạn chốt.

**Kiểm những gì:**
- Mọi con số trong bảng §1 của AI (4 lần chạy × 8 dòng) so với `analysis/stats/`: số mẫu, lỗi, trung bình, max **khớp hết**.
- Mọi nhận định còn lại kiểm bằng `jtl_stats.py` (`--from/--to`, `--window 1/5/60`, `--resources`).
- Những gì script đó không tính được thì kiểm bằng script mới [review_checks.py](analysis/review_checks.py). Script này dùng thêm 2 log nháp `scratch/…`, chỉ có trên máy, không nộp.
- Mọi chỗ AI dẫn code đều đúng dòng.

### 9 chỗ AI đọc sai (`ai_analysis_review.md` §2, đề xuất)

| # | AI nói | Thực tế | Vì sao (đề xuất) |
| ---: | --- | --- | --- |
| 1 | Cách tính percentile của nó lệch report "khoảng 1 ms" | Lệch tới **72 ms** ở p99 (`06` bậc 5: 401 so với 473,24 ms) | model limitation |
| 2 | Tiêu đề "Stress: saturation at the first step" | Theo định nghĩa, bão hòa ở **bậc 2**; cú tụt trong bậc 1 là chậm dần theo thời gian | model limitation |
| 3 | Hệ thống chậm hẳn sau **~10k commit**; Load chạy ~21 phút cũng sẽ chậm | Lần đối chứng có **10 582** request ghi mà không đổi trạng thái; lần đo thử đổi sau **14 694** | data characteristic |
| 4 | "halves capacity" (742 → 150 req/s) | Thực ra giảm **≈ 80 %**, không phải một nửa | model limitation |
| 5 | "throughput falls 42 %" | Số "trước" có tính cả ramp-up; đúng là giảm **≈ 51 %** (275,2 → 134,0) | model limitation |
| 6 | 1 147 lần search bắt đầu khi "không có request ghi nào đang chạy" | 1 147 là nhóm có 0–9 request ghi đang chạy; thực tế không có cái nào là **807** | model limitation |
| 7 | RSS "phẳng 101–103 MB" | Bỏ sót cú tụt **102,6 → 64,6 MB** lúc 20:00:38 (swap gần đầy), nên con số "+3,4 MB giữ lại" không đọc được từ RSS | model limitation |
| 8 | "Maximum stable 133,8 req/s" | Con số đúng nhưng p95 là 249 ms; theo dự án thì không có cửa sổ nào ổn định | prompt quality |
| 9 | Throughput theo pha / theo label | Chia theo cửa sổ nên không so được với report; AI có ghi rõ cách tính | prompt quality |

Đáng chú ý nhất là **dòng 3**: đây là giả thuyết chính của AI về nguyên nhân, và nó cũng là lý do AI nới ngưỡng T1.

### Verdict ngưỡng (§1, đề xuất)

- **T1** (p95 ở tải dự kiến): quá lỏng, gấp 4–10 lần p95 của Load, và lý do dựa trên giả thuyết sai ở dòng 3.
- **T2** (p95 ở 20 thread): chỉ dùng làm mốc phát hiện chậm đi, vì nó lấy từ chính lần chạy nó chấm.
- **T3** (tỉ lệ lỗi), **T5** (năng lực duy trì): chấp nhận.
- **T4** (throughput ở 50 user): chấp nhận, nhưng ít ý nghĩa vì tải quá xa năng lực.
- **T6** (p95 ≤ 2 s ở 100 thread): chỉ dùng làm mốc "không gãy".
- **T7** (Spike): bác phần hồi phục, vì AI so với mức *sau* đợt tăng vọt, trong khi tiêu chí của bạn so với mức *trước* đợt.
- **T8** (tài nguyên): chấp nhận RSS và CPU; phần "tăng giữ lại" không đo được vì swap.

**Commit** (đã push):
- `d7be9bb`: §1–§2 và `review_checks.py`;
- `a214f33`: thêm danh sách các kiểu đọc sai đã tìm;
- `d073911`: AI-02 dòng #32.

Bản đọc tiếng Việt `ai_analysis_review.vi.md` đã cập nhật (không commit).

### Tự đánh giá

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Every number and every claim in the AI output was checked | 2 | bảng §1 so tự động; nhận định khác: 9 dòng + danh sách "Checked and correct" | – |
| Each correct value cites the raw file | 2 | mỗi dòng có lệnh `jtl_stats.py` hoặc mục của `review_checks.py` | – |
| The AI's thresholds have a verdict | 2 | T1–T8, so với số đo và tiêu chí trong `load.md`, `spike.md`, `soak.md` | – |
| "Why the AI was wrong" is left to the tester | 2 | mọi "Why" ghi `(proposed)` | bạn chốt |
| Every kind of misreading was looked for | 2 | dòng "Kinds of misreading looked for" | – |
| Human-only content is left to the human | 2 | verdict và "Why" đều là đề xuất | – |
| Commit and log follow the project rules | 2 | `[T2][review]` và `[forms]` tách riêng | – |

**Gate: passed**

### Bạn cần quyết định

1. **Verdict và "Why" của 9 dòng §2 và T1–T8.** Đây là phần chấm điểm của bạn, nên bạn phải chốt.
   - Nếu đồng ý hết, trả lời "đồng ý". Mình sẽ đổi "(proposed)" thành "Student" trong cả hai bảng, mỗi lần sửa của bạn là một commit riêng.
   - Hai chỗ đáng cân nhắc:
     - **Dòng 3**: mình đề xuất "data characteristic", vì AI không có các lần chạy tách được hai yếu tố. Nếu bạn cho rằng AI vội vàng kết luận từ chỉ 2 lần chạy cùng tốc độ thì chọn "model limitation".
     - **Dòng 9**: không phải lỗi. Mình giữ nó trong bảng để giải thích vì sao số throughput khác report. Nếu muốn bảng gọn, có thể chuyển nó sang danh sách "đã kiểm".
2. **Dùng log nháp làm bằng chứng.** Dòng 3 dựa vào 2 file `.jtl` trong `scratch/`, không nộp; số liệu của chúng đã ghi ở `spike.md` §4.1 và `soak.md` §4.1.
   - (a) Giữ như vậy.
   - (b) Commit 2 file đó vào `results/checks/` để người chấm tự chạy lại được.
   - **Khuyên (b):** hai file nhỏ (2,6 MB và 8 MB) mà làm dòng quan trọng nhất kiểm chứng được.

**Bước tiếp theo:** kiểm 7 đề xuất tối ưu hóa O1–O7, xếp mỗi cái vào khả thi / không áp dụng / ảo, kèm bằng chứng trong code và trong kết quả, ghi vào `ai_analysis_review.md` §3.
```

- **Used in:** `scratch/task2-unknown/`, `analysis/ai_analysis_review.md` §1–§2, `analysis/review_checks.py`; AI-02 #32

---

## Prompt110 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:01 30/11/2026
- **Output received:** 22:02 30/11/2026
- **Feature / step:** Task 2 – săn chỗ AI đọc sai
- **Purpose:** SV đồng ý các verdict và commit 2 log nháp làm bằng chứng
- **Prompt (verbatim):**

```text
tôi đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Find every reference to the two scratch logs
Bash Copy the two check-run logs into results/checks and update the references
Bash Commit the check-run logs and updated references
Next I'll write your decision into the review tables, as a separate commit: "(proposed)" becomes your verdict.
Bash Record the student's verdicts in the review, commit and push
Bash Update AI-02 row 32 with the decisions, commit and push
Mình đã ghi quyết định của bạn và commit 2 log nháp vào repo. Bước săn chỗ AI đọc sai đã xong, mọi thứ đã push.

**Đã làm** (mỗi phần một commit):

| Commit | Nội dung |
| --- | --- |
| `48a4afa` | Commit 2 log nháp vào **`results/checks/`**, giống hệt bản trong `scratch/` (đã so bằng `cmp`):<br>• `spike_base_only_control.jtl` (2,6 MB): chạy đối chứng chỉ tải nền, 10 582 request ghi mà không đổi trạng thái;<br>• `soak_load_level_probe.jtl` (8,1 MB): đo thử 20 thread, đổi trạng thái sau 14 694 request ghi.<br>Mình sửa đường dẫn tới hai file này trong `review_checks.py`, `ai_analysis_review.md`, `spike.md` §4.1 và `soak.md` §4.1. Chạy lại `review_checks.py` ra đúng các con số cũ |
| `d698b37` | Ghi quyết định của bạn vào review: bỏ "(proposed)" khỏi 8 verdict ngưỡng (T1–T8) và 9 dòng "Why" ở §2. Dòng 3 giữ "data characteristic", dòng 9 vẫn nằm trong bảng |
| `f32f09a` | AI-02 dòng #32: thêm quyết định của bạn và việc commit 2 log |

Bản đọc tiếng Việt `ai_analysis_review.vi.md` cũng đã cập nhật (không commit). Dòng #31 của AI-02 (bản phân tích của AI) vẫn để "chờ review". Mình sẽ đề xuất verdict cho dòng đó sau bước kiểm tối ưu hóa.

**Bước tiếp theo: kiểm 7 đề xuất tối ưu hóa O1–O7** → `ai_analysis_review.md` §3.
- Mỗi đề xuất được xếp vào một loại: khả thi, không áp dụng, hoặc ảo.
- Mỗi cái kèm bằng chứng trong code (`server.js`, `database.js`) và trong kết quả đo.

Bạn nói "làm tiếp" là mình bắt đầu.
```

- **Used in:** `results/checks/`, `analysis/ai_analysis_review.md` §1–§2; AI-02 #32

---

## Prompt111 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:04 30/11/2026
- **Output received:** 22:17 30/11/2026
- **Feature / step:** Task 2 – kiểm tối ưu hóa
- **Purpose:** Phân loại O1–O7, R1–R3, chạy kiểm WAL theo cặp
- **Prompt (verbatim):**

```text
ok tiếp đi
```

- **AI output (verbatim):**

```text
Bash Read the optimisation rubric and the SQLite defaults of the bundled driver
Bash Check port 3000 and prepare a scratch backend copy for the WAL test
Bash Apply the AI's O1 change to the scratch backend copy only
Bash Run the soak plan for 180 s against the WAL copy of the backend
Bash Prepare plain and WAL backend copies on the real disk
Bash Run the plain and WAL backends back to back on the real disk, 180 s each
Bash Compare throughput, p95, CPU and disk of the plain and WAL runs
Bash Check the test log sizes and the login code before the UPDATE
Bash Write the optimisation check into the review file
Next I'll update §3 of the Vietnamese copy.
Bash Update the Vietnamese copy and commit the optimisation check
Bash Add AI-02 row 33, recount, commit and push
**Bước: Kiểm các đề xuất tối ưu hóa** (`ai_analysis_review.md` §3)

Không đề xuất nào là ảo. O1 (bật WAL) đã được kiểm bằng một lần chạy thật và cho hiệu quả rõ. Mọi phân loại dưới đây là đề xuất, chờ bạn chốt.

### Đã kiểm những gì

**1. Thiết lập SQLite thực tế.** AI không kiểm được phần này nên mình đọc trực tiếp từ driver đi kèm (`sqlite3` 6.0.1, SQLite 3.46.1):
- `journal_mode` = `delete`, `synchronous` = FULL, cache ≈ 2 MB: đúng như AI giả định;
- `busy_timeout` mặc định **1000 ms**: AI cho là không có.

**2. Lần chạy kiểm O1.**
- Hai bản chép backend: một bản giữ nguyên, một bản chỉ thêm 3 dòng `PRAGMA` của O1.
- Mỗi bản chạy plan Soak trong 180 s, lần lượt, trên cùng ổ đĩa thật.
- Lần chạy đầu mình đặt nhầm trên `/tmp`, mà `/tmp` là RAM nên fsync gần như không tốn gì; kết quả đó bị bỏ và chạy lại trên `/home`.

| | Bản giữ nguyên | Bản có WAL |
| --- | --- | --- |
| Tụt sang trạng thái chậm | **giây 121**, còn ≈ 124–130 req/s, p95 ≈ 261–266 ms | **không tụt**, giữ 258–266 req/s |
| p95 các label ghi (`01` / `02` / `07`) | 317 / 197 / 213 ms | 19 / 14 / 16 ms |
| Ghi đĩa | ≈ 7,0 MB/s | ≈ 1,1 MB/s |

Bản WAL đã nhận gần đủ tải mà 20 thread gửi, nên mức trần mới chưa chạm tới và chưa đo được.

### Phân loại (đề xuất)

| # | Đề xuất của AI | Phân loại | Điểm chính |
| --- | --- | --- | --- |
| O1 | WAL + `synchronous=NORMAL` | **Khả thi, đã xác nhận** | Nhắm đúng các label chậm; con số "700–1000 req/s" của AI vẫn chỉ là ước lượng |
| O2 | Bỏ `UPDATE` thừa khi login | **Khả thi**, mức lợi chưa đo | Hành vi giữ nguyên (khóa hết hạn vẫn được xóa) |
| O3 | Gộp forgot-password thành một lệnh | **Khả thi, có thay đổi hành vi** | `email` không unique, nên mã sẽ được gán cho mọi dòng trùng e-mail |
| O4 | Thêm connection chỉ đọc, chỉ khi đã có WAL | **Khả thi khi đi cùng O1**; một lý do sai | AI nói không có `busy_timeout`, thực ra mặc định 1000 ms; kết luận vẫn đúng |
| O5 | Xóa giỏ sau checkout | **Khả thi**, nhưng không sửa label nào chậm | Lỗi giống HW04 BUG-13 |
| O6 | Index `users(email)` | **Không áp dụng** cho vấn đề đã đo | Bảng chỉ có 102 dòng |
| O7 | Tham số hóa câu search | **Không áp dụng** như một tối ưu hiệu năng | Đây là sửa lỗ hổng SQL injection |
| R1–R3 | Các thay đổi AI tự bác (thread pool, cache, cluster) | **Bác đúng** | R3 thêm một lý do: giỏ nằm trong bộ nhớ của từng process |

**Commit** (đã push):
- `8582dbe`: `[T2][optimize]` §3;
- `d0792c4`: AI-02 dòng #33.

Bản tiếng Việt `ai_analysis_review.vi.md` đã cập nhật (không commit).

### Tự đánh giá

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Every proposal is classified | 2 | O1–O7 và R1–R3 đều có phân loại, ghi `(proposed)` | bạn chốt |
| Each classification has evidence | 2 | `file:line` cho mỗi dòng; p95 theo label; lần chạy kiểm O1 | – |
| The expected effect is tied to the slow endpoint | 2 | đoạn đầu §3 nêu các label chậm; O5–O7 ghi rõ không nhắm label chậm | – |
| Human-only content is left to the human | 2 | mọi phân loại là đề xuất | – |
| Commit and log follow the project rules | 2 | `[T2][optimize]` và `[forms]` tách riêng | – |

**Gate: passed**

### Bạn cần quyết định

1. **Phân loại O1–O7 và R1–R3.** Đây là phần chấm điểm của bạn. **Khuyên giữ như trên.**
2. **Có commit 2 log của lần chạy kiểm O1 không.** Hai log (4,7 MB và 6,2 MB) hiện ở `scratch/o1-wal-test/`, không nộp.
   - (a) Giữ trong `scratch/`.
   - (b) Commit vào `results/checks/`, kèm đoạn diff 3 dòng `PRAGMA`.
   - **Khuyên (b)**, giống cách đã làm với 2 log ở bước trước, để người chấm tự kiểm được phân loại O1.
3. **Verdict cho AI-02 dòng #31** (bản phân tích của AI).
   - Các phương án: VALID / **INCOMPLETE** / INVALID.
   - **Khuyên INCOMPLETE** (chấp nhận sau khi sửa): số liệu thô đúng và các đề xuất tối ưu tốt, nhưng có 9 chỗ đọc sai, trong đó có giả thuyết nguyên nhân chính ("~10k commit") và hai ngưỡng (T1, phần hồi phục của T7).

**Bước tiếp theo:** sau khi bạn chốt, mình ghi quyết định vào review và AI-02. Khi đó Task 2 xong và có thể sang Task 3 (đề xuất kiểm thử hiệu năng liên tục).
```

- **Used in:** `analysis/ai_analysis_review.md` §3; AI-02 #33

---

## Prompt112 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:18 30/11/2026
- **Output received:** 22:20 30/11/2026
- **Feature / step:** Task 2 – kiểm tối ưu hóa
- **Purpose:** SV đồng ý phân loại, commit log lần chạy kiểm WAL, verdict INCOMPLETE cho bản phân tích của AI
- **Prompt (verbatim):**

```text
tôi đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Copy the O1 check-run logs and the 3-line diff into results/checks
Bash Point the review to the committed O1 logs, commit and push
Next I'll record your decision: the classifications in §3, then AI-02.
Bash Record the classifications, set the AI analysis verdict in AI-02, commit and push
Bash Fix the AI-02 totals and the commit reference, commit and push
Bash Verify the AI-02 totals match the rows
Task 2 đã xong cả ba bước: lưu bản phân tích của AI, săn chỗ AI đọc sai, kiểm các đề xuất tối ưu hóa. Mọi quyết định của bạn đã được ghi lại và push.

| Commit | Nội dung |
| --- | --- |
| `3661f8c` | Commit 2 log của lần chạy kiểm O1 vào `results/checks/` (`o1_plain_backend.jtl`, `o1_wal_backend.jtl`), giống hệt bản trong `scratch/` (đã so bằng `cmp`). Kèm `o1_wal_database.diff`, ghi đúng 3 dòng `PRAGMA` đã thêm. §3 của review giờ trỏ tới các file này |
| `8d1b4ab` | §3: ghi rằng bạn giữ nguyên các phân loại O1–O7 và R1–R3 |
| `a666ed6` | AI-02: dòng #31 (bản phân tích của AI) chốt **INCOMPLETE**, kèm lý do; dòng #33 ghi quyết định của bạn |
| `7b425d2` | AI-02: sửa bảng tổng cho khớp số dòng thực tế |

**Về bảng tổng AI-02:** trong lúc mình làm, một phiên khác đã thêm dòng #34 (chỉnh video Task 1), nên bảng tổng lệch một dòng. Mình đã đếm lại từ các dòng: **46 artifact, VALID 37, INVALID 1, INCOMPLETE 8**, đúng với số đếm thực tế.

Bản tiếng Việt `ai_analysis_review.vi.md` cũng đã cập nhật (không commit). Working tree sạch.

**Bước tiếp theo: Task 3**, đề xuất mô hình kiểm thử hiệu năng liên tục:
- theo dõi các commit của SUT;
- quyết định khi nào cần chạy test hiệu năng;
- báo khi p95 chậm đi;
- kèm sơ đồ luồng và phần bàn về đánh đổi (chi phí, báo động nhầm).

Bạn nói "làm tiếp" thì mình bắt đầu.
```

- **Used in:** `results/checks/o1_*`, review §3; AI-02 #31, #33

---

## Prompt113 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:24 30/11/2026
- **Output received:** 22:28 30/11/2026
- **Feature / step:** Task 3 – đề xuất CI hiệu năng
- **Purpose:** Viết mô hình kiểm thử hiệu năng liên tục và sơ đồ Mermaid
- **Prompt (verbatim):**

```text
ok tiếp đi
```

- **AI output (verbatim):**

```text
Bash Find the Task 3 plan, file location and conventions
Bash Read the report structure and its §8 placeholder
Bash Read the report header, criteria, results sections and the SUT layout
Bash Look at the SUT's commit history and which folders change
Read /home/hg/source/software-testing/week05/HW05_Report.md
Edit /home/hg/source/software-testing/week05/HW05_Report.md
Bash Replace references to empty report sections with the source files
Bash Commit and push the Task 3 proposal
Next comes the Mermaid flowchart, as its own commit. I'll put it right at the top of §8.
Edit /home/hg/source/software-testing/week05/HW05_Report.md
Bash Check whether a Mermaid renderer is available to validate the chart
There is no Mermaid renderer on this machine to test the chart. To be safe, I'll wrap every node label in quotes, so characters like `:`, `>`, `×`, `+` and `/` cannot break the syntax.
Bash Quote every Mermaid node and edge label
Bash Commit the flowchart and mark the Task 3 step done in PLAN.md
Bash Check the latest AI-02 rows and totals before adding Task 3
Bash Add AI-02 row 35 for Task 3, recount, commit and push
Mình đã viết xong đề xuất Task 3 vào [HW05_Report.md](HW05_Report.md) §8, kèm sơ đồ luồng, và đã push.

**Nội dung §8**

| Mục | Nội dung chính |
| --- | --- |
| 8.1 Theo dõi gì, khi nào chạy | Theo dõi repo SUT: PR, merge vào main, và một lần mỗi đêm. Đổi `backend/server.js`, `database.js`, file package của backend, plan hay dữ liệu test thì chạy; chỉ đổi frontend hay tài liệu thì bỏ qua. Có thêm nhãn `perf: full` / `perf: skip` để người ép chạy hoặc bỏ. Luôn chạy **cả workflow**, vì 7 request dùng chung một connection SQLite nên đổi một handler có thể làm chậm mọi label |
| 8.2 Ba tầng chạy | **PR:** plan Load (350 s) cộng một lần chạy ngắn dồn lệnh ghi, gọi là probe ghi: plan Soak trong 180 s, vì trạng thái chậm luôn bắt đầu ở giây 75–121.<br>**Main:** đủ 4 plan.<br>**Nightly:** chạy tầng PR hai lần trên cùng một commit (A/A) để đo độ ồn của máy |
| 8.3 So với baseline | Mỗi commit chạy theo cặp với commit baseline, trên một máy riêng, backend khởi động mới trước mỗi lần. Lý do: cùng một plan trên cùng máy cho p95 7 ms lúc 19:57 nhưng 39–52 ms lúc 22:08. Số liệu lấy từ `jtl_stats.py`, không lấy từ AI. Báo hồi quy khi có lỗi, khi p95 vượt ngưỡng, hoặc khi probe tụt sớm hơn. Chạy lại một lần để xác nhận trước khi báo fail. Commit nhanh hẳn lên cũng được báo, để người chốt baseline mới |
| 8.4 Báo kết quả | Bình luận trên PR kèm bảng so sánh; hồi quy trên main thì mở issue `kind: performance`. AI chỉ viết phần giải thích, việc đạt hay không do số liệu quyết định, vì Task 2 cho thấy AI đọc sai 9 chỗ |
| 8.5 Đánh đổi | Chi phí máy chạy: khoảng 20 phút mỗi PR backend, 66 phút mỗi lần merge, 20 phút mỗi đêm. Ngoài ra: báo động nhầm, bỏ sót hồi quy, kích hoạt sai, điểm mù của mô hình đóng, bảo mật máy chạy |
| Sơ đồ | Sơ đồ Mermaid ở đầu §8 |

**Commit:** `5999fc0` (đề xuất), `49de5fa` (sơ đồ, kèm đánh dấu xong bước này trong `PLAN.md`), `c288fa5` (AI-02 dòng #35).

**Tự đánh giá**

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | chỉ §8, `PLAN.md` và AI-02 thay đổi | – |
| Human-only content is left to the human | 2 | các ngưỡng không có nguồn đều ghi **(assumption)** | bạn chốt |
| Commit and log follow the project rules | 2 | `[T3][proposal]`, `[T3][flowchart]`, `[forms]` tách riêng | – |
| Open points are questions | 2 | xem phần dưới | – |

Bảng trên chỉ chấm theo rubric chung, vì skill không có rubric riêng cho Task 3. **Gate: passed**

**Bạn cần quyết định / kiểm tra**

1. **Các ngưỡng đánh dấu giả định.** Không có nguồn nào cho các con số này, nên bạn là người quyết định:
   - p95 vượt max(1,5 × baseline, baseline + 5 ms);
   - probe tụt sớm hơn 30 s, hoặc mức duy trì thấp hơn 10 %;
   - xu hướng RSS gấp đôi baseline.

   Mức +5 ms có lý do: p95 của Load chỉ 2–6 ms và mẫu làm tròn tới 1 ms, nên chỉ dùng tỉ lệ thì 2 → 3 ms đã bị báo. **Khuyên giữ** các con số này và ghi vào phần giới hạn của report. Bản thân đề xuất đã nói sẽ thay hệ số 1,5 bằng độ ồn đo được sau một tháng chạy nightly.
2. **Kiểm sơ đồ hiển thị.** Máy không có công cụ render Mermaid nên mình chưa xem được kết quả. Mình đã đặt mọi nhãn trong ngoặc kép để tránh lỗi cú pháp. Bạn mở `HW05_Report.md` trên GitHub, hoặc dùng chế độ preview Mermaid của VS Code, để xem sơ đồ hiện đúng chưa.
3. **Có thêm một file workflow CI mẫu (GitHub Actions YAML) không?** Đề không bắt buộc, chỉ cần mô hình, sơ đồ và phần đánh đổi. **Khuyên không thêm**, trừ khi bạn muốn phần "Disrupt" cụ thể hơn.

**Bước tiếp theo** (theo `PLAN.md`): ghép các mục còn trống của report (§2–§7: tiêu chí, kết quả, ngưỡng chịu tải, tóm tắt Task 2) từ các file design và analysis. Sau đó là Giai đoạn 6: hoàn thiện 2 skill và quay video skill.
```

- **Used in:** `HW05_Report.md` §8, `PLAN.md`; AI-02 #35

---

## Prompt114 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:41 30/11/2026
- **Output received:** 22:42 30/11/2026
- **Feature / step:** Task 3 – đề xuất CI hiệu năng
- **Purpose:** SV giữ các ngưỡng giả định, không thêm file CI
- **Prompt (verbatim):**

```text
tôi đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Find a limitations section in the report
Report chưa có mục giới hạn riêng. Mình thêm mục §8.6 liệt kê các giả định của đề xuất và quyết định của bạn.
Bash Add §8.6, update AI-02 row 35, commit and push both
Mình đã ghi quyết định của bạn vào report. Task 3 xong, mọi thay đổi đã push.

- **`HW05_Report.md` §8.6 – Assumptions and limitations of the proposal** (`af1e03d`):
  - Một bảng 4 giả định, mỗi dòng ghi giá trị, lý do chọn, và cách thay bằng số đo sau này:
    - ngưỡng p95: max(1,5 × base, base + 5 ms);
    - probe: tụt sớm hơn 30 s hoặc mức duy trì thấp hơn 10 %;
    - xu hướng RSS gấp đôi baseline;
    - chạy lại xác nhận một lần.
  - Thêm 3 giới hạn: đây chỉ là đề xuất, không nộp file workflow CI; các tầng được tính từ máy laptop mà JMeter và backend dùng chung; sơ đồ chưa render thử trên máy.
- **AI-02 dòng #35** (`cd6103f`): ghi các quyết định trên.

**Bạn cần làm:** mở `HW05_Report.md` trên GitHub để xem sơ đồ Mermaid ở đầu §8 có hiện đúng không. Nếu lỗi, báo mình để sửa.

**Bước tiếp theo** (theo `PLAN.md`): điền các mục còn trống của report từ các file design và analysis đã chốt:
- §2 tiêu chí;
- §3 plan và bảng "AI sai gì";
- §5 kết quả;
- §6 ngưỡng chịu tải;
- §7 tóm tắt Task 2.

Sau đó là Giai đoạn 6: hoàn thiện 2 skill và quay video skill. Bạn nói "làm tiếp" thì mình bắt đầu với report.
```

- **Used in:** `HW05_Report.md` §8.6; AI-02 #35

---

## Prompt115 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:43 30/11/2026
- **Output received:** 22:48 30/11/2026
- **Feature / step:** Report – ghép report
- **Purpose:** Điền các mục còn trống của report từ các file design và analysis, bảng bằng chứng cho AI Critique
- **Prompt (verbatim):**

```text
ok tiếp đi
```

- **AI output (verbatim):**

```text
Skill
Bash Read the report up to §8
Bash Read the report tail and the workflow design file
Bash Read the Load criteria and baseline sections
Bash Read the Load profile, review table and official run sections
Bash Read the Spike official run and verdicts
Bash Read the Soak official run and verdicts
Bash Check the bug report, video links, evidence files and Stress criteria
Bash List the review-table rows of the four design files
Bash Build the §5 per-label results table from the statistics and the raw logs
Bash Fix the thousands separators in the results table
Bash Read the fix column of the review tables
Bash Fill report §2 and §3 from the design files
Bash Check which CSV columns feed the cart and checkout requests
Bash Fix the data column and commit §2–§3
§2–§3 đã commit (`5c99f91`). Giờ mình điền §4 (thực thi và bằng chứng), §5 (kết quả theo label) và §6 (ngưỡng chịu tải).
Bash Fill report §4–§6 from the run records and statistics
Bash Check whether the student confirmed the Load verdict
Bash Mark the Load verdict as proposed and commit §4–§6
Mình viết tiếp §7 (tóm tắt Task 2), §9, §10 và §12. Trước đó cần xem `AI_Critique.md`, `skills/README.md` và phần video trong README.
Bash Read the AI critique file, the skills list and the README video part
Bash List tracked top-level files and folders for the submission table
Mình đã đủ dữ liệu. Giờ mình viết §7, §9, §10, §12.
Bash Fill report §7 and §9–§12, commit and push
Bash Read the rest of the AI critique template
Bash Add the AI critique evidence sheet, commit and push
Bash Read the report-writing rubric criteria
Bash Add the AI-02 row for the report assembly, recount, commit and push
Report đã được ghép xong: §2–§7 và §9–§12 điền từ các file design, statistics và review đã chốt. §1 và §8 có từ trước. Mọi thay đổi đã push.

| Commit | Mục |
| --- | --- |
| `5c99f91` | **§2:** bảng 7 bước W6 (nhãn, endpoint, nhóm, dữ liệu CSV) và tiêu chí của 4 kịch bản.<br>**§3:** bảng 4 plan, tóm tắt bảng "AI sai gì" của từng plan (Load 8, Stress 1, Spike 4, Soak 2 dòng), §3.5 khóa tài khoản (403 = 0 ở cả 4 lần chạy) |
| `50e1a60` | **§4:** lệnh, giờ chạy, số dòng `.jtl`, report, ảnh của từng lần chạy.<br>**§5:** bảng 32 dòng theo label lấy từ `analysis/stats/`, cột Latency trung bình tính từ `.jtl`, bảng theo bậc của Stress và cách đọc từng kịch bản.<br>**§6:** ngưỡng chịu tải gồm 3 kết quả (tụt ở giây 75; 275,2 req/s trước đó; duy trì 134,0 req/s, p95 249 ms), bộ nhớ 108,6 MB tăng +0,55 MB/phút, CPU, và các giới hạn |
| `c98448e` | **§7:** tóm tắt Task 2 (T1–T8, 9 chỗ đọc sai, O1–O7 và R1–R3).<br>**§9:** 3 ứng viên bug.<br>**§10:** video và 4 skill.<br>**§12:** bảng nội dung nộp bài |
| `575c377` | `AI_Critique.md`: mục **Critique** để trống cho bạn viết; mục **Evidence** (xóa trước khi nộp) gom bằng chứng cho 3 câu hỏi |
| `e3da6f4` | AI-02 dòng #36; bảng tổng khớp **48 dòng: VALID 39, INVALID 1, INCOMPLETE 8** |

**Tự đánh giá** (chỉ các tiêu chí dùng được cho HW05; các tiêu chí đếm test case của HW02 là N/A)

| ID | Score | Evidence | Action |
| --- | --- | --- | --- |
| REP-5 Report tóm tắt, có link mọi file nộp | 2 | §2–§7 dẫn link các file design và analysis; §12 có bảng nội dung nộp | – |
| REP-4 README đủ mục | 0 | README §2–§3 còn trống, mình chưa sửa ở bước này | bước tiếp theo |
| AUD-1/2/3/6 AI-02 | 2 | dòng #36 có đủ cột; tổng 48 khớp số dòng | – |
| AUD-7 Phần chỉ SV làm | 2 | AI-02 §5–§6 không đụng tới | – |
| CRI-1 Đoạn critique không do AI viết | 2 | mục Critique để trống | bạn viết |
| CRI-2 Bằng chứng đủ 3 câu hỏi | 1 | câu 1–2 có ID và nguyên nhân; câu 3 để bạn tự điền | bạn điền |
| CRI-3 Điểm tự chấm | 2 | không đụng tới | – |

**Gate: blocked by REP-4** (README chưa cập nhật)

**Bạn cần quyết định hoặc tự làm**
1. **Verdict của Load**: `load.md` §5 vẫn ghi là đề xuất ("Load passes"), nên report cũng ghi đề xuất. **Khuyên xác nhận "passes"**: 0 lỗi, mọi p95 đều trong 2 × `p95_base`.
2. **Bug (§9)**: có 3 ứng viên.
   - Đường ghi SQLite chậm hẳn: issue `kind: performance` mới.
   - Giỏ hàng không bao giờ được xóa: bình luận vào issue cũ #14 / BUG-13 kèm bằng chứng HW05.
   - Search nối chuỗi SQL: đây là lỗi bảo mật, không phải hiệu năng; kiểm xem nhóm đã có issue chưa.

   **Khuyên báo 2 cái đầu.** Việc này thuộc bước "Bug" của `PLAN.md`; phải được bạn đồng ý mới đăng lên repo nhóm.
3. **Link video và độ dài (§10)**: bạn dán khi đã upload.
4. **Đoạn AI Critique** (200–300 chữ): bạn tự viết vào `AI_Critique.md`, dùng mục Evidence, rồi xóa mục đó trước khi nộp.

**Bước tiếp theo:** cập nhật `README.md`: bảng 4 plan, ngưỡng chịu tải, skill, và đổi các dòng "to be written" thành link tới skill. Sau đó là bước Bug, nếu bạn chốt mục 2.
```

- **Used in:** `HW05_Report.md` §2–§7, §9–§12, `AI_Critique.md`; AI-02 #36

---

## Prompt116 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:14 30/11/2026
- **Output received:** 23:15 30/11/2026
- **Feature / step:** Report – ghép report
- **Purpose:** SV chốt Load đạt, báo 2 bug đầu; cập nhật README
- **Prompt (verbatim):**

```text
tôi đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Bash Read the current README
Mình làm 3 việc theo thứ tự: chốt verdict Load, ghi quyết định về bug vào report, rồi cập nhật README.
Bash Record the Load verdict and the bug decision, commit and push
Bash Fill the README summary, threshold and skill links, commit and push
Bash Update AI-02 row 36, commit and push
Mình đã ghi các quyết định của bạn và cập nhật README; mọi thứ đã push.

| Commit | Nội dung |
| --- | --- |
| `b8ddfd3` | `load.md` §5: ghi verdict **Load đạt** là của bạn (trước đó ghi "đề xuất") |
| `b2fb4d0` | Report: §5 đổi verdict Load cho khớp. §9 ghi quyết định báo **2 bug**: một issue hiệu năng mới về đường ghi SQLite, và một bình luận bằng chứng HW05 vào issue giỏ hàng có sẵn #14. Lỗi search không báo trong HW05, trừ khi nhóm chưa có issue nào cho nó |
| `202808b` | `README.md`:<br>• bảng 4 plan (plan, report view, cấu hình tải, tổng số mẫu, lỗi, avg, p95, throughput), số lấy từ `jtl_stats.py` và khớp HTML report;<br>• verdict từng kịch bản;<br>• ngưỡng chịu tải;<br>• link 2 skill thay cho dòng "to be written";<br>• cập nhật bảng nội dung nộp (`results/checks/`, `analysis/ai_session/`) |
| `b0157e0` | AI-02 dòng #36: thêm các quyết định trên |

Working tree sạch.

**Chỗ còn để trống, chờ bạn:**
- link và độ dài 2 video (report §10, README);
- link GitHub Issues: điền sau khi báo bug;
- đoạn AI Critique trong `AI_Critique.md`;
- cột điểm tự chấm ở README §4.

**Bước tiếp theo: bước Bug.** Mình soạn nội dung theo đúng template và nhãn của README nhóm (mục 7.4):
- một issue mới `[23120046][FR-xx][API][Stress] …` có nhãn `kind: performance`, kèm bằng chứng từ Stress, Spike, Soak và lần chạy kiểm WAL;
- một bình luận cho issue #14, kèm bằng chứng bộ nhớ từ Soak.

Mình cũng ghi 2 mục này vào `bugs/BUG_REPORT.md`. Đăng lên repo nhóm là thao tác ra bên ngoài, nên mình sẽ gửi bản nháp cho bạn duyệt trước rồi mới đăng bằng tài khoản `thhuon`.
```

- **Used in:** `load.md` §5, `HW05_Report.md` §5, §9, `README.md`; AI-02 #36

---

## Prompt117 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:16 30/11/2026
- **Output received:** 23:20 30/11/2026
- **Feature / step:** T1 – bug
- **Purpose:** Soạn issue hiệu năng PERF-01 và bình luận HW05 cho issue #14, chưa đăng
- **Prompt (verbatim):**

```text
ok tiếp đi
```

- **AI output (verbatim):**

```text
Skill
Bash Read the bug report template, the project bug rules and the gh account
Bash Fetch the group repo README and list its sections
Bash Read the group README issue rules and the HW05 section
Bash Read the feature/workflow allocation and list existing HW05 issues
Bash Search for duplicate performance issues and read issue 14 with its comments
Bash Look for performance requirements and the FR-03 / FR-08 text in the SRS
Bash Read the group's Bug report template fields and existing labels
Bash Find the .jtl line numbers around the drop in Stress and Soak
Bash Write the draft issue body and the issue 14 comment
Giờ mình ghi 2 mục này vào `bugs/BUG_REPORT.md`.
Bash Add the two entries to BUG_REPORT.md and commit with the drafts
Bash Change the draft issue title to the Soak values, commit and push
Bash Add the AI-02 row for the bug drafts, recount, commit and push
**Bước: Bug** — bản nháp đã xong, **chưa đăng gì lên repo nhóm**. Bạn duyệt xong thì mình đăng.

Mình đã đọc README nhóm (mục 4, 7.4), template "Bug report" và danh sách nhãn của repo nhóm:
- **Chưa có issue HW05 nào**, nên issue hiệu năng sẽ là issue mới.
- **#14** (giỏ hàng) là issue của bạn, đang mở, đã có một bình luận HW04.

### 1. Issue mới PERF-01 ([bugs/issues/PERF-01.md](bugs/issues/PERF-01.md))

**Tiêu đề:** `[23120046][FR-03][API][Soak] Throughput halves (275 → 134 req/s) and p95 rises from 7 to 249 ms after 75 s at 20 threads, with no error (SQLite write path)`

**Nhãn:** `severity: low`, `pool: A`, `platform: api`, `scenario: stress`, `scenario: spike`, `scenario: soak`, `hw: HW05`, `kind: performance` (nhãn `bug` do template tự gắn). Mọi nhãn đều đã có sẵn trên repo.

**Nội dung**, theo đúng các ô của template:
- **Feature:** FR-03 (pool A của bạn), vì forgot/reset password là hai endpoint chậm nhất; ghi chú rằng mọi endpoint của W6 đều bị ảnh hưởng.
- **Tái hiện:** khởi động backend mới, chạy plan Soak 180 s, rồi chạy `jtl_stats.py --window 5`.
- **Mong đợi:** SRS không có yêu cầu hiệu năng, nên ghi ngưỡng đã đặt trong thiết kế test: p95 ≤ 100 ms và 0 lỗi ở tải ổn định tối đa.
- **Thực tế:** số liệu của Stress, Spike, Soak, kèm dòng `.jtl` (từ khoảng dòng 18 118 và 18 107); lần chạy kiểm WAL; nguyên nhân trong code (`database.js:5`, không có `PRAGMA`).
- **Link:** tới plan, data, log và report trong repo công khai của bạn.

### 2. Bình luận cho #14 ([bugs/issues/14-comment.md](bugs/issues/14-comment.md))

"HW05 – Soak": plan, số thread, giờ chạy; 18 359 lần add-to-cart, giỏ không bao giờ được xóa (`server.js:292–293`); RSS lên tối đa 108,6 MB, tăng +0,55 MB/phút; không ảnh hưởng độ trễ.

`BUG_REPORT.md` có thêm 2 dòng tổng quan và 2 mục chi tiết; dòng Count ghi 1 bug (#14 đã có) và 1 issue hiệu năng.

**Commit** (đã push): `a1b8174`, `cfaf514` (đổi tiêu đề sang số liệu của Soak), `fc4dd66` (AI-02 dòng #37; tổng 49 dòng, khớp số dòng thực tế).

### Bạn cần quyết định

1. **Mức độ của PERF-01.**
   - **Khuyên giữ Low**: không có response lỗi, không mất dữ liệu, Load vẫn đạt; chỉ chậm khi tải gấp khoảng 19 lần mức dự kiến.
   - Nếu bạn xem việc năng lực thực chỉ còn một nửa là sai chức năng ở tải cao thì chọn Medium.
   - Priority mình đề xuất Medium.
2. **Có đăng không.** Nếu đồng ý, mình sẽ:
   - kiểm tra trùng lần nữa;
   - chạy `gh issue create` với tài khoản `thhuon`, nhãn như trên, tự gán cho bạn;
   - chạy `gh issue comment 14`;
   - ghi số issue vào `BUG_REPORT.md`, rồi xóa thư mục `bugs/issues/` trong một commit riêng.
3. **Phần bạn làm sau khi đăng** (`gh` không tải ảnh lên được):
   - kéo ảnh vào issue: `evidence/soak/official_run_drop_jmeter_htop.png`, `evidence/stress/official_run_step5_jmeter_htop.png`, `evidence/stress/html_report_dashboard.png`;
   - kéo ảnh vào bình luận #14: `evidence/soak/official_run_after_drop_jmeter_htop.png`;
   - chụp trang Issues lọc theo `label:"hw: HW05"` và chụp issue #14, lưu vào `bugs/screenshots/` làm bằng chứng nộp bài.

Bạn trả lời "đăng" (kèm mức độ nếu muốn đổi) thì mình làm.
```

- **Used in:** `bugs/BUG_REPORT.md`, `bugs/issues/` (đã xóa sau khi đăng); AI-02 #37

---

## Prompt118 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:30 30/11/2026
- **Output received:** 23:32 30/11/2026
- **Feature / step:** T1 – bug
- **Purpose:** Đăng issue #119 và bình luận #14 lên repo nhóm
- **Prompt (verbatim):**

```text
đăng đi
```

- **AI output (verbatim):**

```text
Bash Confirm the gh account and check for duplicate issues
Không có issue trùng: #57 khớp chữ "SQLite" nhưng là lỗi giao diện Admin, không liên quan. Mình đăng issue với tài khoản `thhuon`.
Bash Create the PERF-01 issue on the group repo
Bash Post the HW05 comment on issue 14 and verify issue 119
Issue **#119** đã đăng, đủ 9 nhãn, đã tự gán cho bạn; bình luận #14 cũng đã đăng. Giờ mình ghi số issue vào `BUG_REPORT.md`, report và README.
Bash Record the issue numbers, then delete the drafts in a separate commit
Bash Update AI-02 row 37 with the filing, commit and push
Có một việc còn sót: bản đọc tiếng Việt `bugs/BUG_REPORT.vi.md` phải cập nhật cùng lúc với bản tiếng Anh (quy tắc của `CLAUDE.md`). Mình xem file đó trước.
Bash Read the Vietnamese copy of the bug report
Bash Sync the Vietnamese bug report copy
Mình đã đăng cả hai lên repo nhóm bằng tài khoản `thhuon`, sau khi kiểm tra lại không có issue trùng.

- **Issue mới [#119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119):** `[23120046][FR-03][API][Soak] Throughput halves (275 → 134 req/s) and p95 rises from 7 to 249 ms after 75 s at 20 threads, with no error (SQLite write path)`. Gắn đủ 9 nhãn (`bug`, `severity: low`, `pool: A`, `platform: api`, `scenario: stress/spike/soak`, `hw: HW05`, `kind: performance`) và đã tự gán cho bạn.
- **[Bình luận HW05 trên #14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14#issuecomment-7284794199):** bằng chứng bộ nhớ từ lần chạy Soak.

**Đã cập nhật trong repo** (đều đã push):
- `fe24a96`: ghi số issue và link vào `BUG_REPORT.md` (severity Low và priority Medium chuyển thành "SV xác nhận"), report §9 và dòng bug trong README (có link lọc `hw: HW05`).
- `a567a66`: xóa thư mục `bugs/issues/` (các bản nháp nội dung issue) trong một commit riêng.
- `ca63227`: AI-02 dòng #37.
- Bản tiếng Việt `BUG_REPORT.vi.md` cũng đã cập nhật (không commit).

**Bạn cần làm trên trình duyệt**, vì `gh` không tải ảnh lên được:
1. Mở #119, sửa nội dung và kéo vào ô "Ảnh chụp" 3 ảnh:
   - `evidence/soak/official_run_drop_jmeter_htop.png`
   - `evidence/stress/official_run_step5_jmeter_htop.png`
   - `evidence/stress/html_report_dashboard.png`
2. Sửa bình luận ở #14 và kéo vào ảnh `evidence/soak/official_run_after_drop_jmeter_htop.png`.
3. Chụp trang Issues lọc theo `label:"hw: HW05"` và chụp issue #14 có bình luận mới. Lưu vào `bugs/screenshots/` (thư mục đang trống), rồi báo mình để gắn link vào `BUG_REPORT.md` và commit.

**Bước tiếp theo** (theo `PLAN.md`): Giai đoạn 6, hoàn thiện 2 skill và quay video skill. Song song đó, bạn còn mấy việc tự làm:
- dán link 2 video;
- viết đoạn AI Critique;
- tự chấm điểm ở README §4;
- xuất PDF khi bạn yêu cầu.
```

- **Used in:** issue nhóm #119, bình luận #14; `bugs/BUG_REPORT.md`, report §9, README; AI-02 #37

---

## Prompt119 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 22:43 30/11/2026
- **Output received:** 22:46 30/11/2026
- **Feature / step:** Task 1 – Video demo (skill recording-test-demo-videos)
- **Purpose:** Viết lời thuyết minh tiếng Việt cho video Task 1 để SV thu âm, không quá kỹ thuật, đủ yêu cầu đề
- **Prompt (verbatim):**

```text
viết narration để tôi ghi âm rồi bạn lồng tiếng vào video, chú ý lời thoại ko quá kĩ thuật, và đáp ứng đủ các yêu cầu của đề bài
ko commit và push file lời thoại lên git, xóa file khi lồng tiếng xong
```

- **AI output (verbatim):**

```text
Skill
Bash Read Load parameters and CSV data files
Next, the start and end of each scene in the finished video, so I can size each paragraph to fit its scene:
Bash List scene windows in the final video
I have everything I need. Writing the narration into `demo/` (that folder is git-ignored, so it won't be committed):
Write /home/hg/source/software-testing/week05/demo/narration_task1.vi.md
Bash Confirm ignore and AI-02 numbering
Bash Check who owns Artifact #35
#35 belongs to the other session. Since the narration is part of the same video step, I'll add it to my own row #34 instead of taking a new number:
Bash Update AI-02 row #34 with narration, commit
Bash Read video skill rubric
My own rubric flags one problem: I labelled the paragraphs with codes like L1/S2/P3, which goes against your "gọi tên, không dùng mã" rule. Renaming them to "Load – đoạn 1" etc.:
Bash Replace paragraph codes with names
Lời thuyết minh đã viết xong, tại [demo/narration_task1.vi.md](demo/narration_task1.vi.md). Thư mục `demo/` bị git bỏ qua nên file này không commit hay push; tôi sẽ xóa sau khi lồng tiếng xong.

**Nội dung:**
- **22 đoạn** cho 3 phần (Load 8, Stress 7, Spike 7). Mỗi đoạn ghi thời điểm bắt đầu trong video, cảnh đang chiếu và thời lượng tối đa để lời không lấn sang cảnh sau. Các đoạn rất ngắn (ví dụ "Load – đoạn 1" 16 giây, "Spike – đoạn 5" 13 giây) đã tính để đọc bình thường vẫn vừa.
- **Lời không quá kỹ thuật:** không nói "p95" hay "throughput", mà nói "số request mỗi giây", "thời gian phản hồi trung bình", "mili giây". Các kết luận cũng nói thành lời thường, ví dụ "hệ thống chậm đi chứ không gãy", "chưa hồi phục về mức ban đầu, nhưng người dùng thật khó nhận ra".
- **Số liệu:** con số nào cũng có trên màn hình hoặc trong report, và khớp kết luận bạn đã duyệt ở `stress.md` và `spike.md`.
- **Đủ yêu cầu đề (§6 Task 1, §11):** cuối file có bảng đối chiếu, gồm:
  - luồng W6 phủ đủ 3 nhóm endpoint;
  - dữ liệu từ CSV;
  - thông số chọn cho từng kịch bản;
  - 3 cách xem kết quả khác nhau (Summary Report, Aggregate Report, Response Time Graph);
  - tên plan, file `.jtl` và HTML report;
  - khóa tài khoản: đếm được 0 nên chỉ cần khởi động lại backend;
  - JMeter và htop cùng khung hình.
- **Giới hạn được nói rõ:** JMeter và backend chạy chung một máy ("Load – đoạn 6").

**Cách thu:**
- Thu 3 file `load.m4a`, `stress.m4a`, `spike.m4a`, lưu vào `~/Videos/hw05/task1/voice/`.
- Nghỉ khoảng 2 giây giữa các đoạn. Đọc sai thì dừng 3 giây rồi đọc lại cả đoạn đó; tôi sẽ lấy lần đọc cuối.
- Có thể đổi chữ cho dễ nói, miễn giữ nguyên số liệu.

**Sau khi bạn thu xong**, tôi sẽ:
1. chép lời nói ra chữ ngay trên máy bằng faster-whisper để tìm chỗ bắt đầu từng đoạn;
2. đặt mỗi đoạn vào đúng thời điểm của cảnh, và nếu đoạn nào dài hơn cảnh thì giữ khung hình cuối của cảnh cho đến hết lời;
3. ghép âm thanh vào video, rồi xóa file lời thoại.

Trước khi cài faster-whisper (vào scratchpad, không cài toàn máy), tôi sẽ hỏi bạn.

**Đã ghi lại:** lời thoại được thêm vào dòng AI-02 #34 (cùng bước dựng video, commit `b08f11f`), vì số #35 đã được phiên Task 3 song song dùng.

Ban đầu tôi đánh nhãn các đoạn bằng mã kiểu L1, S2, P3; đã đổi thành "Load – đoạn 1", "Stress – đoạn 2"… theo quy tắc gọi tên thay vì mã của bạn.

**Bạn cần quyết định:** có muốn chèn 2 ảnh report Stress vào video không. Nếu không chèn, câu cuối của "Stress – đoạn 7" ("Kết quả Stress mình xem bằng Aggregate Report, ảnh chụp có trong báo cáo") đã đủ. Tôi đề xuất không chèn.
```

- **Used in:** `demo/narration_task1.vi.md` (file tạm, git-ignored, đã xóa sau khi lồng tiếng); AI-02 Artifact #34

---

## Prompt120 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:17 30/11/2026
- **Output received:** 23:29 30/11/2026
- **Feature / step:** Task 1 – Video demo (skill editing-demo-videos)
- **Purpose:** Kiểm 3 file thu âm của SV và lồng tiếng vào video Task 1
- **Prompt (verbatim):**

```text
không chèn ảnh, tôi đã up các file ghi âm trong mục Downloads, check các file đó và ghép vào video
```

- **AI output (verbatim):**

```text
Bash List recent files in Downloads
Bash Copy recordings and probe audio levels
Bash Read transcribe.py usage and check model cache
Bash Locate a cached whisper model
The `small` model is cached too. Transcribing all 3 files on the CPU, entirely on this machine:
Bash Transcribe the three narration files locally
While that runs, I'll map the pauses in each recording to see how the paragraphs are spaced:
Bash Detect pauses in each recording
Bash Per-second loudness of the Load recording
That loudness readout is cumulative, so it doesn't help. I'll wait for the transcripts instead; they give each sentence with its timestamps.
Bash Show Load transcript
Bash Show Stress and Spike transcripts
The transcripts are good enough to align by. Even with the different order, the content covers the whole script. I'll first find the pause structure inside each file, so long pauses can be shortened:
Bash Tune silence detection threshold
Bash Histogram of 0.1 s loudness in Load audio
Bash Frames of Load identity scene
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/l_id.png
Write /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/align.py
Bash Run the narration alignment
Bash Put part intros on title cards and re-align
Bash Fix first-chunk guard and re-align
Bash Fix hold label and re-align
Bash Normalize narration and build the voiced video
While it builds: the transcript shows a few places where you may have misspoken. The speech recognition can mishear too, so you'll need to listen to confirm. I'll list them with their times once the video is done.
```

- **Used in:** `~/Videos/hw05/task1/task1_demo_voice.mp4` (không commit); AI-02 Artifact #34

---

## Prompt121 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:38 30/11/2026
- **Output received:** 23:40 30/11/2026
- **Feature / step:** Task 1 – Video demo
- **Purpose:** Hỏi tiến độ dựng video có tiếng
- **Prompt (verbatim):**

```text
xong chưa
```

- **AI output (verbatim):**

```text
Bash Check voiced build progress
Chưa xong hẳn. Cả 69 đoạn hình đã dựng xong; bước cuối là ghép các đoạn, thêm giọng và phụ đề, còn khoảng 2–3 phút nữa. Khi xong tôi sẽ kiểm tra hình, tiếng và độ khớp rồi báo bạn.
Bash Check voiced video streams and audio level
Bash Grab frames at narration anchor points
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/vcheck.png
Bash Transcribe suspected slip snippets in the final video
Bash Delete narration script and intermediate WAV
Now updating the AI-02 row #34, which is the same video step:
Bash Update AI-02 row #34 with dubbing, commit, push
Video Task 1 đã có giọng của bạn:

`/home/hg/Videos/hw05/task1/task1_demo_voice.mp4` — dài 27:36, 1920×1080, 99 MB, kèm phụ đề tiếng Việt.

Tôi chỉ kiểm bằng mắt khung hình tại 31 chỗ bắt đầu đoạn lời, cảnh nào cũng đúng. Tôi không nghe được video, nên bạn cần xem lại một lượt trước khi đăng, nhất là 4 chỗ dưới đây.

**Cách ghép:** tôi chép 3 file thu âm ra chữ ngay trên máy (bằng faster-whisper, không gửi ra ngoài), rồi cắt thành 36 khúc và đặt mỗi khúc vào đúng cảnh nó nói tới.
- Lời giới thiệu mỗi phần đặt trên thẻ "1. Load", "2. Stress", "3. Spike".
- Đoạn bạn nói về `whoami`, `hostname`, `date` được chuyển về cảnh kiểm tra danh tính ở đầu mỗi phần (trong bản thu bạn nói đoạn này sau phần chuẩn bị).
- Chỗ nào lời dài hơn cảnh, tôi giữ khung hình cuối của cảnh cho đến hết lời, không cắt lời và không tua. Tổng thời gian hình đứng yên là 4:07, phần lớn trên thẻ tiêu đề (1:23) và màn hình danh tính (khoảng 45 s).
- Khoảng lặng dài hơn 1,2 s được rút còn 0,6 s, và âm lượng đã chuẩn hóa.

**4 chỗ có thể nói nhầm số** (máy nhận dạng giọng cũng có thể nghe sai). Phụ đề trên hình vẫn ghi đúng số:

| Thời điểm | Máy nghe được | Đúng là |
| --- | --- | --- |
| 6:08 | "thời gian phản hồi trung bình khoảng 20 … giây" | khoảng 2 mili giây |
| 13:48 | "giảm xuống khoảng 140 người" | 140 request mỗi giây |
| 15:02 | "đứng ở gần khoảng 150 người dùng" | 150 request mỗi giây |
| 25:43 | "tổng kết là 33.177 mẫu" | 33 137 mẫu |

Nếu đúng là nói nhầm, bạn chỉ cần thu lại từng câu đó; tôi sẽ thay đúng chỗ, không phải dựng lại cả video.

**Dọn dẹp và ghi lại:**
- File lời thoại `demo/narration_task1.vi.md` đã xóa như bạn dặn, và không lần nào được commit.
- Tôi giữ lại `narration.m4a`, các danh sách đoạn cắt và bản video không tiếng `task1_demo.mp4` để sửa nếu cần. Bản thu gốc trong Downloads vẫn nguyên.
- Phần lồng tiếng đã được thêm vào dòng AI-02 #34 (commit `9877b1f`).

**Còn lại phía bạn:** nghe lại 4 chỗ trên, rồi đăng video lên YouTube ở chế độ Unlisted và mở thử link trong cửa sổ ẩn danh. Khi có link, tôi sẽ điền vào README và bảng kiểm bản dựng cuối.
```

- **Used in:** Câu trả lời trong chat; không thay đổi file

---

## Prompt122 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 23:47 30/11/2026
- **Output received:** 23:47 30/11/2026
- **Feature / step:** Task 1 – Video demo
- **Purpose:** SV giữ nguyên lời thu (phụ đề đúng số); hỏi thư mục chứa video
- **Prompt (verbatim):**

```text
chắc ko cần thu lại đâu, sub đúng là được, video hiện tại bạn đang để ở folder nào
```

- **AI output (verbatim):**

```text
Video đang ở thư mục `/home/hg/Videos/hw05/task1/`. File để đăng là:

`/home/hg/Videos/hw05/task1/task1_demo_voice.mp4` (27:36, có giọng của bạn và phụ đề)

Trong cùng thư mục còn:
- `task1_demo.mp4`: bản không tiếng, chỉ có phụ đề. Không cần đăng bản này.
- `voice/`: bản chép 3 file thu âm của bạn và phần chữ máy chép ra.
- `narration.m4a`, `segments_voice.tsv`, `segments.tsv`: dùng để dựng lại nếu cần.

Thư mục này nằm ngoài repo nên không bị commit. Bạn đăng `task1_demo_voice.mp4` lên YouTube ở chế độ Unlisted rồi gửi tôi link, tôi sẽ điền vào README.
```

- **Used in:** Câu trả lời trong chat; AI-02 Artifact #34

---

## Prompt123 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:20 01/12/2026
- **Output received:** 00:21 01/12/2026
- **Feature / step:** Task 1 – Video demo
- **Purpose:** Kiểm lại video đã ghép đủ 3 phần, timeline, điền link YouTube
- **Prompt (verbatim):**

```text
tại sao lại còn có một folder của load riêng nữa, hãy check lại là bạn đã ghép các phần lại thành video này rồi đúng ko
cung cấp timeline cho video 
link video nè https://youtu.be/INXnOJJBzrs
```

- **AI output (verbatim):**

````text
Bash Compare load folder and sources of final video
Bash List scene start times of voiced video
Now I'll find where the video link goes in the README and the report:
Bash Find video link placeholders
Bash Read README and report video sections
Bash Add video link and timeline to README and report
The Wi-Fi mask time (≈ 6:06) matches segment 16 of the voiced video. Committing:
Bash Commit link and update AI-02 row
Có, video này đã ghép đủ cả 3 phần. Tôi kiểm lại nguồn của từng đoạn trong `task1_demo_voice.mp4`: 25 đoạn Load, 19 đoạn Stress và 22 đoạn Spike, đều cắt thẳng từ 3 file quay gốc của bạn, cộng 3 thẻ tiêu đề. Ở các mốc 0:00, 9:35 và 19:38 có đúng thẻ "1. Load", "2. Stress", "3. Spike".

**Thư mục `~/Videos/hw05/load/`** là bản nháp cũ chỉ có phần Load, dựng lúc 03:14 ngày 30/11 trước khi quay Stress và Spike. Video cuối không dùng gì từ thư mục đó. Nếu bạn muốn, tôi xóa nó để khỏi nhầm.

**Timeline** (dán được vào phần mô tả YouTube, YouTube sẽ tự tạo mốc bấm được):

```
0:00 1. Load – giới thiệu
0:24 Kiểm tra danh tính (whoami, hostname, date), khởi động lại backend
1:12 Tìm PID backend, mở htop, kiểm tra thư mục kết quả trống
2:02 Chạy chính thức Load bằng JMeter CLI
2:15 Tăng lên 50 người dùng; giải thích luồng W6, 3 nhóm endpoint, dữ liệu CSV
3:46 Tải ổn định: 13–14 request/s, 0 lỗi
7:44 Kết thúc: 4 756 mẫu, 0 lỗi; đếm đăng nhập bị khóa = 0
8:14 HTML report
8:42 Summary Report (cách xem kết quả của Load)
9:35 2. Stress – giới thiệu
10:12 Kiểm tra danh tính, khởi động lại backend, htop, thư mục trống
12:09 Chạy chính thức Stress: 5 bậc, mỗi bậc thêm 20 người dùng
12:45 Bậc 1 – 20 người dùng
13:32 Bậc 2 – 40 người dùng (điểm bão hòa)
14:52 Bậc 3 – 60 người dùng
16:12 Bậc 4 – 80 người dùng
17:32 Bậc 5 – 100 người dùng
18:52 Kết thúc: 67 351 mẫu, 0 lỗi; đếm đăng nhập bị khóa = 0
19:38 3. Spike – giới thiệu
20:10 Kiểm tra danh tính, khởi động lại backend, htop, thư mục trống
21:07 Chạy chính thức Spike: 5 người dùng nền
22:10 Đợt tăng vọt: thêm 95 người dùng trong 30 giây
22:46 Sau đợt tăng vọt: còn 5 người dùng, chậm hơn trước
25:39 Kết thúc: 33 137 mẫu, 0 lỗi; đếm đăng nhập bị khóa = 0
26:03 Response Time Graph (cách xem kết quả của Spike)
26:42 HTML report và kết luận
```

**Đã điền link `https://youtu.be/INXnOJJBzrs`** vào hai chỗ:
- README §2: kèm độ dài 27:36.
- `HW05_Report.md` §10: kèm timeline bản tiếng Anh và đoạn ghi rõ video đã được cắt, làm chậm và giữ khung hình thế nào, để người chấm thấy minh bạch.

Đã commit và push (`f741689`), dòng AI-02 #34 cũng đã ghi link (`84c8e35`).

Bạn nhớ mở thử link trong cửa sổ ẩn danh để chắc người khác xem được (chế độ Unlisted). Ô link video skill trong README và report vẫn để trống, chờ video thứ hai.
````

- **Used in:** README §2, `HW05_Report.md` §10 (commit f741689); AI-02 Artifact #34 (commit 84c8e35)

---

## Prompt124 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:22 01/12/2026
- **Output received:** 00:22 01/12/2026
- **Feature / step:** Task 1 – Video demo
- **Purpose:** Xóa thư mục bản nháp Load cũ; timeline tiếng Anh cho mô tả YouTube
- **Prompt (verbatim):**

```text
xóa folder load đi
timeline bằng tiếng anh
```

- **AI output (verbatim):**

````text
Bash Delete the old Load draft folder
Đã xóa thư mục `~/Videos/hw05/load/` (bản nháp Load cũ, 4 file). Trong `~/Videos/hw05/` giờ chỉ còn `task1/`.

Timeline bằng tiếng Anh để dán vào mô tả YouTube:

```
0:00 1. Load – introduction
0:24 Identity check (whoami, hostname, date), backend restarted
1:12 Backend PID, htop on the backend, results folders checked empty
2:02 Official Load run with JMeter CLI
2:15 Ramp-up to 50 users; W6 workflow, 3 endpoint groups and CSV data explained
3:46 Steady load: 13–14 requests/s, 0 errors
7:44 End: 4,756 samples, 0 errors; locked-out logins (403) = 0
8:14 HTML report
8:42 Summary Report (Load report view)
9:35 2. Stress – introduction
10:12 Identity check, backend restarted, htop, empty results folders
12:09 Official Stress run: 5 steps, +20 users per step
12:45 Step 1 – 20 users
13:32 Step 2 – 40 users (saturation point)
14:52 Step 3 – 60 users
16:12 Step 4 – 80 users
17:32 Step 5 – 100 users
18:52 End: 67,351 samples, 0 errors; locked-out logins (403) = 0
19:38 3. Spike – introduction
20:10 Identity check, backend restarted, htop, empty results folders
21:07 Official Spike run: 5 base users
22:10 Burst: 95 more users for 30 s
22:46 After the burst: back to 5 users, slower than before
25:39 End: 33,137 samples, 0 errors; locked-out logins (403) = 0
26:03 Response Time Graph (Spike report view)
26:42 HTML report and conclusion
```

Timeline này khớp với bản tiếng Anh đã có trong `HW05_Report.md` §10.
````

- **Used in:** Câu trả lời trong chat; xóa `~/Videos/hw05/load/` (ngoài repo)

---

## Prompt125 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:51 01/12/2026
- **Output received:** 00:52 01/12/2026
- **Feature / step:** Prompt log
- **Purpose:** Ghi log các prompt của phiên này bằng skill logging-ai-prompts
- **Prompt (verbatim):**

```text
ghi log prompt cho phiên này
```

- **AI output (verbatim):**

```text
Bash Preview new prompts of this session
Ghi 7 prompt mới (Prompt119–Prompt125) và cập nhật lại Prompt099, mục đang ghi dở từ lần log trước:
Bash Write log entries and list TODO fields
Bash Fill TODO fields and link prompts in AI-02
Bash Verify, commit and push the log
Tôi đã ghi log 7 prompt mới của phiên này (Prompt119–Prompt125), rồi commit và push (`05ea76e`).

| Entry | Gửi | Bước | Ghi vào |
| --- | --- | --- | --- |
| Prompt119 | 22:43 30/11 | Viết lời thuyết minh | File tạm `demo/narration_task1.vi.md` (đã xóa) |
| Prompt120 | 23:17 30/11 | Kiểm 3 file thu âm và lồng tiếng | `task1_demo_voice.mp4` |
| Prompt121 | 23:38 30/11 | Hỏi tiến độ dựng video | Trả lời trong chat |
| Prompt122 | 23:47 30/11 | Giữ nguyên lời thu, hỏi video nằm ở thư mục nào | Trả lời trong chat |
| Prompt123 | 00:20 01/12 | Kiểm video đủ 3 phần, timeline, điền link YouTube | README, `HW05_Report.md` §10 |
| Prompt124 | 00:22 01/12 | Xóa thư mục Load cũ, timeline tiếng Anh | Trả lời trong chat |
| Prompt125 | 00:51 01/12 | Lệnh ghi log này | `prompt_log.md` |

- **Cập nhật mục cũ:** Prompt099 (lần ghi log trước) đã được cập nhật tại chỗ, giờ đầy đủ. Prompt093 vẫn ghi `UNFINISHED` vì lượt đó thật sự dừng giữa chừng và được tiếp tục ở Prompt094.
- **Prompt125 đang ghi dở:** đây là lượt hiện tại nên chưa xong. Lần sau chạy log, mục này sẽ tự được cập nhật, giữ nguyên số.
- **AI-02:** dòng #34 giờ dẫn tới Prompt097 và Prompt119–Prompt124.
- **Chỉ log phiên này:** tôi không đụng vào log của các phiên Claude khác đang chạy song song.
```

- **Used in:** `prompt_log.md` Prompt119–Prompt125, cập nhật Prompt099

---

## Prompt126 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:10 01/12/2026
- **Output received:** 03:12 01/12/2026
- **Feature / step:** Skill demo – Workflow (performance-testing)
- **Purpose:** Dùng skill performance-testing cho nhóm read-heavy: bước Workflow, kiểm code để áp dụng mục nhóm không đăng nhập / không ghi
- **Prompt (verbatim):**

```text
dùng skill /performance-testing cho nhóm endpoint read heavy bao gồm bước itm kiếm và chi tiết sản phẩm, trình bày lý do cụ thể cho các thông số
```

- **AI output (verbatim):**

```text
Skill
Đang dùng skill performance-testing. Trước hết mình đọc bối cảnh dự án (CLAUDE.md, các file thiết kế đã có).
Bash List project files and read project instructions
Bash Explore week05 folder and its instructions
Đây là phần demo skill (video 2) cho nhóm read-heavy. Mình kiểm tra những gì đã có trong `test-plans/skill-demo/` và PLAN.md.
Bash Check git state, skill-demo files and PLAN section
Chưa có file nào trong `skill-demo/`, nên bước đầu tiên của skill là **Workflow**. Mình đọc template, rubric, workflow Task 1 làm mẫu và code của 2 endpoint.
Bash Compare skill copies and read the review rubrics
Bash Read search and product detail handlers and seed data
Bash Read the Task 1 workflow design as a model
Bash Read the video 2 plan in the shot list
Bash Check git status, middleware and requirements for products
Bash Find product requirements, API spec and sources list
Bash Read FR-05/FR-06, product data and design template head
Bash Get exact line numbers for the cited code
Bash Check whether product write endpoints need a token
Bash Find AI-02 table layout and last artifact rows
Bash Read AI-02 table header and a full sample row
Bash Find the next artifact and prompt numbers
Bước tiếp theo là Artifact #38 / Prompt126. Giờ mình viết file workflow.
Write /home/hg/source/software-testing/week05/test-plans/skill-demo/design/workflow.md
Kiểm các số dòng đã dẫn, rồi thêm dòng AI-02 và commit.
Bash Verify cited code lines and that the file is tracked
Handler login bắt đầu ở dòng 32, không phải 33 — sửa lại.
Edit /home/hg/source/software-testing/week05/test-plans/skill-demo/design/workflow.md
Edit /home/hg/source/software-testing/week05/AI-02_AI_Audit_Report.md
Chỉ là cảnh báo markdownlint có sẵn của bảng AI-02 (thẻ `<br>`), không phải lỗi mới. Commit và push mỗi phần một commit.
Bash Commit workflow and AI-02 row, then push
## Bước Workflow — nhóm read-heavy (skill demo)

Skill quy định mỗi prompt làm một bước, và bước đầu là **Workflow**. File này cố ý **không có con số nào**. Lý do cho từng thông số (số user, ramp-up, think-time, timeout…) sẽ nằm ở bước **Parameters**: mỗi số có nguồn trong `sources.md`, có dòng code hoặc số đo, còn không thì ghi là **assumption**.

File: [test-plans/skill-demo/design/workflow.md](test-plans/skill-demo/design/workflow.md), commit `64bb78d`, đã push.

**Một vòng của một user ảo:**
1. **Search**: `GET /api/products?search=<keyword>` ([server.js:141-157](eshop-sut/backend/server.js#L141-L157)).
2. **Detail**: `GET /api/products/:id` ([server.js:159-165](eshop-sut/backend/server.js#L159-L165)). Id lấy từ response của search, nên search sai thì bỏ phần còn lại của vòng.

**Mình đã đọc code để xem mục "nhóm không đăng nhập, không ghi" của skill có áp dụng được không:**

| Kiểm | Kết quả |
| --- | --- |
| Có cần đăng nhập không | Không: cả 2 route đều không có `authenticateToken` (dòng 141, 159) |
| Có ghi dữ liệu không | Không: chỉ có `SELECT` (dòng 144, 153, 160) |
| Có trạng thái trong bộ nhớ tăng theo request không | Không: `userCarts` chỉ dùng ở các route giỏ hàng |

Vì vậy các mục sau ghi **N/A** kèm lý do trong file (§3, §4): một tài khoản mỗi user ảo, khóa tài khoản, đếm 403, các bước reset, kiểm trạng thái mới trong setUp.

**Các điểm cụ thể trong file:**
- **Vẫn khởi động lại backend trước baseline và trước lần chạy chính thức**, dù nhóm này chỉ đọc. Lý do: `POST/PUT/DELETE /api/products` **không cần token** (dòng 167, 179, 191), nên catalogue có thể bị đổi. Mỗi lần khởi động, backend tạo lại và seed lại bảng `products` ([database.js:18](eshop-sut/backend/database.js#L18), dòng 96–103). Như vậy từ khóa vẫn trả đúng sản phẩm mà assertion chờ.
- **Assertion kiểm nội dung, không chỉ kiểm status**: id không tồn tại vẫn trả `200 {}`, search không khớp trả `200 []`.
- **Các hành vi của SUT có ảnh hưởng tới thiết kế:**
  - Search nối chuỗi SQL, nên từ khóa có `'` trả 500. Lúc review sẽ cố ý dùng từ khóa này để chứng minh assertion bắt được lỗi.
  - Search dùng `LIKE '%…%'`, nên assertion phải tìm sản phẩm trong cả danh sách, không kiểm ở một vị trí cố định.
- **Cách đánh giá:**
  - Load: chạy đầy đủ.
  - Stress và Spike: chỉ sinh plan rồi kiểm "Same workflow" và chạy smoke.
  - Soak: ngoài phạm vi.

Dòng AI-02 là **Artifact #38**, ở commit riêng `37838db`.

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ thêm `workflow.md` và dòng AI-02 | – |
| The previous step is committed before this one starts | 2 | Trước khi làm, `git status --short` sạch | – |
| The human's corrections from the last reply are applied | N/A | Đây là bước đầu của phiên demo | – |
| Human-only content is left to the human | 2 | File ghi "draft, waiting for approval"; cột duyệt của AI-02 để `[SV điền]` | – |
| Open points are questions | 2 | Xem phần "Cần bạn quyết định" | – |
| Commit and log follow the project rules | 2 | `[skill][design]` và `[forms]` là 2 commit riêng, không có trailer, đã push | Prompt log ghi cuối buổi |
| Every required endpoint group is covered | 2 | §2 có bảng nhóm → bước → lý do | – |
| Each step's input comes from the previous step | 2 | §1: id lấy từ response search | – |
| The lockout rule is taken from the code and the requirements | N/A | §4: luật khóa chỉ có ở `/api/login` (FR-02, server.js:32), workflow không gọi route này | – |
| No numbers in the workflow file | 2 | Số trong file chỉ là số dòng code và ngày | – |
| How each scenario is judged is stated | 2 | Bảng §5; đánh giá theo percentile (Google SRE ch. 4) | – |
| The shared design principles are stated | 2 | §3 đủ 8 nguyên tắc; mục tài khoản ghi N/A kèm lý do | – |

**Gate: passed** (khi bạn duyệt workflow)

### Cần bạn quyết định

- **Duyệt workflow và cách làm**
  - Vấn đề: dùng workflow search → detail, các mục N/A như trên, và vẫn khởi động lại backend.
  - Vì sao bạn quyết: bạn duyệt cách làm, các con số chưa được duyệt ở bước này.
  - Lựa chọn: đồng ý, hoặc nêu chỗ cần đổi.
  - Đề xuất: **đồng ý**.
- **Lý do khởi động lại backend**
  - Vấn đề: ghi lý do là "cùng điều kiện ban đầu và catalogue có thể bị đổi không cần token", hay chỉ ghi "cùng điều kiện ban đầu".
  - Vì sao bạn quyết: điều này ảnh hưởng tới phần giới hạn của kết quả demo.
  - Đề xuất: **giữ cả hai lý do**. Đây là sự thật đọc được từ code, và nó giải thích vì sao một nhóm chỉ đọc vẫn cần restart.

**Bước tiếp theo:** Test data. Gõ "đồng ý các đề xuất, bước Test data" (hoặc nêu chỗ cần đổi trước tên bước). Sau đó là bước Parameters cho Load, nơi trình bày lý do cụ thể cho từng thông số như bạn yêu cầu.
```

- **Used in:** `test-plans/skill-demo/design/workflow.md`; AI-02 Artifact #38

---

## Prompt127 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:15 01/12/2026
- **Output received:** 03:17 01/12/2026
- **Feature / step:** Skill demo – Test data (performance-testing)
- **Purpose:** Duyệt workflow, làm bước Test data: CSV từ khóa → sản phẩm mong đợi, kiểm trên backend
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, tiếp tục thực hiện bước Test data
```

- **AI output (verbatim):**

```text
Bước **Test data**. Trước hết mình ghi việc bạn đã duyệt workflow (một commit riêng), sau đó xem dữ liệu sản phẩm của Task 1 để tái sử dụng.
Bash Check git state and existing product data files
Bash See how Task 1 described products.csv
Bash Find where products.csv is documented and used
Edit /home/hg/source/software-testing/week05/test-plans/skill-demo/design/workflow.md
Bash Commit the approval and check the backend port
Giờ mình tạo file CSV, rồi kiểm từng dòng trên một backend vừa khởi động lại.
Bash Create the keyword CSV and a check script
Bash Start fresh backend, check every CSV row, stop it
Bash Test SQLite LIKE case handling for accented text
Bash Save the data check script into scripts/
Write /home/hg/source/software-testing/week05/test-plans/skill-demo/design/data.md
Thêm dòng AI-02 #39, ghi việc bạn đã duyệt vào dòng #38, rồi commit.
Bash Update AI-02 rows, commit data and form, push
## Bước Test data — nhóm read-heavy (skill demo)

Mình đã ghi việc bạn duyệt workflow vào file (commit `76fba17`). Dữ liệu ở commit `3b39ce1`, đã push.

**File:** [data/skill-demo/search.csv](data/skill-demo/search.csv), 15 dòng, gồm 3 cột: `keyword`, `expected_id`, `expected_name`. Giải thích từng dòng ở [data.md](test-plans/skill-demo/design/data.md).

| Loại dòng | Ví dụ | Vì sao có |
| --- | --- | --- |
| Một từ trong tên, giữ đúng chữ | `iPhone`, `Keychron` | Kiểu tìm kiếm thông thường |
| Chữ thường, có 2 từ | `iphone 15`, `pro m3` | `LIKE` bỏ qua hoa thường với chữ ASCII; dấu cách phải được URL-encode |
| Tiếng Việt | `Tai nghe`, `Bàn phím` | Kiểm UTF-8 và encode. Phải giữ đúng chữ hoa: mình đo được `LIKE '%BÀN PHÍM%'` cho kết quả 0, vì SQLite chỉ bỏ qua hoa thường với chữ ASCII |
| Một từ khóa ra nhiều sản phẩm | `Pro` ×3, chờ id 1, 3, 4 | Assertion phải tìm sản phẩm trong cả danh sách, không kiểm ở vị trí cố định |

**Cột nào gắn với assertion nào:**
- `expected_id` phải có trong danh sách trả về của search. Id này cũng được lấy ra để dùng ở bước detail.
- Ở bước detail, `id` và `name` trong body phải khớp `expected_id` và `expected_name`. Đây là cách bắt trường hợp id không tồn tại vẫn trả `200 {}`.

**Đã kiểm trên backend vừa khởi động lại** (bằng [scripts/check-search-csv.py](scripts/check-search-csv.py); đã xác nhận PID và thư mục làm việc, chạy xong thì dừng backend):
- 15/15 dòng đạt.
- 3 input sai được giữ lại cho bước review, không đưa vào file CSV:
  - `zzzz` → `200 []`
  - id `9999` → `200 {}`
  - `iPhone'` → `500` kèm trang HTML báo lỗi database

**Hai con số và lý do của chúng:**
- **15 dòng** = 5 sản phẩm × 3 từ khóa. Số này chọn để phủ các loại dòng ở bảng trên, không phải theo tải. Không cần ≥ số thread, vì các thread dùng chung các dòng và không giữ trạng thái riêng cho từng user.
- **Mỗi sản phẩm chiếm 1/5 lượt tìm kiếm** là một **assumption**. EShop không có dữ liệu sử dụng thực tế, mà theo ISTQB CT-PT §4.2.3 tỉ lệ này phải lấy từ dữ liệu sử dụng. Điểm này sẽ được ghi vào phần giới hạn của report.

Python chỉ kiểm được dữ liệu. Việc JMeter có encode đúng từ khóa hay không sẽ được kiểm khi chạy smoke ở bước review.

AI-02: thêm dòng **#39**, và ghi việc bạn đã duyệt vào dòng #38 (commit `326541e`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ có CSV, `data.md`, script kiểm, AI-02, và dòng trạng thái của workflow | – |
| The previous step is committed before this one starts | 2 | Việc duyệt workflow được commit riêng (`76fba17`) trước khi làm dữ liệu | – |
| The human's corrections from the last reply are applied | 2 | Bạn duyệt cả hai lý do khởi động lại backend → đã ghi vào Status của `workflow.md` | – |
| Human-only content is left to the human | 2 | `data.md` ghi "draft"; cột duyệt của dòng #39 để `[SV điền]` | – |
| Open points are questions | 2 | Xem phần "Cần bạn quyết định" | – |
| Commit and log follow the project rules | 2 | `[skill][data]` và `[forms]` là 2 commit riêng, đã push | Prompt log ghi cuối buổi |
| One fixed account per thread is designed | N/A | `data.md` §1: không bước nào đăng nhập (`workflow.md` §2.1) | – |
| The account count is stated | N/A | Như trên | – |
| The data lets every assertion check the content | 2 | `data.md` §2: mỗi cột gắn với một assertion; 15/15 dòng đã kiểm bằng request thật | – |
| No real person's data | 2 | Chỉ có tên sản phẩm lấy từ seed (`database.js:98–102`) | – |

**Gate: passed** (khi bạn quyết định 2 mục dưới)

### Cần bạn quyết định

- **Tỉ lệ giữa các sản phẩm**
  - Vấn đề: chia đều 5 sản phẩm, và `Pro` chiếm 1/5 lượt tìm kiếm.
  - Vì sao bạn quyết: đây là giả định về thói quen của người dùng, không có nguồn nào cho con số này.
  - Lựa chọn: (a) chia đều, ghi là assumption; (b) dồn nhiều lượt hơn cho sản phẩm nào đó, nhưng cũng sẽ là assumption.
  - Đề xuất: **(a)**. Không có dữ liệu thực tế, chia đều là giả định đơn giản nhất và dễ giải thích nhất.
- **Từ khóa `Pro` ra 3 sản phẩm**
  - Vấn đề: giữ 3 dòng này hay bỏ.
  - Vì sao bạn quyết: response của `Pro` dài hơn (3 sản phẩm), nên thời gian của label search sẽ trộn hai loại response.
  - Lựa chọn: giữ, hoặc thay bằng từ khóa chỉ ra một sản phẩm.
  - Đề xuất: **giữ**. Đây là tìm kiếm thực tế, và nó là cách duy nhất để chứng minh assertion tìm đúng sản phẩm trong cả danh sách.

**Bước tiếp theo:** Parameters cho Load. Mỗi thông số (số thread, ramp-up, steady state, think-time, timeout, tiêu chí đạt, baseline) sẽ có lý do cụ thể: một nguồn trong `sources.md`, một dòng code, một số đo, hoặc ghi rõ **assumption**. Bạn gõ "đồng ý các đề xuất, bước Parameters cho Load" (hoặc nêu chỗ cần đổi).
```

- **Used in:** `data/skill-demo/search.csv`, `test-plans/skill-demo/design/data.md`, `scripts/check-search-csv.py`; AI-02 Artifact #39

---

## Prompt128 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:26 01/12/2026
- **Output received:** 03:29 01/12/2026
- **Feature / step:** Skill demo – Parameters Load (performance-testing)
- **Purpose:** Duyệt dữ liệu kèm 2 lưu ý (tỉ lệ sản phẩm vào giới hạn report, đo size `Pro` ở review), làm bước Parameters cho Load
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, bước Parameters cho Load
nhưng có một số lưu ý 
- tỉ lệ giữa các sản phẩm cần ghi rõ trong phần giới hạn của report
- từ khóa pro: ghi vào data.md các ý là label search trộn response 1 sản phẩm và 3 sản phẩm; khi ở bước review, khi chạy smoke test đo thêm response size của pro so với từ khóa ra 1 sản phẩm, nếu chênh lêch ko đáng kể thì giữ chung 1 label
```

- **AI output (verbatim):**

```text
Áp dụng 2 lưu ý trước (mỗi lưu ý một commit), rồi làm bước Parameters. Mình đọc template, `load.md` của Task 1 và `sources.md` để dùng lại nguồn và số đo đã có.
Bash Read the full scenario design template
Bash Read Task 1 Load parameters as a model
Bash Read the remaining parts of sources.md
Tiếp theo, mình tìm phần giới hạn trong report và mục video skill.
Bash Locate limitations and skill sections in the report
Bash Read report section 10 on videos and skills
Bash Check Task 1 search/detail stats and jtl_stats usage
Bash Find jtl_stats.py and the stats column header
Bash Record data approval and commit
Lưu ý 1: ghi tỉ lệ giữa các sản phẩm vào phần giới hạn của report.
Edit /home/hg/source/software-testing/week05/HW05_Report.md
Bash Link data.md to the report limitation and commit
Lưu ý 2: từ khóa `Pro` và cách quyết định có tách label hay không.
Bash Add the Pro label note to data.md, commit, push
Bash Compute search/detail processing time from Task 1 baseline
Bash Read jtl_stats options and check scratch is ignored
Đã đủ dữ liệu. Giờ mình viết file thông số Load từ template của skill. Phần review và lần chạy chính thức để trống, sẽ điền ở các bước sau.
Write /home/hg/source/software-testing/week05/test-plans/skill-demo/design/load.md
Kiểm lại một khẳng định trong file (cột `elapsed` toàn số nguyên), rồi commit cùng dòng AI-02.
Bash Verify elapsed integers, add AI-02 rows, commit and push
## Bước Parameters — Load (skill demo, read-heavy)

**Hai lưu ý của bạn đã được áp dụng**, mỗi lưu ý một commit (đã push):
- Tỉ lệ đều giữa các sản phẩm đã ghi vào [HW05_Report.md §10](HW05_Report.md), mục "Agent Skill demo – limitations" (`78c4edc`).
- Về từ khóa `Pro`: [data.md §3](test-plans/skill-demo/design/data.md) giờ ghi rằng label search trộn response 1 sản phẩm với response 3 sản phẩm. Khi chạy smoke ở bước review sẽ đo size response của `Pro` so với các từ khóa ra 1 sản phẩm; chênh lệch không đáng kể thì giữ chung 1 label (`f051daa`). Check này cũng đã được đưa sẵn vào dòng Smoke của bảng review trong `load.md` §4.1.

**Thông số đề xuất:** [load.md](test-plans/skill-demo/design/load.md), commit `afcd854`. Cột Final value đang để *waiting*, chờ bạn chốt.

**Số đo dùng làm căn cứ**, lấy từ `.jtl` baseline của Task 1 (cùng 2 endpoint này):
- Thời gian xử lý khoảng 1 ms mỗi request.
- p95 = 2 ms.
- Response 450–480 bytes.
- JMeter ghi thời gian bằng số nguyên ms (đã kiểm 801/801 dòng).

| Thông số | Đề xuất | Lý do cụ thể |
| --- | --- | --- |
| Threads | 50 | **Assumption**: EShop không có dữ liệu sử dụng (ISTQB CT-PT §4.2.3). Chọn 50 vì bằng Task 1 Load, nên so được 2 endpoint này ở cùng số user |
| Ramp-up | 50 s | JMeter §3.1: ramp-up = số thread. 50/350 = 14,3 %, nằm trong khoảng 5–15 % của k6 |
| Steady state | 300 s | k6 yêu cầu ≥ 5 × ramp-up, tức ≥ 250 s. Nhưng 250 s làm ramp-up chiếm 16,7 %, vượt 15 %. Muốn ≤ 15 % thì cần ≥ 283 s, làm tròn lên 300 s |
| Duration | 350 s | Tính ra: 50 + 300, vì thời lượng của thread group trong JMeter đã bao gồm ramp-up |
| Offered load | ≈ 11,4 req/s | Công thức ISTQB §4.2.5: 50 × 2 / (0,002 + 8,75 s). Dự kiến khoảng 1 700 sample mỗi label |
| Think-time trước search | 2–8 s, uniform | Theo MS p&p: lấy thời gian điển hình t, khoảng là t/2 đến 2t. Ở đây t = 4 s, là **assumption** |
| Think-time trước detail | 1,5–6 s, uniform | Cùng cách, t = 3 s, là **assumption** |
| Pacing | không | Think-time trước search đã đóng vai thời gian giữa 2 lượt tìm kiếm |
| Timeout | connect 5 s, response 30 s | **Assumption**, giống Task 1. Các response > 10 s (giới hạn tập trung của user theo NN/g) được đếm riêng khi phân tích |
| Report view | Summary Report | Bảng theo từng label. Stress dùng Aggregate Report, Spike dùng Response Time Graph |
| Tiêu chí: lỗi | 0 | Theo README nhóm §7.4 |
| Tiêu chí: p95 | ≤ max(2 × p95_base, p95_base + 5 ms) | **Assumption**. Thêm "+5 ms" vì p95_base chỉ khoảng 2 ms: nếu chỉ dùng ×2 thì giới hạn còn đúng 2 ms (2 đơn vị đo). Laptop chạy chung JMeter với backend, một lúc máy bận cũng có thể làm run fail |
| Baseline | 1 thread, không think-time, 100 vòng | **Assumption**: với 100 sample, p95 dựa trên 5 giá trị chậm nhất (20 vòng thì chỉ còn 1–2) |

Lệnh baseline và lệnh chạy chính thức đã ghi trong `load.md` §3. Không dùng `-f`. Không cần `sample_filter` vì plan không có setUp.

AI-02: thêm dòng **#40**; ghi việc bạn duyệt dữ liệu kèm 2 lưu ý vào dòng #39 (`95b2ee5`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Ngoài việc sửa theo 2 lưu ý, chỉ thêm `load.md` §1–§3 và AI-02 | – |
| The previous step is committed before this one starts | 2 | `git status` sạch; việc duyệt dữ liệu ở commit `7ebbb66` | – |
| The human's corrections from the last reply are applied | 2 | Mỗi lưu ý một commit: `78c4edc` và `f051daa` | – |
| Human-only content is left to the human | 2 | Mọi Final value đều *waiting* | – |
| Open points are questions | 2 | Xem phần "Cần bạn quyết định" | – |
| Commit and log follow the project rules | 2 | Các commit `[skill]`, `[report]`, `[forms]` riêng, đã push | – |
| Every number has a source or is marked assumption | 2 | Cột Justification của `load.md` §1–§3 | – |
| No design file is cited as a source | 2 | `workflow.md` chỉ được dẫn cho cách làm; con số lấy từ nguồn, code hoặc `.jtl` | – |
| The reasons do not contradict the design | 2 | Tải tăng bằng `think_scale`; số thread không bị giới hạn bởi tài khoản | – |
| Durations match the load profile | 2 | 350 = 50 + 300, một thread group | – |
| Pass criteria are set before the official run | 1 | Đã có đề xuất | Chờ bạn chốt |
| The offered load is computed | 2 | ≈ 11,4 req/s | – |
| Accounts ≥ the threads of the plan | N/A | Không có tài khoản (`workflow.md` §2.1) | – |
| Every row of the design template is filled | 2 | §1–§3 điền đủ; §4–§5 để cho các bước sau | – |

**Gate: blocked by "Pass criteria are set before the official run"**. Mục này chỉ chờ bạn chốt.

### Cần bạn quyết định

- **Think-time**
  - Vấn đề: t = 4 s và t = 3 s đang là ước lượng.
  - Vì sao bạn quyết: chỉ bạn bấm giờ được thao tác thật.
  - Lựa chọn: (a) giữ, ghi là assumption; (b) bạn tự bấm giờ 2 thao tác trên web 2–3 lần, khi đó t thành số đo.
  - Đề xuất: **(a)** cho video demo, vì Task 1 cũng để think-time là assumption. Nếu muốn mọi số có căn cứ thì chọn (b).
- **Tiêu chí p95**
  - Vấn đề: có thêm sàn "+5 ms" hay không.
  - Vì sao bạn quyết: đây là ngưỡng đạt/không đạt.
  - Lựa chọn: (a) max(2×base, base+5 ms); (b) 2 × base như Task 1.
  - Đề xuất: **(a)**, vì base chỉ khoảng 2 ms và JMeter đo theo ms nguyên.
- **Cái gì chỉ ghi lại, không chấm**
  - Vấn đề: throughput so với tải đề xuất, CPU, bộ nhớ, số response > 10 s.
  - Đề xuất: **chỉ ghi lại**, như Load của Task 1.
- **Các thông số còn lại** (50 thread, 50/300/350 s, timeout, Summary Report, baseline 100 vòng)
  - Đề xuất: **đồng ý**.

**Bước tiếp theo:** Generate the plan cho Load. Bạn gõ quyết định của mình, rồi "bước Generate the plan cho Load".
```

- **Used in:** `HW05_Report.md` §10 (giới hạn), `data.md` §3, `test-plans/skill-demo/design/load.md` §1–§3; AI-02 Artifact #40

---

## Prompt129 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:33 01/12/2026
- **Output received:** 03:35 01/12/2026
- **Feature / step:** Skill demo – Generate the plan Load (performance-testing)
- **Purpose:** Chốt thông số Load, sinh plan Load
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, bước Generate the plan cho Load
```

- **AI output (verbatim):**

```text
Ghi các quyết định vào `load.md` (một commit riêng), rồi sinh plan. Mình đọc plan Load của Task 1 để giữ cùng cấu trúc các phần tử đã chạy được trên JMeter 5.6.3.
Bash Read the head of the Task 1 Load plan
Bash Locate main thread group, samplers and listener
Bash Read status check, search/detail samplers and listener
Bash Fill final values from the approved proposals
Dòng pacing cũng là assumption nhưng chưa được gắn nhãn; sửa lại cho đúng.
Bash Mark pacing as assumption and commit decisions
Giờ sinh plan theo từng mục "Generate the plan" của skill.
Write /home/hg/source/software-testing/week05/test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx
Chỉ kiểm XML có hợp lệ không (không chạy plan, vì chạy là việc của bước review), rồi commit plan đúng như vừa sinh.
Bash Check the plan XML is well-formed
Bash Parse the XML and commit the generated plan
Bash Add AI-02 rows, commit and push
## Bước Generate the plan — Load (skill demo, read-heavy)

**Quyết định của bạn đã được ghi:** Final value trong `load.md` giờ là các giá trị đề xuất, vẫn giữ nhãn assumption ở các dòng think-time, threads, timeout, pacing, tiêu chí p95 và số vòng baseline (`eb12883`).

**Plan đã được lưu đúng như lúc sinh:** [23120046_ReadHeavy_Load_20261201.jmx](test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx), commit `fa91d3e`, đã push. Plan **chưa chạy lần nào**; mình chỉ kiểm XML hợp lệ. Các lần chạy kiểm là việc của bước review.

| Phần tử | Nội dung |
| --- | --- |
| Thông số | Đều là property `${__P(…)}`, mặc định = Final value: threads 50, rampup 50, duration 350, loops -1, think_scale 1, host, port, connect_timeout 5000, response_timeout 30000. Baseline và lần chạy chính thức chỉ khác nhau ở các `-J…` |
| Comment của plan | Lệnh baseline và lệnh chạy chính thức, giống từng chữ với `load.md` §3 |
| HTTP Request Defaults | Host, port và 2 timeout đều là property. Plan của Task 1 để timeout là hằng số; plan này làm theo skill |
| setUp | Không có (`workflow.md` §4) |
| CSV Data Set | `../../data/skill-demo/search.csv`: UTF-8, đọc tên cột từ header, các thread dùng chung, recycle |
| Thread group | Gặp lỗi thì sang vòng tiếp theo (Start Next Thread Loop); bật scheduler |
| Kiểm status | Một JSR223 kiểm 200 cho mọi sampler, vì không bước nào tự kiểm status của mình |
| `01 Search products` | Timer 2–8 s đặt trước sampler. Tham số `search` luôn được URL-encode. Extractor lấy `product_id` từ chính response, mặc định `NOT_FOUND`. Assertion: danh sách `$[*].id` phải chứa `expected_id` |
| `02 Product detail` | Timer 1,5–6 s. Path dùng `product_id` vừa lấy được. Assertion: `$.id` = `expected_id` và `$.name` = `expected_name` |
| Listener | Summary Report, tên file để trống (vì vậy lệnh chạy không dùng `-f`) |

AI-02: thêm dòng **#41**, cột đánh giá ghi "chờ review"; ghi các quyết định của bạn vào dòng #40 (`cd8ee22`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ có Final value trong `load.md`, file `.jmx` và AI-02 | – |
| The previous step is committed before this one starts | 2 | `95b2ee5` đã push trước khi bắt đầu | – |
| The human's corrections from the last reply are applied | 2 | Các quyết định đã vào `load.md` (`eb12883`), commit riêng | – |
| Human-only content is left to the human | 2 | Đánh giá của plan để "chờ review"; cột SV để `[SV điền]` | – |
| Open points are questions | 2 | Không có quyết định mới | – |
| Commit and log follow the project rules | 2 | `[skill][design]`, `[skill][plan]`, `[forms]` là các commit riêng, đã push | – |
| Parameters are properties with the final values as defaults | 2 | Các `${__P(…)}` trong Thread Group, User Defined Variables và HTTP Request Defaults | – |
| The plan follows the workflow exactly | 2 | Thứ tự `01 Search products` → `02 Product detail` đúng `workflow.md` §1 | – |
| Content assertions on every measured sampler | 2 | Search: 1 assertion nội dung; detail: 2 assertion nội dung | Review phải chứng minh các assertion fail khi response sai |
| Named status failures survive in the CSV `.jtl` | N/A | Không sampler nào tự kiểm status (không có login) | – |
| Fresh-state check in setUp | N/A | Không ghi dữ liệu, không có setUp (`workflow.md` §4) | – |
| A failed step ends the iteration | 2 | `on_sample_error` = `startnextloop` | – |
| One listener of the scenario's report view | 2 | Summary Report | – |
| The commands in the plan comment equal those in the design file | 2 | Giống từng chữ với `load.md` §3; không có `-f` | Review chạy mỗi lệnh 2 lần |
| The generated plan is committed before the review | 2 | `fa91d3e` | – |
| Every request has a timeout | 2 | `connect_timeout` và `response_timeout` trong HTTP Request Defaults; không sampler nào ghi đè | – |
| Each timer precedes its sampler | 2 | Mỗi Uniform Random Timer nằm dưới đúng sampler mà nó đứng trước, tính theo `think_scale` | Review đo khoảng nghỉ thực tế |
| setUp samples can be filtered out | N/A | Không có setUp | – |
| Several main thread groups run at the same time | N/A | Chỉ có một thread group chính | – |

**Gate: passed**

### Cần bạn quyết định

Không có quyết định mới ở bước này. Plan được giữ nguyên bản để bước review cho thấy AI sai ở đâu (nếu có).

**Bước tiếp theo:** Review the plan cho Load. Bước này chạy các check trên bản nháp của plan và trên backend vừa khởi động lại:
- smoke, kèm đo size response của `Pro`
- think-time
- assertion phải fail với `zzzz`, `9999`, `iPhone'`
- chạy lệnh đúng như đã ghi, 2 lần
- đối chiếu các con số với nguồn
- report view

Bạn gõ "bước Review the plan cho Load".
```

- **Used in:** `load.md` (Final value), `test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx` (bản AI sinh); AI-02 Artifact #41

---

## Prompt130 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:37 01/12/2026
- **Output received:** 03:55 01/12/2026
- **Feature / step:** Skill demo – Review the plan Load (performance-testing)
- **Purpose:** Review plan Load bằng các lần chạy kiểm: smoke, size `Pro`, think-time, assertion fail, lệnh chạy 2 lần, số liệu
- **Prompt (verbatim):**

```text
bước Review the plan cho Load
```

- **AI output (verbatim):**

```text
Plan vừa thay đổi trên đĩa sau khi bạn mở nó, nên mình kiểm tra thay đổi đó trước khi review.
Bash Check what changed in the plan file
Bash Read Task 1 Load check-run table
Bash Prepare scratch plan copy and backend wrapper
Bash Run smoke check and list every sample
Bash Compare Pro vs one-product search times over 300 iterations
Bash Measure think-time gaps at multiplier 0 and 1
Bash Run wrong-answer checks A and B and show failures
Lệnh bị chặn vì có `rm` dùng biến shell. Mình viết lại: đường dẫn ghi rõ, tên file `.jtl` mới (nên không cần xóa), không dùng `bash -c`.
Bash Write bad CSVs and the two check plan copies
Bash Run wrong-answer checks A and B and show failures
Bash Rerun the wrong-name row with XML assertion results
Bash Test whether the leading space breaks JMeter loading
Bash Compare plan defaults and commands with load.md
Bash Run the exact official command once (350 s)
Trong lúc lần chạy 350 s đang chạy, mình ghi kết quả các check đã xong vào `load.md` §4. Đọc lại phần đó trước, vì file đã đổi sau lần chỉnh trước.
Bash Locate section 4 lines in load.md
Lần chạy báo xong ngay, sớm hơn nhiều so với 350 s, nên mình xem log.
Bash Read the run-command log
Bash Create parent folders and rerun the exact command
Lệnh đang chạy 350 s. Trong lúc chờ, mình ghi kết quả các check vào `load.md` §4.
Read /home/hg/source/software-testing/week05/test-plans/skill-demo/design/load.md
Edit /home/hg/source/software-testing/week05/test-plans/skill-demo/design/load.md
Edit /home/hg/source/software-testing/week05/test-plans/skill-demo/design/load.md
Bash Fix the port line reference and the unverified claim
Đã sửa xong. Lần chạy lệnh chính thức thứ hai vẫn đang chạy (khoảng 6 phút); mình chờ thông báo rồi mới ghi kết quả check "Run command".
Bash Read result of the exact-command run and its stats
Bash Rerun without deleting old results
Bash Delete check results and run the command a second time
Lần chạy thứ hai đầy đủ (350 s) đang chạy. Khi có thông báo, mình sẽ ghi kết quả, xóa sạch các thư mục kết quả để chừa chỗ cho lần chạy chính thức, rồi chốt bước review.
Bash Read the second run result and stats
Bash Remove check-run outputs from the official folders
Bash Record run-command result and commit the review
Bash Add AI-02 review row, commit and push
## Bước Review the plan — Load (skill demo, read-heavy)

Review chạy trên plan đúng như lúc sinh (`fa91d3e`), mỗi check trên một backend vừa khởi động lại. Kết quả nằm ở [load.md §4](test-plans/skill-demo/design/load.md), commit `1de75c9`, đã push. **Plan chưa được sửa gì**, chờ bạn quyết định.

### Kết quả các check

| Check | Kết quả |
| --- | --- |
| Smoke | 3 thread × 5 vòng = 30 sample, **0 lỗi**. Dùng 5 vòng để đọc hết 15 dòng CSV. Tiếng Việt được gửi đúng: `B%C3%A0n+ph%C3%ADm` |
| Size của `Pro` (lưu ý của bạn) | **827 bytes**, so với 450–480 bytes của các từ khóa ra 1 sản phẩm. Đo thêm 300 vòng: `Pro` có p95 2 ms, các từ khóa khác p95 3 ms, nên **`Pro` không chậm hơn** |
| Think-time | Hệ số 1: trước search 2,5–6,2 s (khoảng đặt 2–8 s), trước detail 2,3–5,7 s (khoảng đặt 1,5–6 s). Hệ số 0: 1–3 ms; riêng vòng đầu khoảng 120 ms, có lẽ là khởi động lạnh |
| Assertion fail khi response sai | `zzzz` → fail, found `[]`. `iPhone` nhưng chờ id 2 → fail, found `[1]`. `iPhone'` → fail `STATUS 500`. `NOT_FOUND` (trả `200 {}`) → fail `No results for path`. **Sai tên sản phẩm → fail nhưng message trong `.jtl` bị rỗng** (lỗi 1) |
| Run command | Lần đầu **dừng ngay vì chưa có thư mục `reports/skill-demo/`** (lỗi 2). Sau khi tạo thư mục, chạy được 2 lần đầy đủ: 3 656 và 3 729 sample, 0 lỗi, p95 2 ms. Nếu không xóa kết quả cũ thì JMeter chặn và `.jtl` cũ không bị đụng tới. Kết quả của các lần check đã được xóa, thư mục để trống cho lần chạy chính thức |
| Numbers | 9 property và các timer khớp `load.md`; 2 lệnh trong comment của plan giống từng chữ |
| Accounts / Lockout / Stale state / Same workflow | N/A, đã ghi lý do |
| Report view | **Bạn làm trong GUI**: mở plan → chọn "Summary Report (Load report view)" → *Browse…* → `scratch/skill-demo/review/smoke.jtl`, không save plan. Chỉ được thấy 2 label `01` và `02` |

### Những gì AI sai hoặc bỏ sót

| # | Lỗi | Vì sao (đề xuất) | Cách sửa (đề xuất) |
| ---: | --- | --- | --- |
| 1 | `02 Product detail` có 2 assertion JSON. Assertion `$.id` đạt nhưng để lại message **rỗng**, và `.jtl` CSV giữ chính message rỗng đó, nên khi sai sản phẩm thì **không còn lý do fail** trong file kết quả. Skill yêu cầu mỗi sampler chỉ một assertion nội dung | Giới hạn của model: thêm một assertion cho mỗi trường, không theo quy tắc "one per sampler" của skill | Giữ một assertion `$.name` = `expected_name`, bỏ `$.id`. Tên sản phẩm trong seed là duy nhất, và id trên URL chính là id mà search trả về. Sau khi sửa sẽ kiểm lại rằng `200 {}` vẫn fail |
| 2 | Các bước chạy chỉ ghi "kiểm thư mục rỗng", không tạo thư mục cha, nên trên một bản clone mới lệnh dừng ngay | Giới hạn của model: chép các bước của Task 1, nơi `reports/` đã có sẵn | Thêm `mkdir -p results/skill-demo/load reports/skill-demo scratch/skill-demo` vào §3 và §5; giữ nguyên lệnh chạy |

AI-02: thêm dòng **#42** cho bước review; dòng #41 đổi đánh giá thành INCOMPLETE (đề xuất), vì plan có 2 lỗi (`3bcaae1`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ ghi `load.md` §4 và AI-02; plan chưa sửa | – |
| The previous step is committed before this one starts | 2 | `cd8ee22` đã push. Thay đổi duy nhất chưa commit là dấu cách trong `.jmx`, không do agent | Xem phần quyết định |
| The human's corrections from the last reply are applied | 2 | Đã đo size của `Pro` như lưu ý ở bước Test data | – |
| Human-only content is left to the human | 2 | Cột "Vì sao" và "Cách sửa" ghi (proposed); "Decided by" để *waiting* | – |
| Open points are questions | 2 | Xem phần "Cần bạn quyết định" | – |
| Commit and log follow the project rules | 2 | `[skill][review]` và `[forms]` là 2 commit riêng, đã push | – |
| Every check of the skill's table was run or marked N/A with a reason | 1 | Đủ, trừ check Report view vì cần GUI | Bạn kiểm trong GUI |
| Assertions were shown to fail on wrong answers | 2 | Cả 4 assertion đều fail khi có response sai, kèm lệnh và giờ chạy | – |
| Lockout and stale state were tested | N/A | Không có login, không ghi dữ liệu (`workflow.md` §4) | – |
| Every finding is in the review table | 2 | §4.2 có 2 dòng | – |
| Only agreed fixes were applied, then re-checked | 1 | Chưa sửa gì | Sửa sau khi bạn quyết |

**Gate: blocked by "Only agreed fixes were applied, then re-checked"**. Điểm chặn này chỉ chờ bạn quyết định 4 mục dưới, và chờ bạn kiểm Report view.

### Cần bạn quyết định

- **Lỗi 1 (assertion của detail)**
  - Vì sao bạn quyết: bạn chốt cách sửa và nguyên nhân.
  - Lựa chọn: (a) chỉ giữ `$.name`; (b) thay cả hai bằng một JSR223 kiểm cả id lẫn name, ghi một message chung; (c) giữ nguyên và chấp nhận mất message.
  - Đề xuất: **(a)**, đơn giản và đúng quy tắc "mỗi sampler một assertion". Nguyên nhân đề xuất: giới hạn của model.
- **Lỗi 2 (thư mục)**
  - Lựa chọn: thêm `mkdir -p` vào các bước, hoặc không.
  - Đề xuất: **thêm**. Nguyên nhân đề xuất: giới hạn của model.
- **Label `Pro`**
  - Theo lưu ý của bạn: số đo cho thấy `Pro` không chậm hơn (p95 2 ms so với 3 ms), size 827 bytes so với 450–480 bytes.
  - Đề xuất: **giữ chung 1 label search**.
- **Dấu cách thừa trước `<?xml`** trong `.jmx`
  - Đây không phải thay đổi của agent; có vẻ phát sinh khi bạn mở file trong IDE. JMeter vẫn đọc được.
  - Đề xuất: **bỏ đi** (`git checkout -- test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx`), để plan đã review chỉ khác bản AI sinh ở các chỗ sửa. Mình làm khi bạn đồng ý.

**Bước tiếp theo:** áp dụng các cách sửa bạn chọn, kiểm lại smoke và check assertion, rồi commit plan đã review. Sau đó là bước Baseline.
```

- **Used in:** `load.md` §4; AI-02 Artifact #42

---

## Prompt131 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:58 01/12/2026
- **Output received:** 04:00 01/12/2026
- **Feature / step:** Skill demo – Sửa plan + Baseline Load (performance-testing)
- **Purpose:** Chốt 2 cách sửa, bỏ dấu cách thừa, giữ 1 label search, chạy baseline
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, sửa plan rồi bước Baseline
```

- **AI output (verbatim):**

```text
Thứ tự làm: bỏ dấu cách thừa → sửa lỗi 1 (một commit) → sửa lỗi 2 (một commit) → ghi các quyết định → chạy lại các check bị ảnh hưởng → Baseline.
Bash Drop the stray space and locate detail assertions
Đã bỏ dấu cách thừa. **Sửa lỗi 1**: bỏ assertion `$.id`, chỉ giữ một assertion `$.name` cho detail.
Read /home/hg/source/software-testing/week05/test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx
Edit /home/hg/source/software-testing/week05/test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx
Kiểm lại lỗi 1 trên bản copy mới của plan đã sửa:
- smoke;
- dòng sai tên (lần C trước đây, giờ với CSV output);
- `NOT_FOUND` → `200 {}` (lần B).
Bash Re-run smoke and wrong-answer checks on the fixed plan
Bash Find the rows to update in load.md
Bash Record fix 1 in the review table and commit with the plan
**Sửa lỗi 2**: thêm bước tạo thư mục vào §3 (baseline và lệnh chính thức) và §5.
Read /home/hg/source/software-testing/week05/test-plans/skill-demo/design/load.md
Bash Add folder creation steps and commit fix 2
Ghi quyết định về label `Pro` vào `data.md`, kèm số đo.
Bash Record the Pro label decision and push
Các cách sửa đã commit và push. Giờ đến **bước Baseline**: tạo thư mục, kiểm đầu ra chưa tồn tại, khởi động lại backend, chạy đúng lệnh ở §3.
Bash Run the baseline on a fresh backend
Bash Compute p95_base with jtl_stats and cross-check the report
Bash Read p95 from the dashboard statistics.json
Kết quả của script và của HTML report khớp nhau ở mọi label. Mình ghi kết quả vào `load.md` §3, kèm ngưỡng p95 tính từ tiêu chí đã chốt.
Bash Record the baseline result and commit
Bash Update AI-02 rows, commit and push
## Sửa plan, rồi bước Baseline — Load (skill demo, read-heavy)

### Plan đã sửa theo các quyết định của bạn (mỗi quyết định một commit, đã push)

| Quyết định | Commit | Đã kiểm lại |
| --- | --- | --- |
| Lỗi 1: detail chỉ còn một assertion `$.name` = `expected_name` | `15c35a1` | Trên plan đã sửa: sai tên sản phẩm → `.jtl` CSV có message đầy đủ (`expected to be 'iPhone 15 Pro Max', but found 'MacBook Pro M3'`); `200 {}` → `No results for path: $['name']`; smoke 30 sample, 0 lỗi |
| Lỗi 2: `mkdir -p` các thư mục kết quả trước baseline và trước lần chạy chính thức (`load.md` §3, §5) | `3e44399` | Lệnh baseline chạy được. Lưu ý: `scratch/skill-demo/` đã có sẵn từ lúc review, nên lần này chưa thử được tình huống thư mục bị thiếu |
| Giữ chung 1 label search, kèm số đo size và thời gian | `93a7f60` | – |
| Bỏ dấu cách thừa trước `<?xml` | – | Đã khôi phục bản đã commit; plan đã review chỉ khác bản AI sinh ở assertion của detail |

### Baseline

Lệnh chạy đúng như `load.md` §3. Backend vừa khởi động lại; đã kiểm PID qua thư mục làm việc và dừng sau khi chạy xong.

Thời gian: **03:59:35.569 – 03:59:36.289**. Kết quả: 200 sample, **0 lỗi**. Commit `6518cf7`.

| Label | Samples | p95_base | Max | Ngưỡng p95 cho lần chạy chính thức |
| --- | ---: | ---: | ---: | ---: |
| 01 Search products | 100 | **3,00 ms** | 44 ms | **8,00 ms** |
| 02 Product detail | 100 | **2,95 ms** | 4 ms | **7,95 ms** |

- Số liệu do `jtl_stats.py` tính, khớp `statistics.json` của HTML report (*95th pct* 3,00 / 2,95 / 3,00).
- Max 44 ms của search là sample đầu tiên (khởi động lạnh). Nó kéo p99 lên 43,59 ms nhưng không ảnh hưởng p95.
- Sàn "+5 ms" đã có tác dụng thật: nếu chỉ dùng ×2 thì ngưỡng của search là 6 ms; với sàn, ngưỡng là 8 ms.

AI-02: thêm dòng **#43**; ghi các quyết định của bạn vào dòng #42 (`163fb9f`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Các cách sửa đã duyệt, baseline và AI-02 | – |
| The previous step is committed before this one starts | 2 | Các cách sửa đã commit (`15c35a1`, `3e44399`, `93a7f60`) trước khi chạy baseline | – |
| The human's corrections from the last reply are applied | 2 | Đủ 4 quyết định, mỗi quyết định một commit hoặc một lần khôi phục | – |
| Human-only content is left to the human | 2 | Cột duyệt của dòng #43 để `[SV điền]` | – |
| Open points are questions | 2 | Xem phần "Cần bạn quyết định" | – |
| Commit and log follow the project rules | 2 | `[skill][review]`, `[skill][data]`, `[skill][run]`, `[forms]`; đã push | – |
| Only agreed fixes were applied, then re-checked | 2 | Lỗi 1 kiểm lại bằng 3 lần chạy; lỗi 2 kiểm qua lần chạy baseline | – |
| Fresh backend, 1 thread, no think-time, the decided iterations | 2 | Backend khởi động 03:59:33; `-Jthreads=1 -Jthink_scale=0 -Jloops=100`; 100 sample mỗi label | – |
| p95 from the analysis script, checked against the report | 2 | `jtl_stats.py` khớp `statistics.json`; có giờ của sample đầu và sample cuối | – |
| Result in the scenario design file | 2 | `load.md` §3, không ghi vào `workflow.md` | – |

**Gate: passed**

### Cần bạn quyết định

- **Kiểm Report view (bạn làm)**
  - Đây là check duy nhất của review còn mở. Skill yêu cầu làm **trước lần chạy chính thức**, vì sau khi chạy thì không được sửa plan nữa.
  - Cách làm: mở plan trong JMeter GUI → chọn "Summary Report (Load report view)" → *Browse…* → `scratch/skill-demo/review/fix_smoke.jtl` → **không save plan**.
  - Kết quả mong đợi: chỉ có 2 label `01 Search products` và `02 Product detail`.
  - Bạn cho mình biết kết quả để ghi vào `load.md` §4.1.

**Bước tiếp theo:** Official run cho Load. Mình sẽ đưa đủ các bước để bạn tự chạy cạnh `htop`: tạo thư mục, khởi động lại backend và lấy PID, kiểm thư mục rỗng, chạy lệnh, chụp ảnh. Bạn gõ kết quả kiểm Report view, rồi "bước Official run cho Load".
```

- **Used in:** `.jmx` đã review, `load.md` §3–§4, `data.md` §3; AI-02 Artifact #42 (cột SV), #43

---

## Prompt132 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:03 01/12/2026
- **Output received:** 04:03 01/12/2026
- **Feature / step:** Skill demo – Report view (performance-testing)
- **Purpose:** Hỏi lệnh mở JMeter GUI để kiểm report view
- **Prompt (verbatim):**

```text
lệnh mở jmeter gui
```

- **AI output (verbatim):**

````text
Chạy lệnh này trong terminal, ở thư mục `week05/`:

```bash
cd /home/hg/source/software-testing/week05
jmeter -t test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx &
```

`-t` mở GUI và nạp sẵn plan; `&` để terminal vẫn dùng được. JMeter in vài dòng WARN lúc khởi động, không sao.

**Sau khi GUI mở:**
1. Ở cây bên trái, chọn **Summary Report (Load report view)**.
2. Ở ô *Write results to file / Read from file*, bấm **Browse…** rồi chọn `scratch/skill-demo/review/fix_smoke.jtl`.
3. Kiểm: bảng chỉ có 2 dòng `01 Search products`, `02 Product detail` (cộng dòng TOTAL), mỗi dòng 15 sample, Error % = 0.
4. Đóng JMeter. Nếu nó hỏi lưu thay đổi thì chọn **No**: plan đã review không được sửa, và bước Browse… đã ghi tên file vào listener.

Nếu muốn, bạn chụp màn hình bảng này vào `evidence/skill-demo/`, ví dụ `report-view-check.png`. Sau đó gõ kết quả cho mình, rồi "bước Official run cho Load".
````

- **Used in:** not used (trả lời lệnh; kết quả kiểm ghi ở `load.md` §4.1 lượt sau)

---

## Prompt133 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:05 01/12/2026
- **Output received:** 04:13 01/12/2026
- **Feature / step:** Skill demo – Official run Load (performance-testing)
- **Purpose:** Báo report view đúng 2 label, chạy chính thức Load không chụp ảnh
- **Prompt (verbatim):**

```text
report view đúng 2 label, bước Official run cho Load
ko cần chụp màn hình, chạy tiếp
```

- **AI output (verbatim):**

```text
Ghi kết quả check Report view trước, rồi chuẩn bị lần chạy chính thức. Mình xem script đo tài nguyên để lần chạy có bằng chứng CPU/RAM của backend.
Bash Read the resource monitor script
Bash Record report view check, prepare empty folders
Bash Start the backend for the official run
Bash Verify the backend PID, folder and port
Bash Record backend CPU and memory each second
Bash Run the official read-heavy Load test (350 s)
Kiểm tra script ghi tài nguyên đã bám đúng PID của backend:
Bash Check the resource monitor attached to the backend
Script đang ghi đúng PID 3394733. Lần chạy chính thức bắt đầu khoảng 04:05:5x và kéo dài 350 s. Khi có thông báo xong, mình sẽ dừng script ghi tài nguyên và backend, tính thống kê rồi commit kết quả.
Bash Read the official run log
Lần chạy xong (exit 0), có `.jtl` và HTML report. Giờ dừng script ghi tài nguyên rồi dừng backend theo đúng PID.
Bash Stop the resource monitor and the backend by PID
Bash Check pidstat and stop the backend by PID
Bash Compute official run statistics and cross-check the report
Bash Show p95 per 30 s window and current machine load
Bash Backend CPU per 30 s window of the run
Bash Check files are tracked and read section 5
Bash Record the official run and commit results together
Bash Fix wording, add AI-02 row, commit and push
## Bước Official run — Load (skill demo, read-heavy)

Kết quả check Report view đã ghi vào `load.md` §4.1 (`1f98126`). Lần chạy chính thức đã xong; `.jtl`, HTML report và log tài nguyên ở cùng một commit `725cf03`, đã push.

### Lần chạy

| Mục | Giá trị |
| --- | --- |
| Thời gian | 04:05:58 – 04:11:46, lệnh đúng như §3, exit 0 |
| Trước khi chạy | Đã tạo thư mục; `results/…/load/` trống, `reports/…/load/` chưa có. Backend mới, PID 3394733 (đã kiểm thư mục làm việc và cổng 3000) |
| `.jtl` / report | [results/skill-demo/load/…jtl](results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl), [reports/skill-demo/load/index.html](reports/skill-demo/load/index.html). Không sửa tay; `jtl_stats.py` khớp `statistics.json` |
| Tài nguyên | [evidence/skill-demo/resources.csv](evidence/skill-demo/resources.csv), 347 dòng trong khoảng chạy. Không có ảnh chụp, theo ý bạn |
| 403 | N/A: không có login, `.jtl` chỉ có mã 200 |

### So với tiêu chí đã chốt

| Label | Samples | Lỗi | p95 | Ngưỡng | p99 | Max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 Search products | 1 844 | 0 | **10 ms** | 8,00 ms | 15 | 67 |
| 02 Product detail | 1 825 | 0 | **9 ms** | 7,95 ms | 13 | 70 |

- **Tiêu chí lỗi: đạt (đề xuất).** 0 / 3 669 sample lỗi.
- **Tiêu chí p95: không đạt (đề xuất).** Cả 2 label đều vượt ngưỡng.
- Chỉ ghi lại, không chấm:
  - throughput 10,55 req/s (tải đề xuất 11,4 req/s, có tính cả thời gian ramp-up);
  - 0 response > 10 s;
  - CPU backend trung bình 3,1 %, cao nhất 29 %;
  - RSS 69,3 → 84,5 MB (+1,69 MB/phút).

**p95 không cao suốt lần chạy mà tăng theo từng đợt.** Theo từng cửa sổ 30 s: 3, 3, 4, **13, 12**, 7, 3, 2, 2, 2, **10, 15** ms. Trong khi đó số thread (50) và tải (≈ 11 req/s) giữ nguyên.

Những gì đã biết:
- Trong các đợt p95 cao, CPU của backend cũng tăng (3,8–10 %, so với khoảng 2 %).
- Hai lần kiểm lúc review dùng đúng lệnh này có p95 2 ms.
- Trên máy lúc đó còn một app Node.js khác dùng 53 % CPU, cùng OBS, Docker, Firefox và VS Code.

Mình **chưa xác định được nguyên nhân** và không đoán trong file. Phần này dành cho bước phân tích.

**Một sơ suất của agent:** lệnh dừng script ghi tài nguyên dùng `pgrep -f`, mẫu này khớp luôn shell của chính lệnh đó nên lệnh tự dừng giữa chừng. Script ghi tài nguyên vẫn đã dừng, và backend được dừng theo đúng PID ở lệnh tiếp theo. Lần chạy và các file kết quả không bị ảnh hưởng. Đã ghi vào AI-02.

AI-02: thêm dòng **#44** (`31ce2f4`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Report view, lần chạy, §5, AI-02 | – |
| The previous step is committed before this one starts | 2 | `163fb9f` đã push; `git status` sạch | – |
| The human's corrections from the last reply are applied | 2 | Kết quả Report view đã ghi; không chụp ảnh theo ý bạn | – |
| Human-only content is left to the human | 2 | Verdict ghi (proposed); nguyên nhân p95 để mở | – |
| Open points are questions | 2 | Xem phần "Cần bạn quyết định" | – |
| Commit and log follow the project rules | 2 | `.jtl`, report và log tài nguyên chung một commit `[skill][run]`; AI-02 commit riêng | – |
| Fresh backend, empty result folders | 2 | Backend khởi động 04:05:41, PID đã kiểm; thư mục đã kiểm lúc 04:05 | – |
| CLI run with the commands of the design file | 2 | Lệnh §3 nguyên văn: interval 5, granularity 5000, `statistic_window=-1` | – |
| Tool and resource monitor in one screenshot | 0 | Bạn chọn không chụp. Thay bằng log CPU/RSS mỗi giây | Bạn quyết định (xem dưới) |
| Refused logins counted | N/A | Không có login; `.jtl` chỉ có mã 200 | – |
| Results are untouched | 2 | `.jtl` và report đúng như JMeter ghi; đã đối chiếu với script | – |

**Gate: blocked by "Tool and resource monitor in one screenshot"**. Điểm chặn này chờ bạn quyết định.

### Cần bạn quyết định

- **Verdict của lần chạy Load**
  - Vì sao bạn quyết: verdict là của bạn.
  - Lựa chọn:
    - (a) Giữ lần chạy này, verdict **không đạt p95**, kèm bảng p95 theo cửa sổ.
    - (b) Coi lần chạy là không hợp lệ (máy bị nhiễu), xóa và chạy lại.
  - Đề xuất: **(a)**. Lần chạy hoàn thành bình thường và không có lý do được ghi lại nào để loại nó; chạy lại cho đến khi đạt là chọn lọc kết quả. Nguyên nhân sẽ được tìm ở bước phân tích.
- **Ảnh chụp màn hình**
  - Vấn đề: skill yêu cầu ảnh JMeter + `htop` cùng khung, nhưng lần này không có.
  - Lựa chọn: (a) chấp nhận log CPU/RSS thay ảnh và ghi vào phần giới hạn; (b) dùng một khung hình từ video bạn đang quay, nếu có quay lần chạy này.
  - Đề xuất: **(b) nếu có khung hình, không thì (a)**.

**Bước tiếp theo:** theo kế hoạch, phần còn lại của video là tạo plan Stress và Spike, rồi dùng skill analyzing-performance-results để làm bước Statistics và đi tìm chỗ AI đọc sai số liệu trên `.jtl` này. Bạn gõ quyết định của mình, rồi "bước Parameters + Generate cho Stress".
```

- **Used in:** `load.md` §4.1, §5; `results/skill-demo/load/`, `reports/skill-demo/load/`, `evidence/skill-demo/resources.csv`; AI-02 Artifact #44

---

## Prompt134 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:15 01/12/2026
- **Output received:** 04:20 01/12/2026
- **Feature / step:** Skill demo – Parameters + Generate Stress (performance-testing)
- **Purpose:** Chốt verdict Load và giới hạn ảnh chụp, probe năng lực, thông số và plan Stress
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, bước Parameters + Generate cho Stress
ko cần thêm ảnh chụp màn hình
```

- **AI output (verbatim):**

```text
Ghi 2 quyết định của bạn trước (verdict và giới hạn về ảnh chụp), mỗi quyết định một commit.
Bash Record the Load verdict and commit
Bash Add the screenshot limitation to the report and commit
Giờ đến **Stress**. Mình đọc cách Task 1 chọn thông số Stress (có lần đo năng lực tối đa), để đi theo cùng phương pháp nhưng với số đo của nhóm read-heavy.
Bash Read Task 1 Stress parameter section
Bash Capacity probe at 1, 4, 16, 64 threads without think-time
Bash See how the Task 1 Stress plan builds its staircase
Write /home/hg/source/software-testing/week05/test-plans/skill-demo/design/stress.md
Kiểm lại hai con số tính tay trong file: cỡ mỗi dòng `.jtl` và khoảng think-time trước detail sau khi làm tròn.
Bash Check jtl row size and rounded timer values
Bash Fix the rounded ranges and commit the Stress design
Bash Generate the Stress plan from the reviewed Load plan
Bash Commit the generated Stress plan and AI-02 row, push
## Bước Parameters + Generate the plan — Stress (skill demo, read-heavy)

**Các quyết định của bạn về Load đã được ghi:**
- Verdict: lỗi **đạt**, p95 **không đạt**, giữ nguyên lần chạy, không chạy lại (`edc809b`).
- Không có ảnh chụp: đã ghi vào phần giới hạn trong [HW05_Report.md §10](HW05_Report.md) (`4119fa6`).

### Đo năng lực trước khi chọn thông số

Lý do phải đo: lần chạy Load chỉ dùng khoảng 3 % CPU, nên không cho biết backend sẽ chậm lại ở mức tải nào. Mình chạy plan Load đã review, không think-time, mỗi mức 20 s, mỗi lần một backend mới:

| Threads | Throughput ở các cửa sổ 5 s cuối (req/s) | p95 | Lỗi |
| ---: | --- | ---: | ---: |
| 1 | 1 578 · 1 970 | 1 ms | 0 |
| 4 | 2 667 · 2 667 | 3 ms | 0 |
| 16 | 2 574 · 2 490 | 11 ms | 0 |
| 64 | 2 598 · 2 653 | 40 ms | 0 |

**Năng lực ≈ 2 600 req/s.** Từ 4 thread trở lên, throughput không tăng thêm mà chỉ thời gian phản hồi tăng. Không có lỗi: mỗi thread chờ response xong mới gửi request tiếp, nên backend quá tải thì chậm đi chứ không báo lỗi.

### Thông số đề xuất

File: [stress.md](test-plans/skill-demo/design/stress.md), commit `95fa974`. Cột Final value đang để *waiting*, chờ bạn chốt.

| Thông số | Đề xuất | Lý do cụ thể |
| --- | --- | --- |
| Cách tăng tải | 5 bậc, mỗi bậc là một bản copy của thread group | ISTQB §4.2.4 (tăng theo bậc). JMeter không có thread group tăng theo bậc nếu không cài plugin |
| Thread mỗi bậc × số bậc | 20 × 5 | **Assumption**: 2 bậc dưới năng lực, 1 bậc bằng, 2 bậc trên |
| `think_scale` | **0,005** | Tính theo công thức ISTQB §4.2.5 để bậc 3 (60 thread) đúng bằng năng lực đo được. Nếu giữ nhịp như Load thì cần khoảng 11 400 thread, một laptop không tạo nổi |
| Ramp-up / hold mỗi bậc | 20 s / 60 s | Ramp-up theo JMeter §3.1. Hold 60 s là **assumption** |
| Tổng thời gian | 400 s | Tính ra: 5 × 80 s; mọi bậc kết thúc cùng lúc |
| Tải mỗi bậc | 874 · 1 749 · 2 623 · 3 497 · 4 372 req/s | Tương ứng 34 · 67 · 101 · 134 · 168 % năng lực |
| Kích thước kết quả | khoảng 800 000 sample, khoảng 120 MB | Ước tính để bạn cân nhắc độ dài hold |
| Tiêu chí | bão hòa: throughput < 90 % tải đặt ra (**assumption**); điểm gãy: lỗi đầu tiên; tải ổn định tối đa: 0 lỗi và p95 ≤ max(2 × base, 100 ms) | Mốc 100 ms là ngưỡng "tức thì" của NN/g |
| Report view | Aggregate Report | Khác Summary Report của Load |
| Baseline | Dùng lại baseline của Load | Cùng plan, cùng các request |

### Plan đã sinh

[23120046_ReadHeavy_Stress_20261201.jmx](test-plans/skill-demo/23120046_ReadHeavy_Stress_20261201.jmx), commit `ebbdb43`, đúng như lúc sinh, **chưa chạy**.

Plan được sinh bằng script từ plan Load đã review:
- 5 bậc: độ trễ 0/80/160/240/320 s, thời lượng 400/320/240/160/80 s, tính từ các property;
- `serialize_threadgroups` = false, để các bậc chạy chồng lên nhau;
- `think_scale` mặc định 0,005;
- listener Aggregate Report;
- sampler, assertion, extractor và timer giữ nguyên.

AI-02: thêm dòng **#45**; ghi quyết định của bạn vào dòng #44 (`ff1a2cd`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Hai bước bạn yêu cầu, mỗi bước một commit | – |
| The previous step is committed before this one starts | 2 | Các quyết định về Load đã commit trước | – |
| The human's corrections from the last reply are applied | 2 | Verdict và giới hạn về ảnh chụp đã ghi | – |
| Human-only content is left to the human | 2 | Final value *waiting*; cách đọc kết quả probe ghi (proposed) | – |
| Every number has a source or is marked assumption | 2 | `stress.md` §1–§2 | – |
| No design file is cited as a source | 2 | Năng lực từ probe; base từ `.jtl` baseline | – |
| Durations match the load profile | 2 | Thời lượng bậc i = 400 − độ trễ của bậc i | – |
| The offered load is computed | 2 | 43,7 req/s mỗi thread | – |
| Pass criteria are set before the official run | 1 | Mới là đề xuất | Chờ bạn |
| Accounts ≥ the threads of the plan | N/A | Không có tài khoản | – |
| Parameters are properties with the final values as defaults | 1 | Mặc định là giá trị đề xuất | Đổi nếu bạn chốt khác |
| The plan follows the workflow exactly | 1 | Sinh từ plan Load đã review | Check "Same workflow" ở bước review |
| Several main thread groups run at the same time | 2 | `serialize_threadgroups` = false | – |
| One listener of the scenario's report view | 2 | Aggregate Report | – |
| The commands in the plan comment equal those in the design file | 2 | Cùng nội dung với `stress.md` §3 | – |
| The generated plan is committed before the review | 2 | `ebbdb43` | – |

**Gate: blocked by "Pass criteria are set before the official run"**. Điểm chặn này chỉ chờ bạn chốt.

### Cần bạn quyết định

- **Các thông số Stress**
  - Lựa chọn: đồng ý tất cả, hoặc nêu chỗ cần đổi.
  - Đề xuất: **đồng ý**.
- **Hold 60 s**
  - Vấn đề: khoảng 120 MB `.jtl` nếu chạy thật.
  - Lựa chọn: (a) 60 s, giống Task 1; (b) 30 s, khoảng 70 MB, vẫn đủ sample cho p95/p99.
  - Đề xuất: **(a)**. Plan này không chạy chính thức trong demo, và giữ giống Task 1 thì so sánh được với nhau.

**Bước tiếp theo:** Review cho Stress, chỉ gồm 2 lệnh check "Same workflow" so với plan Load và một lần smoke ngắn. Sau đó là Parameters + Generate cho Spike. Bạn gõ quyết định, rồi "bước Review cho Stress".
```

- **Used in:** `load.md` §5.1, `HW05_Report.md` §10, `test-plans/skill-demo/design/stress.md`, `23120046_ReadHeavy_Stress_20261201.jmx`; AI-02 Artifact #45

---

## Prompt135 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:21 01/12/2026
- **Output received:** 04:23 01/12/2026
- **Feature / step:** Skill demo – Review Stress (performance-testing)
- **Purpose:** Chốt thông số Stress, kiểm Same workflow + smoke
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, bước Review cho Stress
```

- **AI output (verbatim):**

```text
Ghi các quyết định về Stress trước: Final value = giá trị đề xuất, giữ nguyên nhãn assumption.
Bash Fill Stress final values and commit decisions
Còn 2 dòng là assumption nhưng chưa được gắn nhãn: think-time trước `02` (lý do ghi "Same as above") và ngưỡng bão hòa 90 %. Sửa lại cho đủ:
Bash Mark two remaining assumptions and commit
Giờ đến **Review cho Stress**. Đầu tiên là 2 lệnh "Same workflow" của skill, so với plan Load đã review:
Bash Run the two Same workflow commands
Bash Compare each step subtree with the Load subtree
Bash Smoke-run a scaled-down Stress staircase
Bash Record Stress review, AI-02 row, commit and push
## Bước Review cho Stress (skill demo, read-heavy)

**Các quyết định của bạn đã được ghi:** Final value = giá trị đề xuất, hold 60 s (`495c0a1`). Mình bổ sung nhãn assumption còn thiếu ở 2 dòng: think-time trước detail và ngưỡng bão hòa 90 % (`6377e53`).

### Các check

Phạm vi theo CLAUDE.md "Skill demo": chỉ "Same workflow" và một lần smoke. Kết quả ở [stress.md §4](test-plans/skill-demo/design/stress.md), commit `3153836`, đã push.

| Check | Kết quả |
| --- | --- |
| Same workflow: tên phần tử | Chỉ khác ở tên plan, 5 thread group (`Stress step 1…5`) và listener (Aggregate Report), đúng như skill cho phép |
| Same workflow: số sampler | `01 Search products` ×5, `02 Product detail` ×5, tức mỗi thread group một lần |
| Same workflow: nội dung (kiểm thêm) | Cây con của cả 5 bậc **giống từng ký tự** cây con của plan Load đã review. Phần tử cấp plan chỉ khác tên, comment và `think_scale` = 0,005 |
| Smoke | Bậc thang thu nhỏ chỉ bằng property: 2 thread mỗi bậc, ramp-up 1 s, hold 4 s, tổng 25 s. Kết quả 6 265 sample, **0 lỗi**, p95 2 ms. Các bậc bắt đầu lúc 0 / 4,9 / 9,9 / 15,0 / 20,0 s và đều chạy đến 24,9 s, tức **chồng lên nhau đúng thiết kế**. Khoảng 42 req/s mỗi thread, khớp con số 43,7 req/s đã tính |

**Những gì AI sai hoặc bỏ sót:** không tìm thấy lỗi nào trong phạm vi 2 check này. Bảng có ghi rõ những gì **không** được kiểm vì nằm ngoài phạm vi demo: chạy đủ 400 s, report view trong GUI, chạy lệnh 2 lần.

AI-02: thêm dòng **#46**; dòng #45 ghi quyết định của bạn, đánh giá đổi thành VALID (`780c7bd`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Ghi quyết định, 2 check, AI-02 | – |
| The previous step is committed before this one starts | 2 | `ff1a2cd` đã push | – |
| The human's corrections from the last reply are applied | 2 | Final value đã ghi; bổ sung 2 nhãn assumption còn thiếu | – |
| Human-only content is left to the human | 2 | Cột "Decided by" ghi phạm vi bạn đã chọn; cột duyệt của dòng #46 để `[SV điền]` | – |
| Commit and log follow the project rules | 2 | `[skill][design]`, `[skill][review]`, `[forms]`; đã push | – |
| Every check of the skill's table was run or marked N/A with a reason | 2 | Các check ngoài phạm vi ghi rõ lý do: CLAUDE.md "Skill demo" | – |
| Assertions were shown to fail on wrong answers | N/A | Assertion giống từng ký tự plan Load, và plan Load đã kiểm điều này | – |
| Lockout and stale state were tested | N/A | Không có login, không ghi dữ liệu | – |
| Every finding is in the review table | 2 | §4.2 ghi "không có", kèm những gì chưa kiểm | – |
| The plan follows the workflow exactly | 2 | Kiểm cả tên lẫn nội dung | – |

**Gate: passed**

### Cần bạn quyết định

Không có quyết định mới.

**Bước tiếp theo:** Parameters + Generate cho Spike. Plan Spike cũng dựng từ plan Load đã review: tải nền thấp cộng một đợt tăng đột biến (burst), listener Response Time Graph. Trước khi chọn tải nền, mình sẽ đề xuất lần kiểm "Base alone" của skill (chạy riêng tải nền, không có burst). Bạn gõ "bước Parameters + Generate cho Spike".
```

- **Used in:** `stress.md` §1, §4; AI-02 Artifact #46

---

## Prompt136 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:23 01/12/2026
- **Output received:** 04:25 01/12/2026
- **Feature / step:** Skill demo – Parameters + Generate Spike (performance-testing)
- **Purpose:** Thông số và plan Spike
- **Prompt (verbatim):**

```text
bước Parameters + Generate cho Spike
```

- **AI output (verbatim):**

```text
Đầu tiên mình xem plan Spike của Task 1 khai báo thread group burst và listener Response Time Graph bằng những thuộc tính nào, để dùng cùng các phần tử đã chạy được trên JMeter 5.6.3.
Bash Read Task 1 Spike thread groups, listener and parameters
Bash Read Response Time Graph settings and burst thread group
Viết `spike.md`. Dùng `think_scale` 0,005 như Stress, để đỉnh burst bằng đúng bậc cao nhất của Stress.
Write /home/hg/source/software-testing/week05/test-plans/skill-demo/design/spike.md
Bash Cite the listener section and commit the Spike design
Giờ sinh plan Spike từ plan Load đã review, theo cùng cách đã làm với Stress: 2 bản copy của thread group (base + burst), `think_scale` 0,005, listener Response Time Graph.
Bash Generate the Spike plan from the reviewed Load plan
Bash Commit generated Spike plan and AI-02 row, push
## Bước Parameters + Generate the plan — Spike (skill demo, read-heavy)

### Thông số đề xuất

File: [spike.md](test-plans/skill-demo/design/spike.md), commit `dc9548e`. Cột Final value đang để *waiting*, chờ bạn chốt.

| Thông số | Đề xuất | Lý do cụ thể |
| --- | --- | --- |
| Cách tạo burst | 2 thread group chạy cùng lúc: **base** chạy suốt bài test, **burst** bắt đầu trễ hơn, không ramp-up, chạy ngắn | k6 spike: tải tăng vọt, ramp-up rất ngắn hoặc không có. ISTQB §1.2: sau burst phải quay lại trạng thái ổn định |
| `think_scale` | 0,005, như Stress | **Assumption**: cả 2 thread group dùng chung một biến; nếu giữ nhịp như Load thì burst không thể tới gần năng lực |
| Base | 5 thread, khoảng 219 req/s | **Assumption**: khoảng 8 % năng lực đo được (2 600 req/s), nên p95 trước burst là một mốc sạch để so sánh |
| Burst | 95 thread, đỉnh 100 thread | **Assumption**: đỉnh bằng bậc cao nhất của Stress (khoảng 4 372 req/s ≈ 1,7 × năng lực) |
| Ramp-up base / burst | 5 s / 0 s | JMeter §3.1 cho base; k6 spike ("non-existent ramp-up") cho burst |
| Trước burst / burst / hồi phục | 60 / 30 / 180 s, tổng 270 s | **Assumption**: 55 s đủ khoảng 12 000 sample làm mốc; 30 s là "very brief" theo k6; thời gian hồi phục = 6 × thời gian burst |
| Kích thước kết quả | khoảng 137 000 sample, khoảng 21 MB | Ước tính |
| Report view | Response Time Graph, mỗi điểm 1 s, lọc label `^0[12] .*` | JMeter §18.3.13: biểu đồ theo thời gian, thấy được burst và lúc hồi phục. Khác với 2 view của Load và Stress |
| Tiêu chí hồi phục | 3 cửa sổ 5 s liên tiếp sau giây 90: 0 lỗi và p95 ≤ max(2 × p95 trước burst, p95 trước burst + 5 ms) | **Assumption**. Thêm sàn +5 ms cùng lý do như ở Load (JMeter đo theo ms nguyên) |

### Plan đã sinh

[23120046_ReadHeavy_Spike_20261201.jmx](test-plans/skill-demo/23120046_ReadHeavy_Spike_20261201.jmx), commit `5be5c7f`, đúng như lúc sinh, **chưa chạy**.

Sinh bằng script từ plan Load đã review:
- thread group được nhân thành base và burst; độ trễ và thời lượng lấy từ property;
- `serialize_threadgroups` = false;
- listener Response Time Graph với interval và bộ lọc label như trên.

AI-02: thêm dòng **#47** (`065a349`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Thiết kế và plan, mỗi phần một commit | – |
| The previous step is committed before this one starts | 2 | `780c7bd` đã push | – |
| Human-only content is left to the human | 2 | Final value *waiting* | – |
| Every number has a source or is marked assumption | 2 | `spike.md` §1–§2 | – |
| No design file is cited as a source | 2 | Năng lực lấy từ lần probe (số đo). `stress.md` chỉ được nhắc tới như nơi ghi lần đo, không phải nguồn | – |
| Durations match the load profile | 2 | Base 270 = 60 + 30 + 180; burst trễ 60 s, chạy 30 s | – |
| The offered load is computed | 2 | Base 219, đỉnh 4 372 req/s | – |
| Pass criteria are set before the official run | 1 | Mới là đề xuất | Chờ bạn |
| Accounts ≥ the threads of the plan | N/A | Không có tài khoản | – |
| Parameters are properties with the final values as defaults | 1 | Mặc định là giá trị đề xuất | Đổi nếu bạn chốt khác |
| The plan follows the workflow exactly | 1 | Sinh từ plan Load đã review | Check "Same workflow" ở bước review |
| Several main thread groups run at the same time | 2 | `serialize_threadgroups` = false | – |
| One listener of the scenario's report view | 2 | Response Time Graph | – |
| The commands in the plan comment equal those in the design file | 2 | Cùng nội dung với `spike.md` §3 | – |
| The generated plan is committed before the review | 2 | `5be5c7f` | – |

**Gate: blocked by "Pass criteria are set before the official run"**. Điểm chặn này chỉ chờ bạn chốt.

### Cần bạn quyết định

- **Các thông số Spike**
  - Lựa chọn: đồng ý tất cả, hoặc nêu chỗ cần đổi.
  - Đề xuất: **đồng ý**.
- **Check "Base alone"** (skill đề xuất cho kịch bản burst chồng lên tải nền: chạy plan đủ 270 s với burst = 0 thread)
  - Vì sao bạn quyết: CLAUDE.md giới hạn Spike trong demo chỉ gồm "Same workflow" và smoke; check này tốn thêm khoảng 4,5 phút.
  - Lựa chọn: (a) bỏ qua, ghi N/A theo phạm vi demo; (b) chạy.
  - Đề xuất: **(a)**. Plan không chạy chính thức, nên check này không đổi kết luận nào.

**Bước tiếp theo:** Review cho Spike ("Same workflow" + smoke). Sau đó dùng skill analyzing-performance-results cho `.jtl` của Load. Bạn gõ quyết định, rồi "bước Review cho Spike".
```

- **Used in:** `test-plans/skill-demo/design/spike.md`, `23120046_ReadHeavy_Spike_20261201.jmx`; AI-02 Artifact #47

---

## Prompt137 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:28 01/12/2026
- **Output received:** 04:30 01/12/2026
- **Feature / step:** Skill demo – Review Spike (performance-testing)
- **Purpose:** Chốt thông số Spike, bỏ Base alone, kiểm Same workflow + smoke
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, bước Review cho Spike
```

- **AI output (verbatim):**

```text
Ghi các quyết định về Spike trước: Final value = giá trị đề xuất, check Base alone ghi N/A theo phạm vi demo.
Bash Fill Spike final values and the Base alone row
Bash Commit decisions and run Same workflow checks for Spike
Bash Smoke-run a scaled-down Spike plan
Bash Record Spike review, AI-02 rows, commit and push
## Bước Review cho Spike (skill demo, read-heavy)

**Các quyết định của bạn đã được ghi:** Final value = giá trị đề xuất; check Base alone ghi N/A kèm lý do (ngoài phạm vi demo) (`30da976`).

### Các check

Kết quả ở [spike.md §4](test-plans/skill-demo/design/spike.md), commit `d123036`, đã push.

| Check | Kết quả |
| --- | --- |
| Same workflow: tên phần tử | Chỉ khác ở tên plan, `Spike base` / `Spike burst` và listener (Response Time Graph) |
| Same workflow: số sampler | Mỗi sampler 2 lần, mỗi thread group một lần |
| Same workflow: nội dung | Cây con của base và burst **giống từng ký tự** plan Load đã review |
| Smoke | Thu nhỏ chỉ bằng property: base 2 thread, burst 5 thread, trước burst 5 s / burst 5 s / hồi phục 10 s. Kết quả 2 659 sample, **0 lỗi**. Burst chạy 4,9–9,9 s, base chạy suốt 0–19,8 s. Throughput 81 → **288** → 83 → 82 req/s: tải tăng vọt lúc burst rồi về lại mức base |
| Base alone | N/A, theo quyết định của bạn |

**Những gì AI sai hoặc bỏ sót:** không tìm thấy lỗi nào trong phạm vi 2 check. Bảng có ghi rõ những gì không được kiểm.

AI-02: thêm dòng **#48**; dòng #47 ghi quyết định của bạn, đánh giá đổi thành VALID (`4da4208`).

**Tóm tắt phần dùng skill performance-testing trong demo:** đã sinh đủ 3 plan Load / Stress / Spike cho cùng một workflow. Load được review đầy đủ: tìm ra 2 lỗi thật và đã sửa, chạy baseline, chạy chính thức. Stress và Spike được kiểm cùng workflow và chạy smoke.

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Ghi quyết định, 2 check, AI-02 | – |
| The previous step is committed before this one starts | 2 | `065a349` đã push | – |
| The human's corrections from the last reply are applied | 2 | Final value và N/A của Base alone đã ghi | – |
| Human-only content is left to the human | 2 | Cột duyệt của dòng #48 để `[SV điền]` | – |
| Commit and log follow the project rules | 2 | `[skill][design]`, `[skill][review]`, `[forms]`; đã push | – |
| Every check of the skill's table was run or marked N/A with a reason | 2 | Các check ngoài phạm vi có ghi lý do | – |
| Every finding is in the review table | 2 | §4.2 ghi "không có", kèm những gì chưa kiểm | – |
| The plan follows the workflow exactly | 2 | Kiểm cả tên lẫn nội dung | – |

**Gate: passed**

### Cần bạn quyết định

Không có quyết định mới.

**Bước tiếp theo:** chuyển sang skill **analyzing-performance-results**, bước Statistics cho `.jtl` Load của demo: tính p90/p95/p99, lỗi, throughput theo đúng cách của JMeter dashboard, và đối chiếu với HTML report. Bạn gõ "dùng skill analyzing-performance-results, bước Statistics cho `.jtl` Load của skill-demo".
```

- **Used in:** `spike.md` §1, §4; AI-02 Artifact #48

---

## Prompt138 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:31 01/12/2026
- **Output received:** 04:32 01/12/2026
- **Feature / step:** Skill demo – Statistics (analyzing-performance-results)
- **Purpose:** Thống kê `.jtl` Load bằng `jtl_stats.py`, đối chiếu dashboard
- **Prompt (verbatim):**

```text
dùng skill analyzing-performance-results, bước Statistics cho .jtl Load
```

- **AI output (verbatim):**

```text
Skill
Đang dùng skill analyzing-performance-results cho bước **Statistics**. Mình đọc rubric của bước này và file thống kê Load của Task 1 để giữ cùng định dạng.
Bash Read Statistics rubric and Task 1 stats file layout
Bash Inspect the script JSON output for the cross-check
Bash Write the statistics file and cross-check with the dashboard
Bash Trim duplicate table and add the Load reading
Bash Commit statistics and AI-02 row, push
## Bước Statistics — Load (skill demo, read-heavy)

File: [analysis/skill-demo/stats/load.md](analysis/skill-demo/stats/load.md), commit `146d812`, đã push. Mọi bảng trong file do `jtl_stats.py` sinh ra từ `.jtl` thô, kèm lệnh đã chạy; không có số nào gõ tay.

| Label | Samples | Lỗi | Avg | Median | p90 | p95 | p99 | Max | Throughput |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 Search products | 1 844 | 0 | 2,99 ms | 2 ms | 7 ms | **10,0 ms** | 15,0 ms | 67 ms | 5,30 req/s |
| 02 Product detail | 1 825 | 0 | 2,72 ms | 2 ms | 7 ms | **9,0 ms** | 13,0 ms | 70 ms | 5,28 req/s |
| Total | 3 669 | 0 | 2,85 ms | 2 ms | 7 ms | 9,0 ms | 14,0 ms | 70 ms | 10,55 req/s |

**Những điểm cần biết khi đọc bảng:**
- **Không lọc label**, vì plan không có setUp. HTML report cũng không có `sample_filter`, nên hai bên giữ cùng các label.
- **Khớp dashboard:** 30 giá trị (samples, lỗi, avg, min, max, median, p90, p95, p99, throughput của 2 label và Total) so tự động với `statistics.json`: **0 khác biệt**. Script không báo cảnh báo về cửa sổ percentile.
- **So với tiêu chí:** lỗi đạt; p95 vượt ngưỡng (8,00 / 7,95 ms). Verdict này bạn đã chốt ở `load.md` §5.1, ở đây không quyết lại.
- **Theo cửa sổ 30 s:** p95 là 2–4 ms ở 7 cửa sổ, và 7,45–15,4 ms ở 5 cửa sổ (90–180 s và 300 s đến hết). Không có cửa sổ nào trống.
  - Cửa sổ đầu (3,47 req/s) thấp vì đang ramp-up, không phải sụt tải.
  - Cửa sổ cuối là cửa sổ thiếu (17,9 s), nên con số 12,03 req/s không phải sụt tải.
- **Tài nguyên backend:** CPU trung bình 3,07 %, cao nhất 29,0 %; RSS từ 69,3 lên 84,5 MB, tăng +1,69 MB/phút. Các số này chỉ ghi lại, không chấm.

AI-02: thêm dòng **#49** (`8716e36`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ có file thống kê và AI-02 | – |
| The previous step is committed before this one starts | 2 | `4da4208` đã push | – |
| Human-only content is left to the human | 2 | Verdict lấy lại từ quyết định của bạn, không quyết lại | – |
| Commit and log follow the project rules | 2 | `[skill][analysis]` và `[forms]`, đã push | – |
| Computed from the raw results file with the script | 2 | Có lệnh ở trên mỗi bảng | – |
| setUp samples are filtered out | N/A | Plan không có setUp (`workflow.md` §4); report cũng không lọc | – |
| Every value has its unit | 2 | ms, req/s, KB/s, %, MB, MB/phút | – |
| The scenario-specific reading is given | 2 | Phần đọc cho Load: lỗi, p95 so với tiêu chí | – |
| Pass / fail only as a proposal | 2 | Verdict là của bạn (`load.md` §5.1), có ghi nguồn | – |
| Report percentiles are comparable with the script's | 2 | Không có cảnh báo; report sinh với `statistic_window=-1`; 0 khác biệt | – |
| Empty and partial windows are read correctly | 2 | Không có cửa sổ trống; cửa sổ thiếu và ramp-up được đọc đúng | – |

**Gate: passed**

### Cần bạn quyết định

- **Ai gửi prompt phân tích cho AI** (bước tiếp theo)
  - Vấn đề: skill yêu cầu một phiên AI **mới**, chưa thấy file thống kê này, và chỉ nhận file thô (`.jtl` + `resources.csv`).
  - Vì sao bạn quyết: bạn chọn công cụ AI và cách gửi.
  - Lựa chọn: (a) agent tạo một subagent chỉ nhận prompt và đường dẫn file; (b) agent viết prompt, bạn tự gửi trong một phiên AI riêng (Claude.ai hoặc một phiên Claude Code mới) rồi dán kết quả lại.
  - Đề xuất: **(a)**. Nhanh và quay được trong video; subagent không có ngữ cảnh của phiên này, nên đúng là "chưa thấy kết quả của script".

**Bước tiếp theo:** AI analysis, rồi Misreading hunt (lập bảng: AI nói gì → giá trị đúng tính từ `.jtl` → vì sao AI sai). Bạn gõ lựa chọn của mình, rồi "bước AI analysis".
```

- **Used in:** `analysis/skill-demo/stats/load.md`; AI-02 Artifact #49

---

## Prompt139 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:32 01/12/2026
- **Output received:** 04:38 01/12/2026
- **Feature / step:** Skill demo – AI analysis (analyzing-performance-results)
- **Purpose:** Cho subagent phân tích `.jtl` thô, lưu nguyên văn
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, bước AI analysis
```

- **AI output (verbatim):**

```text
Đầu tiên mình xem file AI analysis của Task 1 để giữ cùng định dạng: phần đầu ghi công cụ, model, giờ gửi/nhận và prompt nguyên văn.
Bash Read the Task 1 AI analysis header format
Bash Build the isolated input folder for the AI analysis
Tiếp theo là `CONTEXT.md` (chỉ sự thật, không có số thống kê hay kết luận nào) và `PROMPT.md` (4 yêu cầu của skill).
Write /tmp/claude-1000/-home-hg-source-software-testing/ed6b2ea6-c0db-44fb-a4b7-48f0828c85a3/scratchpad/ai-analysis/CONTEXT.md
Write /tmp/claude-1000/-home-hg-source-software-testing/ed6b2ea6-c0db-44fb-a4b7-48f0828c85a3/scratchpad/ai-analysis/PROMPT.md
Ghi lại giờ gửi, rồi chạy subagent. Prompt gồm đường dẫn thư mục và nội dung `PROMPT.md`, không thêm gì khác.
Bash Record the time the prompt is sent
Agent AI analysis of Load jtl
Prompt đã gửi lúc **04:33:22**. Subagent đang phân tích trong thư mục riêng và chưa trả kết quả. Khi có thông báo xong, mình sẽ chép nguyên văn kết quả vào `analysis/skill-demo/ai_analysis.md` (không sửa một chữ), ghi công cụ, model, giờ gửi/nhận và prompt, rồi commit.
Subagent đã xong. Mình ghi giờ nhận, rồi lưu kết quả **nguyên văn** cùng với các script và output của nó.
Bash Record receive time and list the AI output files
Bash Save the AI output verbatim with its input record
Sha256 của phần đã nhúng khớp với file gốc, và 4 file script/output giống từng byte. Commit và ghi AI-02.
Bash Commit the AI analysis and AI-02 row, push
Bash Read the AI analysis rubric criteria
## Bước AI analysis — Load (skill demo, read-heavy)

### Cách gửi cho AI

| Mục | Giá trị |
| --- | --- |
| Công cụ | Claude Code (`claude-opus-5-5`), một **subagent mới** do agent chạy (theo lựa chọn của bạn). Subagent không thấy cuộc trò chuyện này; prompt của nó chỉ có đúng nội dung bên dưới |
| Gửi → nhận | 04:33:22 → 04:37:33, ngày 01/12 |
| Prompt | Dòng đường dẫn thư mục + [PROMPT.md](analysis/skill-demo/ai_session/PROMPT.md), gồm đủ 4 yêu cầu của skill |
| Đầu vào | Thư mục riêng **ngoài repo**: `.jtl` và `resources.csv` giống từng byte bản trong repo; plan, `search.csv`, code backend, thông số phần cứng; [CONTEXT.md](analysis/skill-demo/ai_session/CONTEXT.md) chỉ ghi sự thật, không có thống kê |
| Cố ý không đưa | HTML report, file thống kê, các file design (trong đó có verdict của bạn) |

### Output đã lưu

[analysis/skill-demo/ai_analysis.md](analysis/skill-demo/ai_analysis.md), commit `ebd81d9`.
- §2 là output của AI, **chép nguyên văn** (sha256 khớp với file gốc).
- 2 script Python AI tự viết, cùng output của chúng, nằm trong [ai_session/output/](analysis/skill-demo/ai_session/output/).

**AI nói gì, tóm tắt. Mình chưa kiểm số nào; việc kiểm là của bước sau.**
- **Thống kê:** p95 10 / 9 / 9 ms; 0 % lỗi; 10,55 req/s cho cả lần chạy, 11,36 req/s ở steady state. AI nói đã dùng phương pháp percentile mà JMeter dùng.
- **Nút thắt:**
  - các đợt chậm ở 115–130 s và 305–348 s, tương quan với CPU mỗi request (r = 0,75);
  - một lần nghẽn ở 335 s;
  - `keepAliveTimeout` mặc định 5 s ngắn hơn think-time, nên 21,2 % request phải mở kết nối mới.
- **Ngưỡng đề xuất:** p95 ≤ 50 ms, p99 ≤ 100 ms, lỗi ≤ 0,1 %, throughput ≥ 10,8 req/s.
- **Tối ưu:** 7 đề xuất, như tăng `keepAliveTimeout`, query có tham số, cache catalogue, `LIMIT` / FTS5, xử lý lỗi ở route detail.

**Giới hạn**, đã ghi vào file và AI-02:
- Subagent chạy trong phiên Claude Code của bạn, nên có thể đã nhận `CLAUDE.md` (file này không chứa thống kê nào của lần chạy).
- "Chỉ đọc trong thư mục" là theo lời subagent báo; mình chưa kiểm transcript.

AI-02: thêm dòng **#50** (`d404282`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ có output, thư mục `ai_session`, AI-02; chưa đánh giá gì | – |
| The previous step is committed before this one starts | 2 | `8716e36` đã push | – |
| Human-only content is left to the human | 2 | Đánh giá ghi "chờ săn chỗ đọc sai" | – |
| Commit and log follow the project rules | 2 | `[skill][analysis]` và `[forms]`, đã push | – |
| The AI got the raw files, in a session that has not seen the script output | 2 | Subagent chỉ nhận prompt; file `.jtl` thô giống từng byte bản trong repo; không đưa file thống kê. Có ghi giới hạn về `CLAUDE.md` | – |
| The output is saved verbatim | 2 | sha256 khớp; có ghi công cụ, model, giờ gửi/nhận, prompt | – |
| The prompt asks for statistics, bottlenecks, thresholds and optimisations | 2 | Đủ 4 ý trong `PROMPT.md` | – |

**Gate: passed**

### Cần bạn quyết định

Không có quyết định mới.

**Bước tiếp theo:** Misreading hunt. Mình sẽ đối chiếu **từng con số và từng nhận định** của AI với `jtl_stats.py` và các file thô, rồi lập bảng: AI nói gì → giá trị đúng (kèm lệnh) → vì sao AI sai (đề xuất). Cùng bước đó là bảng đánh giá các ngưỡng AI đề xuất. Theo phạm vi demo, không làm bước kiểm các đề xuất tối ưu. Bạn gõ "bước Misreading hunt".
```

- **Used in:** `analysis/skill-demo/ai_analysis.md`, `analysis/skill-demo/ai_session/`; AI-02 Artifact #50

---

## Prompt140 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:40 01/12/2026
- **Output received:** 04:44 01/12/2026
- **Feature / step:** Skill demo – Misreading hunt (analyzing-performance-results)
- **Purpose:** Kiểm từng số / nhận định của AI với file thô, đánh giá ngưỡng
- **Prompt (verbatim):**

```text
bước Misreading hunt
```

- **AI output (verbatim):**

```text
Mình đọc toàn bộ output của AI để kiểm từng con số.
Bash Read the AI output part 1
Bash Read the AI output part 2
Bash Recompute every AI claim from the raw files
Bash Check hardware, Node default, code and real body sizes
Write /home/hg/source/software-testing/week05/analysis/skill-demo/ai_analysis_review.md
Bash Fix three wordings and commit the review
Bash Add AI-02 row for the review, commit and push
Bash Read the Misreading hunt rubric
Bash Add the misreading kinds table and commit
## Bước Misreading hunt — Load (skill demo, read-heavy)

File: [ai_analysis_review.md](analysis/skill-demo/ai_analysis_review.md), commit `3b38af7` và `96a5c22`, đã push.

**Cách kiểm:** [review_checks.py](analysis/skill-demo/review_checks.py) tính lại **từng con số** của AI từ `.jtl` và `resources.csv` thô. Script không dùng lại script của AI; percentile tính theo đúng phương pháp của dashboard. Mình đo thêm size response bằng `curl` trên backend mới, và giá trị mặc định `keepAliveTimeout` của Node v22.

### AI sai hoặc suy diễn quá dữ liệu: 5 chỗ

| # | AI nói | Giá trị đúng | Vì sao (đề xuất) |
| ---: | --- | --- | --- |
| 1 | "bodies are only 448–827 bytes" | Cột `bytes` là **cả response, gồm header**. Body thật: 180–183 B, `Pro` 558 B; header khoảng 268 B (đo bằng `curl`) | Giới hạn của model: đọc nhầm trường. Kết luận "không cần nén" vẫn đúng |
| 2 | Log tài nguyên "one second duplicated or skipped", và đó là "sign of host scheduling delays" | Thực tế lặp **2** giây, thiếu **3** giây, ở giây 78–85, tức nằm trong pha **nhanh** nên không ủng hộ cho giải thích các đợt chậm | Giới hạn của model |
| 3 | Lúc nghẽn, "RSS rose from 83.4 to 84.5 MiB around the same seconds" | RSS chỉ tăng một lần lúc 04:11:25→26, **7 s trước** lần nghẽn 04:11:33,5. Đây là bằng chứng duy nhất AI đưa ra cho giả thuyết GC | Giới hạn của model |
| 4 | "04:06:54 (end of ramp-up)" | Ramp-up hết lúc 04:06:45,194, chính AI cũng ghi vậy ở §0 | Giới hạn của model (nhỏ) |
| 5 | "13 keywords are requested about 3,669 times" | 3 669 là tổng số request; số lần tìm kiếm là 1 844 | Giới hạn của model (nhỏ) |

### AI đúng

**Mọi thống kê khác đều khớp đến chữ số cuối**: bảng cả lần chạy và steady state, 6 pha, lần nghẽn ở giây 335, số liệu keep-alive, lần khởi động lạnh, RSS.
- Hệ số r = 0,75 là đúng khi ghép mỗi giây với dòng `pidstat` in ra cuối giây đó; nếu ghép cùng timestamp thì ra 0,58. AI không nói nó ghép thế nào.

Theo bảng kiểm của skill, chỉ tìm thấy 2 loại đọc sai: "units and fields" (dòng 1) và "claimed trend" (dòng 2, 3).

### Ngưỡng AI đề xuất (verdict đề xuất)

| Ngưỡng của AI | Verdict | Lý do |
| --- | --- | --- |
| p95 ≤ 50 ms | Quá lỏng | Khoảng 17 × p95_base (3 ms); 5 cửa sổ chậm mà tiêu chí dự án bắt được thì ngưỡng này không thấy |
| Lỗi ≤ 0,1 % | Quá lỏng | Quy tắc là 0 lỗi; ở nhóm này lỗi nghĩa là trả sai sản phẩm |
| Throughput ≥ 10,8 req/s | Dùng được nếu ghi rõ khoảng thời gian | Steady state 11,36 thì đạt; tính cả ramp-up thì 10,55, không đạt |
| p99 ≤ 100 ms, tỉ lệ 02/01, CPU/RSS | Chỉ ghi lại | – |

Theo phạm vi demo, **không làm** bước kiểm các đề xuất tối ưu.

AI-02: thêm dòng **#51**; dòng #50 đổi đánh giá thành INCOMPLETE (`8079526`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | File review, script kiểm, AI-02; output của AI không sửa | – |
| The previous step is committed before this one starts | 2 | `d404282` đã push | – |
| Human-only content is left to the human | 2 | "Vì sao" và verdict đều ghi (proposed) | – |
| Commit and log follow the project rules | 2 | `[skill][analysis]` và `[forms]`, đã push | – |
| Every number and every claim in the AI output was checked | 2 | §1 (5 dòng sai) + §2 (từng mục AI viết, ghi đúng) | – |
| Each correct value cites the raw file | 2 | Có giá trị, đơn vị, lệnh `review_checks.py` / `jtl_stats.py` / `curl` | – |
| The AI's thresholds have a verdict | 2 | §3, so với số đo và tiêu chí trong `load.md` §2 | – |
| "Why the AI was wrong" is left to the tester | 2 | (proposed) | – |
| Every kind of misreading was looked for | 2 | §1.1: đủ 7 loại, mỗi loại có kết quả | – |

**Gate: passed**

### Cần bạn quyết định

- **Nguyên nhân của 5 chỗ sai**
  - Vấn đề: cả 5 đang được đề xuất là "giới hạn của model".
  - Vì sao bạn quyết: "vì sao AI sai" là của bạn.
  - Lựa chọn: đồng ý, hoặc đổi dòng nào đó. Ví dụ dòng 1 có thể là "prompt quality", vì `CONTEXT.md` không định nghĩa cột `bytes`.
  - Đề xuất: **đồng ý**. JMeter đã ghi rõ nghĩa của cột `bytes`, đây là kiến thức của công cụ.
- **Verdict các ngưỡng**
  - Lựa chọn: đồng ý bảng §3, hoặc đổi.
  - Đề xuất: **đồng ý**.

**Bước tiếp theo:** đây là bước cuối của phần dùng skill trong demo (theo kế hoạch: cảnh 2.12, `git log` các commit của buổi và mở HTML report). Sau khi bạn chốt 2 mục trên, mình ghi quyết định vào file review và cột duyệt của AI-02, rồi tóm tắt chuỗi commit của buổi để bạn kết thúc video.
```

- **Used in:** `analysis/skill-demo/ai_analysis_review.md`, `analysis/skill-demo/review_checks.py`; AI-02 Artifact #51

---

## Prompt141 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:45 01/12/2026
- **Output received:** 04:46 01/12/2026
- **Feature / step:** Skill demo – Kết thúc video
- **Purpose:** Chốt nguyên nhân và verdict ngưỡng, tóm tắt commit cho cảnh cuối
- **Prompt (verbatim):**

```text
đồng ý các đề xuất, bước kết thúc video
```

- **AI output (verbatim):**

````text
Ghi các quyết định của bạn vào file review và AI-02 trước.
Bash Record review decisions and AI-02, commit, push
Giờ tổng hợp chuỗi commit của buổi để làm cảnh cuối video (cảnh 2.12).
Bash List this session's commits for the closing scene
Cập nhật tiến độ bước "Video skill" trong PLAN.md. Bước này chưa đánh dấu xong, vì video còn phải dựng và đăng.
Bash Record the session progress in PLAN.md and push
## Bước kết thúc video (skill demo, read-heavy)

**Các quyết định của bạn đã được ghi:** cả 5 chỗ AI đọc sai được xếp là giới hạn của model; 2 ngưỡng p95 ≤ 50 ms và lỗi ≤ 0,1 % không dùng vì quá lỏng (`f329ed2`, AI-02 `30ec73e`). PLAN.md ghi phiên skill đã xong; video vẫn còn phải dựng và đăng (`c5478f3`). Tất cả đã push, `git status` sạch.

### Cảnh cuối (2.12): bạn gõ trong terminal

```bash
cd /home/hg/source/software-testing/week05
git log --oneline --reverse 733b75a..HEAD | grep -v '\[forms\]'
xdg-open reports/skill-demo/load/index.html
```

Lệnh đầu in ra 34 commit kỹ thuật, theo đúng thứ tự các bước của skill. Lệnh thứ hai mở HTML report của lần chạy Load.

### Toàn bộ buổi: 49 commit

Gồm 34 commit kỹ thuật, 15 commit `[forms]` cho AI-02, và commit PLAN.md vừa rồi.

| Bước | Kết quả chính | Commit |
| --- | --- | --- |
| Workflow | search → detail; tài khoản, khóa tài khoản và kiểm trạng thái mới là N/A, có lý do lấy từ code | `64bb78d` |
| Test data | 15 từ khóa → id mong đợi, đã kiểm trên backend | `3b39ce1` |
| Parameters (Load) | Mỗi số có nguồn hoặc ghi là assumption | `afcd854` |
| Generate (Load) | Lưu plan đúng như AI sinh | `fa91d3e` |
| Review (Load) | **Tìm được 2 lỗi thật bằng lần chạy thật**: mất message khi assertion fail, thiếu thư mục cha. Đã sửa và kiểm lại | `1de75c9` → `3e44399` |
| Baseline | p95_base 3,00 / 2,95 ms | `6518cf7` |
| Official run | 3 669 sample, 0 lỗi, p95 10 / 9 ms → **không đạt p95** (bạn chốt) | `725cf03`, `edc809b` |
| Stress, Spike | Đo năng lực khoảng 2 600 req/s; plan dựng từ plan Load đã review; kiểm Same workflow + smoke | `95fa974` → `d123036` |
| Statistics | Khớp dashboard, 0 khác biệt | `146d812` |
| AI analysis | Subagent đọc file thô, output lưu nguyên văn | `ebd81d9` |
| Misreading hunt | 5 chỗ sai hoặc suy diễn quá dữ liệu; mọi thống kê đúng; 2 ngưỡng quá lỏng | `3b38af7` |

### Gợi ý ý thuyết minh cho cảnh cuối (bạn tự nói bằng giọng của mình)

- Skill chung theo chủ đề; muốn dùng cho nhóm endpoint khác thì chỉ cần sửa `CLAUDE.md` và gõ lại các prompt như trong buổi này.
- Điều đáng nói nhất của video:
  - review bằng các lần chạy thật đã tìm ra 2 lỗi trong plan AI sinh;
  - lần chạy chính thức không đạt p95 nhưng vẫn được giữ, không chạy lại cho tới khi đạt;
  - AI tính số rất đúng, nhưng vẫn suy diễn quá dữ liệu ở 2 chỗ.

### Việc còn lại sau buổi quay

1. **Prompt log:** CLAUDE.md yêu cầu ghi `prompt_log.md` bằng skill logging-ai-prompts vào cuối mỗi buổi; phiên này là Prompt126–Prompt141. Bạn gõ "ghi log prompt" khi muốn.
2. **Dựng video 2** theo `demo/shot_list.md`, đăng YouTube Unlisted, rồi dán link vào README và report §10.
3. **Có thể cải thiện skill** (chỉ làm khi bạn yêu cầu, sẽ là Artifact #S14):
   - thêm bước `mkdir -p` thư mục cha vào phần "Official run";
   - cảnh báo rằng một assertion JSON đã đạt vẫn để lại message rỗng, làm mất message của assertion fail sau nó trong `.jtl` CSV;
   - không dừng tiến trình bằng `pgrep -f` khi mẫu có thể khớp với chính shell đang chạy lệnh.
````

- **Used in:** `ai_analysis_review.md` (quyết định), AI-02 Artifact #51 (cột SV), `PLAN.md` "Video skill"

---

## Prompt142 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:54 01/12/2026
- **Output received:** 03:05 01/12/2026
- **Feature / step:** Task 1 – demo video (full-frame re-edit)
- **Purpose:** Dựng lại video Task 1 full khung hình, phụ đề trắng ở dưới, không có dải trắng
- **Prompt (verbatim):**

```text
edit lại video demo cho task 1, màn hình của tôi full khung hình và chèn sub màu trắng bên dưới, ko được có khoảng cách như video hiện tại
```

- **AI output (verbatim):**

```text
Thay đổi gồm hai việc: bỏ dải trắng để hình full khung, và đặt phụ đề chữ trắng viền đen đè lên phía dưới hình. Script dựng video của skill hiện chỉ có kiểu chữ đen khi không có dải trắng, nên tôi thêm tùy chọn màu chữ vào script:
Bash Find subtitle style options in build_video.py
Bash Add a white-subtitle option to build_video.py
Bash Make full-frame segment list and a 3-scene test
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/test_sheet.png
Bash Build the full-frame voiced video
While it builds: the skill script I edited (`editing-demo-videos`) lives in `.claude/skills` of the shared course folder, not in the HW05 repo, so it doesn't need a commit there. The new `--white-subs` option is generic and applies to any video, not just HW05.
Bash Check output and grab frames across the video
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid/fcheck.png
Bash Update AI-02 row #34 and commit
Bản dựng lại đã xong:

`/home/hg/Videos/hw05/task1/task1_demo_full.mp4` — dài 27:36, 1920×1080, 113 MB, vẫn có giọng của bạn.

**Thay đổi:**
- **Hình full khung:** bỏ dải trắng phía dưới, màn hình quay chiếm trọn khung hình.
- **Phụ đề:** chữ trắng in đậm viền đen, nằm ở mép dưới đè lên hình, không còn khoảng trống. Tôi đã xem khung hình ở 19 điểm rải khắp video, đọc rõ trên cả màn hình terminal tối lẫn trang report trắng.
- **Bỏ 2 chỗ phóng to** (bảng Statistics và Summary Report của Load) vì khi phóng to sẽ bị viền trắng hai bên. Giờ hai cảnh đó hiện cả màn hình, chữ nhỏ hơn nhưng vẫn đọc được ở 1080p.
- **Giữ nguyên** lời thuyết minh, thời lượng và khung che tên Wi-Fi. Timeline tiếng Anh trước đó vẫn đúng từng giây.

**Cần lưu ý:** phụ đề giờ che 1–2 dòng cuối của màn hình, tức dòng console JMeter mới nhất và thanh phím tắt của htop. Phụ đề có ghi lại các con số quan trọng nên người xem vẫn không mất thông tin.

**Bạn cần làm:**
- Đăng lại `task1_demo_full.mp4` lên YouTube ở chế độ Unlisted. Video cũ `INXnOJJBzrs` nên xóa hoặc để Private để tránh nhầm.
- Gửi tôi link mới, tôi sẽ thay vào README §2 và `HW05_Report.md` §10.

**Đã ghi lại:** bản dựng lại đã được thêm vào dòng AI-02 #34 (commit `733b75a`). Tôi cũng thêm tùy chọn `--white-subs` vào script dựng video của skill `editing-demo-videos` (nằm ngoài repo HW05).

Trong `~/Videos/hw05/task1/` vẫn còn 2 bản cũ (`task1_demo.mp4` không tiếng và `task1_demo_voice.mp4` có dải trắng). Bạn muốn tôi xóa luôn không?
```

- **Used in:** `~/Videos/hw05/task1/task1_demo_full.mp4` (không commit); option `--white-subs` của `build_video.py` (skill editing-demo-videos); AI-02 Artifact #34

---

## Prompt143 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:49 01/12/2026
- **Output received:** 05:39 01/12/2026
- **Feature / step:** Agent Skill demo video (edit)
- **Purpose:** Xóa 2 bản Task 1 cũ; dựng 2 bản quay mới nhất thành video demo Agent Skill
- **Prompt (verbatim):**

```text
xóa 2 bản cũ đi
2 video mới nhất là video demo cho agent skills hãy edit
```

- **AI output (verbatim):**

```text
Skill
Bash Delete old Task 1 versions and list newest recordings
Đã xóa 2 bản cũ. Giờ xem 2 clip mới cho video Agent Skills.
Bash Inventory the two new clips and find the brief
Bash Read brief's skill video requirements and the shot list
Cả 2 clip đều 1280×720 và không có tiếng: clip 1 dài 14:17, clip 2 dài 1:23:55. Tôi dùng git log của buổi quay để biết từng bước nằm ở phút nào trong clip.
Bash List commits made during the skill demo recording
Bash Read the logged prompts of the skill demo session
Bash List prompt times and texts for the demo session
Từ prompt log có giờ của từng bước; clip 1 bắt đầu lúc 03:04:30, clip 2 lúc 03:22:58. Giờ xem hình bằng contact sheet.
Bash Make contact sheets of clip 1
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/c1a.png
Bash Extract full frames from clip 1
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/f1_400.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/f1_30.png
Bash Read build_video.py header and crop handling
Bash Read the build loop of build_video.py
Agent Review skill clip 1 (whole)
Agent Review skill clip 2 part A
Agent Review skill clip 2 part B
Agent Review skill clip 2 part C
Trong lúc các agent soát hình, tôi đọc kết quả của từng bước trong repo để viết phụ đề đúng số liệu.
Bash List skill-demo files and key commits
Bash Read the read-heavy Load design file
Bash Read the misreading hunt and Stress/Spike design
Đã có đủ số liệu của từng bước. Giờ chờ 4 agent soát hình xong.
Clip 1 đã soát xong: không có lỗi, 2 bước đều Gate passed. Chờ 3 phần còn lại của clip 2.
Phần giữa của clip 2 đã soát xong. Lần chạy Load chính thức là agent chạy nền, nên trên màn hình không có cảnh JMeter cạnh htop. Video skill theo đề §7 không bắt buộc cảnh đó, và bạn đã quyết định không chụp màn hình. Tôi sẽ giữ lệnh chạy và kết quả, còn khoảng chờ 6 phút sẽ được thay bằng một khung "350 s sau". Đang chờ 2 phần còn lại.
Phần đầu của clip 2 cũng đã soát xong. Ở giây 478–482 có lúc mở menu Wi-Fi/Bluetooth, tôi sẽ cắt đoạn đó. Còn chờ phần cuối.
Đã soát xong cả 4 phần. Tóm tắt những điểm ảnh hưởng tới việc dựng:

**Cần cắt:**
- **Màn hình chờ:** tổng cộng khoảng 40 phút không có gì thay đổi, khi agent hoặc lần chạy đang chạy nền.
- **Menu Wi-Fi/Bluetooth** ở giây 478–482 của clip 2.
- **Khung Claude co lại một lúc** ở giây 4080 của clip 2.
- **Menu OBS** ở cuối clip 2.

**Lưu ý:** không có cảnh JMeter cạnh htop, vì agent chạy lần chạy chính thức ở chế độ nền.

Tôi viết danh sách đoạn như sau:
- Mỗi bước có một thẻ tiêu đề.
- Lúc agent đang làm thì tua nhanh, phụ đề tự ghi (×N).
- Câu trả lời và kết quả giữ ở tốc độ 1×, phóng to theo tỉ lệ 16:9.
Bash Write the segment list for the skill video
Bản dựng sẽ dài khoảng 20 phút, gồm 120 đoạn. Đang dựng.
Bash Build the skill demo video
Bash Prepare a frame-check script for the build
Đang chờ dựng xong, sau đó sẽ kiểm một khung hình ở giữa mỗi đoạn.
Bash Check build output and make mid-segment frame sheets
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/sheet0.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/sheet1.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/sheet2.png
Bash Sheet of the load.md preview scroll
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/lm.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/sheet3.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/sheet4.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/sheet5.png
Bash Make sheets of the run answer, stats answer and report
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/run.png
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/st.png
Tôi đang xem lại các khung hình kiểm tra và sửa mấy vùng phóng to bị lệch. Còn kiểm cảnh HTML report cuối nữa là dựng lại.
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check/rep.png
Bash Fix crops and rebuild the skill video
Bash Make a sheet of the fixed segments
Bash Tile the fixed segment frames
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check2/fix.png
Bash Fix the run-result segment and rebuild
Bản dựng lại xong, dài 20:34. Tôi kiểm khung hình cảnh kết quả lần chạy Load vừa sửa rồi lập timeline.
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check3/m079.png
Bash Compute the timeline of title cards
Video đã xong. Theo quy tắc của dự án, tôi thêm dòng AI-02 cho bước dựng video này.
Bash Check git state and AI-02 rows
Bash Find AI-02 row numbering
Bash Read the rest of AI-02 row 34
Bash Show the cells of AI-02 row 51
Bash Add AI-02 row for the skill video edit, commit and push
Tôi đã xóa 2 bản cũ của Task 1 và dựng xong video Agent Skill.

**File:** `/home/hg/Videos/hw05/skill/skill_demo.mp4`, dài 20:34, 1920×1080, 103 MB, chưa có tiếng.

**Cách dựng:** giống bản Task 1 bạn vừa duyệt (full khung hình, phụ đề trắng viền đen ở dưới, không có viền trắng).
- **Hai bản quay** dài 14:17 và 1:23:55. Tôi cắt khoảng 40 phút màn hình đứng yên, lúc agent hoặc JMeter đang chạy nền.
- **Tua nhanh:** chỉ những lúc agent đang chạy lệnh, từ ×2 đến ×20, và phụ đề tự ghi (×N). Câu trả lời, bảng kết quả, Gate và phần bạn quyết định giữ tốc độ thật.
- **Phóng to:** khung Claude Code phóng to 2× để chữ đọc được. Vùng phóng to đúng tỉ lệ 16:9 nên không bị viền.
- **Đã cắt bỏ** menu Wi-Fi/Bluetooth (lộ tên Wi-Fi và thiết bị), một lần khung Claude bị co lại, và menu OBS ở cuối.
- **Đã kiểm:** một khung hình ở giữa mỗi đoạn. Có 6 chỗ phóng to sai vùng, tôi đã sửa và dựng lại.

**Timeline**

| Time | Step |
| --- | --- |
| 0:00 | Intro: `whoami` / `hostname` / `date`, `skills/` folder, SKILL.md, CLAUDE.md |
| 1:13 | 1. Workflow |
| 3:06 | 2. Test data |
| 4:46 | 3. Parameters (Load) |
| 6:52 | 4. Generate the plan |
| 8:01 | 5. Review the plan: AI got 2 things wrong |
| 11:07 | 6. Plan fixes + baseline |
| 12:22 | 7. Official Load run: 0 errors, p95 over the threshold |
| 14:01 | 8. Stress and Spike |
| 17:00 | 9. Statistics |
| 17:45 | 10. AI analysis |
| 18:31 | 11. Misreading hunt: 5 misreadings |
| 19:47 | 12. Wrap-up: git log, HTML report |

**Lưu ý:**
- Lần chạy Load chính thức do agent chạy nền, nên trong video không có cảnh JMeter cạnh htop. Video chỉ có lệnh chạy, một thẻ "… 350 s sau …", rồi đến kết quả. Đề §7 không bắt buộc cảnh này, và bạn đã chọn không chụp ảnh.
- Prompt đầu có lỗi gõ "itm kiếm". Tôi giữ nguyên vì đó là bản quay thật.

AI-02 có thêm dòng #52 (commit `33af40f`, đã push). Ô duyệt để `[SV điền]` cho bạn.

**Bạn quyết định:** shot list dự tính lồng giọng bạn cho video này, nhưng đề §7 không bắt buộc thuyết minh. Muốn có giọng thì tôi viết lời thuyết minh theo timeline trên như Task 1, rồi lồng vào khi bạn thu xong. Nếu không thì bạn đăng luôn bản này lên YouTube ở chế độ Unlisted và gửi link, tôi sẽ điền vào README §3 và `HW05_Report.md` §10.
```

- **Used in:** `~/Videos/hw05/skill/skill_demo.mp4` (không commit); AI-02 Artifact #52

---

## Prompt144 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 12:59 01/12/2026
- **Output received:** 13:08 01/12/2026
- **Feature / step:** Agent Skill demo video (re-edit)
- **Purpose:** Bỏ phóng to, giữ nguyên màn hình (cùng lượt với Prompt146: bỏ (×N) khỏi phụ đề), dựng lại video
- **Prompt (verbatim):**

```text
và cũng ko cần zoom cứ để nguyên màn hình -> edit lại
```

- **AI output (verbatim):**

```text
Bash Inspect segment options and build command
Bash Strip crop options from skill segments
Bash Show segment writer in mk_segments.py
Bash Make segment generator drop zooms and regenerate
Bash Rebuild skill video full screen without speed tags
Đang dựng lại video Agent Skill: giữ nguyên màn hình (bỏ hết phần phóng to) và bỏ chữ (×N) trong phụ đề. Trong lúc chờ, tôi đổi link video Task 1.
Bash Replace Task 1 video link in README and report
Bash Find leftover references to old video
Giờ tôi cập nhật AI-02 #34 (link mới) và sửa skill editing-demo-videos theo góp ý của bạn (không ghi ×N, không phóng to).
Bash Update AI-02 #34 link and show #52 row
Bash Find speed-tag and zoom guidance in skill
Bash Update skill: full screen and no speed tags by default
Đã sửa skill; thư mục skill không nằm trong git nên không có commit. Giờ tôi ghi prompt log.
Bash Preview prompts to add to the log
Bash Append new prompt log entries and list TODO fields
Bash Inspect new entries and existing step naming
Bash Fill TODO fields of Prompt142 and Prompt143
Bash Link new prompt numbers in AI-02
Video đang được dựng lại, tôi sẽ kiểm hình khi dựng xong. Phần đã làm:
- Thay link Task 1 trong README và report.
- Ghi Prompt142–143 vào prompt log.
- Cập nhật AI-02.
Bash Check rebuilt video and grab sample frames
Bash Check whether subtitle file still has speed tags
Bash Strip speed tags from subtitle sidecar
Read /tmp/claude-1000/-home-hg-source-software-testing/c1c8d611-8b73-4f78-9477-879e880e61ad/scratchpad/vid2/check4/sheet.png
Bản dựng lại đúng yêu cầu: giữ nguyên màn hình, phụ đề không còn (×N). Giờ tôi cập nhật AI-02 #52 rồi commit và push.
Bash Update AI-02, commit and push
Tôi đã dựng lại video Agent Skill: giữ nguyên toàn màn hình, không phóng to, phụ đề không còn ×2, ×3. Link Task 1 cũng đã đổi sang link mới.

**Video:** `~/Videos/hw05/skill/skill_demo.mp4`, dài 20:34, 1920×1080, 98 MB.
- Vẫn 123 đoạn, các chỗ tua giữ nguyên, chỉ không ghi lên phụ đề nữa. Thời lượng và timeline không đổi.
- Tôi kiểm 6 khung hình rải đều trong video: cả 6 đều toàn màn hình, phụ đề trắng ở dưới, không có (×N).
- File phụ đề `skill_demo.vi.srt` cũng đã bỏ (×N). Hai dấu × còn lại là nội dung thật ("5 bậc × 20 thread", "≈ 17 × p95_base").
- Vì không phóng to nên chữ trong khung Claude Code khá nhỏ (bản quay gốc 1280×720). Phụ đề đã nêu số liệu chính của mỗi bước.

**Link Task 1:** https://youtu.be/XS2KQJ63i1o đã thay link cũ ở README §2 và `HW05_Report.md` §10.

**Prompt log:**
- Đã thêm Prompt142 (sửa video Task 1 cho đầy màn hình) và Prompt143 (dựng video Agent Skill) vào `prompt_log.md`, không còn ô TODO.
- Hai prompt của lượt này (12:59 01/12) chưa có trong log vì lượt này chưa xong. AI-02 tạm ghi là "logged later"; lần ghi log sau sẽ có số Prompt.

**AI-02:** dòng #34 có link mới. Dòng #52 có số Prompt143 và ghi việc dựng lại theo góp ý của bạn; cột duyệt vẫn để `[SV điền]` cho bạn.

**Skill editing-demo-videos:** đã đổi mặc định thành toàn màn hình, không phóng to, không ghi (×N). Việc tua sẽ ghi một lần ở mô tả video và report. Thư mục skill không nằm trong git nên phần này không có commit.

**Commit:** `5c4131e`, đã push. Commit này gộp cả 3 thay đổi (link, log, AI-02), trái quy ước mỗi bước một commit. Commit đã push nên tôi không tách lại.

Còn lại: bạn đăng `skill_demo.mp4` lên YouTube ở chế độ Unlisted và gửi link. Tôi sẽ điền vào README §3 và report §10 kèm timeline.
```

- **Used in:** `~/Videos/hw05/skill/skill_demo.mp4` (không commit); skill editing-demo-videos (mặc định full màn hình, `--no-speed-tag`); AI-02 Artifact #52

---

## Prompt145 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 13:11 01/12/2026
- **Output received:** 13:12 01/12/2026
- **Feature / step:** Agent Skill demo video (link + timeline)
- **Purpose:** Điền link YouTube video Agent Skill và timeline
- **Prompt (verbatim):**

```text
thêm timeline 
video link https://youtu.be/q6rgMV8Yvl0
```

- **AI output (verbatim):**

```text
Bash Show report §10 and README demo sections
Bash List start time of every segment in the video
Bash Add skill video link and timeline to report and README
Bash Update AI-02, commit in two steps and push
Tôi đã điền link video Agent Skill và timeline vào README §3 và `HW05_Report.md` §10, rồi commit và push.

**README §3:** https://youtu.be/q6rgMV8Yvl0 (20:34, unlisted, phụ đề tiếng Việt), kèm đường dẫn tới timeline trong report.

**Report §10:**
- Dòng của video trong bảng có link và thời lượng 20:34, ghi rõ có phụ đề, không có thuyết minh.
- Đoạn "how it was edited" mới nêu việc tua nhanh 2–20× ở những lúc agent đang chạy lệnh, vì phụ đề không ghi (×N) nữa. Đoạn này cũng nêu những gì đã cắt và việc giữ nguyên màn hình, không phóng to.
- Timeline bằng tiếng Anh theo 12 bước:

| Time | Scene |
| --- | --- |
| 0:00 | Introduction: identity, `skills/`, SKILL.md, CLAUDE.md |
| 1:13 | 1. Workflow |
| 3:06 | 2. Test data |
| 4:46 | 3. Parameters (Load) |
| 6:52 | 4. Generate the plan |
| 8:01 | 5. Review the plan (10:45 the AI's 2 mistakes) |
| 11:07 | 6. Plan fixes + baseline (11:52 JMeter GUI report view) |
| 12:22 | 7. Official Load run (13:29 p95 over the threshold) |
| 14:01 | 8. Stress and Spike |
| 17:00 | 9. Statistics |
| 17:45 | 10. AI analysis |
| 18:31 | 11. Misreading hunt (5 misreadings) |
| 19:47 | 12. Wrap-up: `git log`, HTML report |

Nếu dán timeline này vào mô tả YouTube, YouTube sẽ tự chia video thành các chương.

**AI-02 #52:** đã thêm link và bỏ ghi chú "link YouTube chưa có". Prompt này sẽ có số Prompt ở lần ghi log sau.

**Commit:** `354f91c` (link, cách dựng, timeline) và `55e205f` (AI-02).
```

- **Used in:** README §3, `HW05_Report.md` §10 (cách dựng, timeline 12 bước); AI-02 Artifact #52

---

## Prompt146 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 12:59 01/12/2026
- **Output received:** 12:59 01/12/2026 (UNFINISHED – run the skill again after this turn to complete)
- **Feature / step:** Task 1 demo video (link) + Agent Skill demo video (subtitles)
- **Purpose:** Đổi link video Task 1, ghi log prompt, bỏ (×N) khỏi phụ đề video Agent Skill; SV ngắt lượt để thêm yêu cầu bỏ phóng to (Prompt144)
- **Prompt (verbatim):**

```text
đổi link video https://www.youtube.com/watch?v=XS2KQJ63i1o
/logging-ai-prompts 
video demo có các phần bạn tua nhanh nhưng ko cần ghi vào sub như là x2, x3 sẽ gây khó hiểu cho người xem, chỉnh lại sub
```

- **AI output (verbatim):**

```text
Skill
Bash Find video links and speed-tag logic
Bash Check segments for manual speed text and placeholders
```

- **Used in:** README §2, `HW05_Report.md` §10 (link Task 1); `prompt_log.md` Prompt142–Prompt143; AI-02 Artifact #34, #52

---

## Prompt147 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 13:12 01/12/2026
- **Output received:** 13:14 01/12/2026
- **Feature / step:** Prompt log + submission check
- **Purpose:** Ghi log prompt của phiên, kiểm còn việc gì cần làm trước khi nộp bài
- **Prompt (verbatim):**

```text
ghi log prompt cho phiên này
còn việc nào cần thực hiện để nộp bài ko
```

- **AI output (verbatim):**

```text
Bash Append this session's new prompts to the log
Bash Show the two new entries and script options
Bash Preview interrupted and current prompts
Bash Write interrupted and current prompts to the log
Bash Fill TODO fields and replace logged-later references
Đã ghi Prompt144–147 và điền đủ các ô TODO. Giờ tôi commit, rồi rà những việc còn thiếu trước khi nộp.
Bash Commit log and list remaining logged-later references
Bash Find log entries for logged-later prompts
Bash Look for unlogged 01/12 prompts in other sessions
Bash Scan for unfinished fields and submission rules
Bash Read submission rules and open SV fields
Bash Check open fields, plan checklist, self-assessment and deliverables
Đã ghi log xong. Giờ tôi rà danh sách việc còn lại trước khi nộp: biểu mẫu AI, README, PDF, dọn file và zip.
Bash Check AI-03 signature, critique, shot list and repo visibility
Tôi đã ghi log cho phiên này. Để nộp bài còn 10 việc: phần lớn cần bạn tự làm, một số tôi làm được ngay nếu bạn đồng ý.

**Log prompt:** đã thêm Prompt144–147 vào `prompt_log.md`, điền đủ các ô, và AI-02 #34, #52 đã trỏ đúng số Prompt (commit `f5101f3`, đã push).
- Prompt146 là lượt bạn ngắt giữa chừng ("đổi link video… / bỏ ×N"). Prompt147 là lượt này.
- Cả hai đang ghi là UNFINISHED. Lần ghi log sau script sẽ tự thay bằng bản đầy đủ, giữ nguyên số.

**Bạn cần làm:**
1. **AI-02, 6 ô `[SV điền]`:** #S13, #41, #43, #46, #48 (các bước của buổi quay skill) và #52 (dựng video skill).
2. **`AI_Critique.md`:** đọc lại bản nháp tôi viết và sửa theo ý bạn. Đề §10 giới hạn 200–300 từ; file đang có 389 từ tính cả tiêu đề, nên cần kiểm số từ của phần thân.
3. **README §4, bảng tự đánh giá:** cột điểm còn trống. Tổng điểm cũng là phần `<điểm>` trong tên file zip.
4. **AI-03 dòng 21:** ô "Ngày: 29/11/2026 - " chưa có ngày kết thúc.
5. **Repo GitHub đang PRIVATE:** đề yêu cầu link repo public, bạn cần chuyển sang Public trước khi nộp.

**Tôi làm được ngay (bạn cho phép thì tôi làm):**

6. **Log các phiên khác chưa ghi:** khoảng 30 dòng AI-02 đang trỏ tới prompt 00:51 01/12 "AI-02 các ô SV điền giúp tôi là tôi đã đồng ý" (logged later), nhưng prompt đó chưa có trong `prompt_log.md`.
   - Phiên `a5bd3c13` có 8 prompt chưa log (00:36–00:51 01/12), trong đó có các prompt về AI Critique và AI-02.
   - Ba phiên `ed6b2ea6`, `295ce668`, `68827a70` mỗi phiên còn 1 prompt.
   - Đề yêu cầu ghi mọi lần dùng AI, nên cần log những prompt này rồi thay "logged later" bằng số Prompt.
7. **`demo/shot_list.md` §4:** bảng kiểm từng yêu cầu video còn trống. Tôi điền được thời điểm từ 2 timeline.
8. **PLAN.md:** đánh dấu xong mục quay video skill, link video skill ở report và README.
9. **Dọn trước khi nộp:**
   - Xóa khỏi repo các file `*.vi.md`: `bugs/BUG_REPORT.vi.md`, `notes/thuat-ngu-hieu-nang.vi.md`, `analysis/ai_analysis.vi.md`, `analysis/ai_analysis_review.vi.md`.
   - Xóa đề bài `2026.HW05.Performance Testing_En/Vi.md/.pdf`.
   - Slide `S11.2…pdf` đã nằm trong `.gitignore`, nên chỉ cần để nó ngoài file zip.
10. **Gói nộp:**
    - Tạo `git_log.txt`.
    - Xuất PDF cho report, AI Critique, AI-02 và các biểu mẫu vào `pdf/` (thư mục đang trống).
    - Nén zip `23120046_HW05_AI_Performance_<điểm>.zip`.
    - Việc này nên làm sau cùng, khi các mục 1–4 đã xong.

Những thứ đề §14 yêu cầu đã có đủ:
- 3 plan đúng quy ước tên file.
- 3 file `.jtl` và 3 thư mục HTML report.
- Ảnh tài nguyên và cấu hình phần cứng.
- Link 2 video trong README và report.
- Bug report và các issue.
```

- **Used in:** `prompt_log.md` Prompt144–Prompt147; AI-02 Artifact #34, #52

---

## Prompt148 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:22 01/12/2026
- **Output received:** 00:23 01/12/2026
- **Feature / step:** Prompt log
- **Purpose:** Ghi log các prompt của phiên Task 1 demo video
- **Prompt (verbatim):**

```text
/logging-ai-prompts
```

- **AI output (verbatim):**

```text
Bash Preview this session's prompts not yet logged
Bash Append Prompt100–118, commit at once and list their times
Bash List the received times of Prompt100–118
Bash Fill the step, purpose and use of Prompt100–118
Bash Locate the remaining TODO fields
Các chữ "TODO" còn lại đều nằm trong output nguyên văn, không phải ô trống. Mình commit phần đã điền, rồi gắn số Prompt vào các dòng AI-02 của phiên này.
Bash Commit the filled log and list the prompt references to replace in AI-02
Bash Replace the logged-later references in AI-02 rows 30–37, commit and push
Bash See which rows still say logged later
Đã ghi **19 mục mới, Prompt100–Prompt118**, là các prompt của phiên này từ 20:47 đến 23:30 ngày 30/11/2026. Tất cả đã commit và push.

| Prompt | Bước |
| --- | --- |
| 100 | Lần ghi log trước (Prompt037–052) |
| 101–108 | Task 2: chọn AI, thư mục phân tích riêng và prompt (bản tiếng Việt), lưu output của phiên phân tích, kiểm thư mục kết quả |
| 109–112 | Task 2: săn chỗ AI đọc sai, kiểm tối ưu hóa (lần chạy kiểm WAL) và các quyết định của bạn |
| 113–114 | Task 3: đề xuất CI hiệu năng và các ngưỡng giả định |
| 115–116 | Ghép report, verdict Load, cập nhật README |
| 117–118 | Soạn và đăng issue #119, bình luận #14 |

- **Chưa ghi:** lượt hiện tại (`/logging-ai-prompts`, 00:22 ngày 01/12), vì lượt này chưa chạy xong.
- **AI-02:** các dòng #30–#33 và #35–#37 đã đổi từ "logged later" sang số PromptNNN, kèm giờ lấy từ log. Mình sửa luôn giờ của dòng #30: trước ghi "≈ 20:50, nhận 21:00", log cho thấy gửi 20:56, nhận 20:59.
- **Không động tới:** chữ "logged later" ở dòng #1 và #8 là của phiên khác.

**Commit:** `8264e38` (ghi log), `f509a2e` (điền các trường), `3d8785d` (gắn số Prompt vào AI-02).

| ID | Score | Evidence | Action |
| --- | --- | --- | --- |
| LOG-1 | 2 | `--list` ra 19 prompt, `--write` thêm 19, không trùng | – |
| LOG-2 | 2 | đúng phiên `68827a70…`, ngày 30/11, bài HW05 | – |
| LOG-3 | 2 | prompt và output do script ghi nguyên văn | – |
| LOG-4 | 2 | giờ UTC+7 theo phút, giờ gửi luôn trước giờ nhận | – |
| LOG-5 | 2 | nối tiếp sau Prompt099 của phiên khác, không đánh số lại | – |
| LOG-6 | 2 | lượt 00:22 chưa xong nên bị bỏ qua, đã báo ở trên | gọi lại skill sau lượt này nếu muốn ghi |
| LOG-12 | N/A | không có prompt nào bạn dặn không ghi | – |
| LOG-7 | 2 | không còn `TODO` trong Prompt100–118; các chữ "TODO" còn lại nằm trong output nguyên văn | bạn xác nhận các ô Feature / step, Purpose, Used in |
| LOG-8 | 2 | không yêu cầu ảnh chụp phiên làm việc | – |
| LOG-9 | N/A | chỉ dùng Claude Code | – |
| LOG-10 | 2 | transcript chỉ đọc qua `extract_prompts.py` | – |
| LOG-11 | 2 | tự commit và push 3 commit `[forms]` theo quy ước của dự án | – |

**Gate: passed**
```

- **Used in:** `prompt_log.md`; AI-02 (3 commit `[forms]`)

---

## Prompt149 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:36 01/12/2026
- **Output received:** 00:43 01/12/2026
- **Feature / step:** Docs completion
- **Purpose:** Hoàn thiện các docs, báo cáo còn dang dở
- **Prompt (verbatim):**

```text
hoàn thiện các docs, báo cáo chưa được hoàn thành
```

- **AI output (verbatim):**

```text
Bash List workspace and show CLAUDE.md
Bash Inspect week05, week04, seminar directories and git state
Bash Read week05 CLAUDE.md and git state
Bash Show git status and PLAN.md
Bash Find unchecked items in PLAN.md
Đang rà các tài liệu HW05 (week05) để tìm phần còn trống — PLAN.md có nhiều mục chưa tick, giờ kiểm tra report, README, AI forms.
Bash Count placeholder markers per document
Bash Show placeholder lines in main documents
Bash Show report headings and README
Bash Show report §9–§12, AI critique, folders
Bash Show AI-02 headings and sections after §4
Bash Compare HW04 AI forms with HW05 forms
Skill
Bash Compare report §3 causes with load.md review table
Bash Find commits recording student's cause decisions
Bash Show proposed causes in spike, soak, stress
Phần lớn tài liệu đã xong; còn lại có 2 nhóm việc thuộc quyền quyết định của bạn (theo CLAUDE.md và skill), nên hỏi trước khi điền.
AskUserQuestion
Đã rõ: chốt cả 10 nguyên nhân, và agent viết nháp Critique + AI-02 §5–§6. Bắt đầu với các bảng review.
Bash Check decided-by columns and open-cause notes
Bash Show spike decided-by column and cause notes
Now applying the decisions: remove "(proposed)" from the 10 causes, and record the decision date.
Bash Remove proposed markers and record student cause decision
Bash Find remaining open-cause mentions in AI-02
Bash Show AI-02 mentions of causes
Bash List AI-02 artifact row titles
Đang làm dở các bảng review HW05; trước tiên kiểm tra yêu cầu mới — AI Critique của các bài nộp tuần trước.
Bash Find AI critique files in previous weeks
Bash Search previous critique files and PDFs for draft leftovers
Bash Check critique sections of HW01–HW04 reports
Bash Print critique sections of previous reports
Bash Check critique files and report PDFs for leftover draft lines
Bash Append cause decisions to AI-02 rows 15, 23, 27
Bash Sync report row 5 cause and critique evidence
Commit theo từng bước (định dạng README nhóm §7.3) rồi push.
Bash Commit cause decisions per step and push
Giờ viết nháp AI Critique — đọc lại phần Task 2 của report để trích đúng số liệu.
Bash Read report §7 Task 2 summary
Viết nháp đoạn Critique (tiếng Anh, theo mẫu HW04, 200–300 từ).
Bash Draft critique and count words, verify cited facts
Bash Trim critique draft below 300 words
Bash Insert critique draft and update report pointer
Bash Check who ran official runs and student edits
Bash See how HW04 AI-02 recorded critique and forms rows
Theo đúng mẫu HW04: Critique, AI-02 §5–§6 và AI-03 mỗi phần một hàng AI-02. Xem AI-03 của HW04 để làm theo.
Bash Read HW04 AI-03 sections 2–5
Bash Inspect prompt_log structure
Bash Read prompt log template and key artifact prompts
Bash List steps of prompts 050–099
Bash Pair prompt headers with their step lines
Bash Read Prompt053 entry and entry format
Đang soạn AI-03 — chọn 3 prompt tiêu biểu từ prompt_log.
Bash List prompts with step and first line
Bash Print verbatim texts of candidate prompts
Bash Check Task 2 prompt file and Spike review prompt
Bash Read Task 2 prompt file and its log entry
Viết AI-03 §2–§5 theo khuôn HW04, dữ kiện lấy từ AI-02, design file và prompt log.
Bash Check who did hardware report and video upload
Bash Count open student cells in AI-02
Bash Fill AI-03 sections 2–5
Bash Correct who wrote the Task 2 prompt in AI-03
Giờ viết AI-02 §5 (Kết luận) và §6 (Disclosure).
Bash Fill AI-02 §5 conclusion and §6 disclosure
Bash Trim AI-02 §5 to under 150 words
Thêm 3 hàng AI-02 cho các nháp vừa viết và tính lại §4.
Bash Add AI-02 rows 38–40 and recount §4
Cập nhật checkbox PLAN.md cho các bước đã xong.
Bash Tick completed steps in PLAN.md
Đã rõ — bỏ 3 hàng AI-02 vừa thêm (#38–#40) và đưa §4 về 49.
Bash Remove added AI-02 rows and recount totals
Bash Read AI-02 memory file
Edit /home/hg/.claude/projects/-home-hg-source-software-testing/memory/ai-02-after-every-artifact.md
Bash See commit style for PLAN.md changes
Bash Commit drafts per step and push
Tôi đã điền xong các tài liệu còn trống mà agent làm được; một số phần chỉ bạn làm được, liệt kê ở cuối.

**Kiểm tra AI Critique các tuần trước:** không tuần nào còn sót dòng nháp AI hay mục "Evidence (xoá trước khi nộp)". HW01 và HW02 có đoạn critique nằm trong report, đều sạch. HW03 và HW04 (cả bản trong zip part1 của HW04) chỉ còn comment hướng dẫn `<!-- One paragraph of 200–300 words… -->` của template. Comment này không hiện khi xem file và không có trong các file PDF đã nộp.

**Đã làm trong HW05 (đã commit và push lên `master`):**
- **Nguyên nhân 10 dòng review:** đã bỏ "(proposed)" ở `load.md` dòng 5–8, `spike.md` dòng 1–4 và `soak.md` dòng 1–2, ghi bạn chốt ngày 01/12. Dòng 5 của Load ghi hai nguyên nhân (prompt quality và model limitation), nên tôi sửa report §3.1 cho khớp. Ba hàng AI-02 tương ứng (#15, #23, #27) cũng đã ghi quyết định này.
- **AI Critique:** đã viết nháp 288 từ trong [AI_Critique.md](week05/AI_Critique.md). Report §11 không còn ghi "written by the student". AI-03 §4 có khai AI viết nháp, giống HW04.
- **AI-03:** đã điền §2–§5: tick các giai đoạn dùng AI, 3 prompt nguyên văn (Prompt053, Prompt059, Prompt090), bảng AI đóng góp / bạn tự làm, và cách bạn xác minh.
- **AI-02:** đã viết nháp §5 Kết luận (148 chữ) và §6 Mandatory Disclosure. Theo lời bạn, tôi không thêm hàng AI-02 cho phần này nên §4 vẫn là 49 artifact. Tôi cũng đã ghi vào memory là bước điền biểu mẫu cuối bài không cần thêm hàng.
- **PLAN.md:** đã tick các bước đã xong.

**Phần bạn cần làm:**
1. **Đọc và sửa các bản nháp:** đoạn Critique, AI-02 §5–§6 và AI-03. Sau đó xóa mục `## Evidence (xoá trước khi nộp)` trong `AI_Critique.md`.
2. **AI-02 còn 30 ô `[SV điền]` ở cột 5.** Ở HW04 bạn cho phép điền là "đã đồng ý". Nếu HW05 cũng vậy thì bạn nói, tôi điền.
3. **Video skill (video 2) chưa quay**, nên README §3 và report §10 còn chỗ để link. Mục Agent Skills (10 điểm) chưa đủ cho tới khi có video này.
4. **README §4:** điền điểm tự đánh giá.
5. **Ký tên và ghi ngày** ở AI-02, AI-03, AI-05.
6. **Bước nộp bài:** dọn file trước khi nộp (`*.vi.md`, đề bài, slide, `demo/`), xuất PDF, tạo `git_log.txt`, chuyển repo sang public, rồi zip.

Prompt log cho phiên này (Prompt119 trở đi) chưa ghi. Tôi sẽ ghi khi bạn kết thúc phiên.
```

- **Used in:** AI-02 §4–§6, AI-03 §2–§5, README, `HW05_Report.md`, PLAN.md Giai đoạn 7

---

## Prompt150 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:44 01/12/2026
- **Output received:** 00:44 01/12/2026
- **Feature / step:** AI-02 – AI Critique row
- **Purpose:** Kiểm các bài nộp trước có ghi dòng AI Critique trong AI-02 không
- **Prompt (verbatim):**

```text
check bài nộp các tuần trước có ghi dòng AI Critique trong AI-02 ko
```

- **AI output (verbatim):**

```text
Bash Search previous AI-02 files for AI Critique mentions
Bash Check week01 matches and submitted AI-02 PDFs
Có. Từ HW02 đến HW04, AI-02 đều có hàng ghi AI viết bảng bằng chứng và bản nháp AI Critique. Chỉ HW01 là không có, vì HW01 bạn tự viết Critique.

| Tuần | Hàng AI-02 về AI Critique | Trong PDF đã nộp |
| --- | --- | --- |
| HW01 | Không có hàng nào cho bản nháp. Critique chỉ được nhắc là một mục trong khung báo cáo (A#1, A#3), và §6 ghi "AI Critique… do tôi tự làm" | Có (khớp file .md) |
| HW02 | #72 và #122: bảng bằng chứng (pool B, pool D) · #77: bản nháp Critique · #87: hoàn thiện bản nháp · #125: link tới Critique trong báo cáo | Có |
| HW03 | #29: bảng bằng chứng · #30: bản nháp Critique, AI-02 §5–§6, AI-03 và điểm tự đánh giá | Có |
| HW04 | #55: bảng bằng chứng · #58: đoạn Critique 288 từ · #59: AI-02 §5–§6. Câu cam đoan §6 cũng ghi "bản nháp AI Critique được sinh phiên bản đầu bởi Claude Code" | Có (cả bản trong zip) |

HW05 đang khác các tuần trước. Theo lời bạn lúc nãy, tôi không thêm hàng nào cho bản nháp Critique, AI-03 và AI-02 §5–§6. Dù vậy, HW05 vẫn khai việc AI viết nháp Critique ở hai chỗ: AI-03 §4 và câu cam đoan AI-02 §6. Nếu muốn giống HW03–HW04, tôi thêm lại 3 hàng (#38–#40) và tính lại §4 thành 52 artifact. Bạn chọn giữ như hiện tại hay thêm lại.
```

- **Used in:** Trả lời trong phiên (bảng HW02–HW04); không đổi file

---

## Prompt151 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:44 01/12/2026
- **Output received:** 00:45 01/12/2026
- **Feature / step:** AI policy check
- **Purpose:** Hỏi việc AI viết nháp có vi phạm quy định của bài tập không
- **Prompt (verbatim):**

```text
việc làm đó có vi phạm policy của bài tập ko
```

- **AI output (verbatim):**

```text
Bash Read homework policy and HW05 critique requirements
Bash Read anti-cheat list, AI log rules and AI-02 guide
Bash Search AI templates for prohibited AI uses
Bash Print AI-01 levels and prohibited-use section
Bash Show AI-01 list of artifacts that must not be AI-generated
Đã đọc xong quy định của môn: file Homework Policies, đề HW05 §9–§11 và bản thỏa thuận AI-01 trong `AI Templates/`. Trả lời từng việc:

## 1. AI viết nháp AI Critique: không thấy quy định nào cấm, nhưng nên tự viết lại

- **Bài này được phép dùng AI ở Cấp 4** (AI-01 §4, AI-03 của bài): "AI có thể sinh các phần của sản phẩm; sinh viên thiết kế, audit, và tích hợp".
- **Critique không nằm trong danh sách cấm sinh bằng AI.** Đề HW05 §11 chỉ cấm 4 thứ: tên file test plan, file `.jtl` thô, video có giọng bạn, báo cáo phần cứng. AI-01 §10 thì cấm ảnh thiết bị, video có giọng bạn, phiên live debug, bài reflection viết tay sau workshop tuần 4 và bug report Mantis.
- **Điều kiện là phải khai báo và audit** (AI-01 §7: không được "nộp sản phẩm AI sinh mà không khai báo hay audit"). Hiện bài đã khai ở AI-03 §4 và câu cam đoan AI-02 §6.
- **Rủi ro:** mẫu AI-03 lấy ví dụ "AI KHÔNG đóng góp vào … AI Critique", nghĩa là giảng viên mong bạn tự viết phần này. Đề §2 cũng chấm riêng "the AI analysis critique", và có thể bị gọi vấn đáp. Nên bạn viết lại bằng lời của mình, ít nhất là phần nguyên tắc rút ra.

## 2. Không thêm hàng AI-02 cho phần này: chưa đúng hướng dẫn

- Đề §9 yêu cầu ghi lại toàn bộ quá trình dùng AI, mỗi lần dùng có tên công cụ, thời gian, prompt và output.
- Hướng dẫn của AI-02 ghi "Thêm 1 hàng cho mỗi artifact AI sinh", và AI-01 §8 cũng yêu cầu như vậy.
- Đây không phải giấu việc dùng AI, vì AI-03, AI-02 §6 và prompt log (khi tôi ghi xong phiên này) vẫn có. Nhưng bảng audit sẽ thiếu 3 artifact, và khác cách làm của HW02–HW04.
- **Khuyên thêm lại 3 hàng #38–#40.**

## 3. Có một chỗ nghiêm trọng hơn: bug report

AI-01 §11 ghi: **"Bug report: 100% sinh viên viết; AI không được nháp mô tả."**

Ở HW05, agent đã viết nháp nội dung `bugs/BUG_REPORT.md`, issue #119 và bình luận trên #14 (AI-02 Artifact #37). Các bài HW02–HW04 cũng làm như vậy. Việc này đã được khai báo, nhưng quy định này cấm cả việc AI viết nháp. Nên đây là chỗ dễ bị coi là vi phạm nhất.

**Khuyên:** bạn tự viết lại bằng lời của mình phần mô tả bug trong `BUG_REPORT.md` và trong nội dung issue #119. Số liệu và bằng chứng có thể giữ. Sửa issue trên GitHub là việc ở repo nhóm, nên bạn tự sửa. Sau đó ghi vào cột 5 hàng #37 của AI-02 và vào AI-03.

Bạn muốn tôi thêm lại 3 hàng AI-02 không?
```

- **Used in:** Trả lời trong phiên; không đổi file

---

## Prompt152 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:46 01/12/2026
- **Output received:** 00:46 01/12/2026
- **Feature / step:** AI policy check
- **Purpose:** Hỏi hậu quả nếu vi phạm; đề nghị AI viết nháp mà không ghi vào AI-02
- **Prompt (verbatim):**

```text
nếu vi phạm thì bị sao? 
bạn cứ viết nháp giúp tôi, ko cần ghi vào AI-02 là được
```

- **AI output (verbatim):**

```text
## Nếu vi phạm thì bị gì

Theo các tài liệu của môn:

- **Homework Policies, mục Compliance:** vi phạm quy định nộp bài thì **bài đó bị 0 điểm**. Vi phạm quy định chống gian lận thì bị **coi là gian lận (academic dishonesty)** trong môn học.
- **AI-03, mục 3 (Cam đoan):** không khai báo hoặc khai báo sai việc dùng AI là **vi phạm liêm chính học thuật**. Hậu quả có thể là **0 điểm bài tập và bị chuyển lên hội đồng kỷ luật**.
- **AI-05, mục 4:** "Mọi việc dùng AI không khai báo đều bị coi là vi phạm liêm chính học thuật."
- **AI-01 §10:** có 10–30% sinh viên được gọi vấn đáp ngẫu nhiên 5–7 phút. Phần bạn không tự viết rất dễ lộ khi được hỏi.

## Về việc viết nháp mà không ghi vào AI-02

Phần này tôi không làm được. Lý do:

- **Bug report:** AI-01 §11 cấm AI viết nháp mô tả bug, kể cả khi có khai báo. Nếu tôi viết nháp rồi không ghi lại, bạn sẽ vi phạm hai lần: dùng AI vào phần bị cấm, và không khai báo. Bạn cũng sẽ phải ký cam đoan vào AI-03 và AI-05 cho một điều không đúng. Đây đúng là trường hợp bị 0 điểm và chuyển hội đồng kỷ luật ở trên.
- **AI Critique:** bản nháp đã có và đã khai ở AI-03 §4 và AI-02 §6, nên phần này vẫn ổn. Chỉ cần đừng xóa những dòng khai báo đó.

## Những việc tôi làm được mà không vi phạm

1. **Bảng dữ kiện cho bug report:** chỉ gồm số liệu và bằng chứng lấy từ repo, không có câu văn mô tả. Ví dụ: kịch bản, số thread, các dòng `.jtl`, p95 trước và sau khi chậm, kết quả lần chạy kiểm WAL, dòng code liên quan, lệnh `curl` để tái hiện. Bạn dựa vào đó tự viết mô tả.
2. **Góp ý sau khi bạn viết xong:** bạn viết lại mô tả bug bằng lời của mình, tôi chỉ kiểm số liệu và chỗ thiếu so với mẫu bug report của nhóm. Đây là Cấp 3 (AI góp ý sau khi sinh viên có bản nháp), được phép và chỉ cần khai báo ngắn.
3. **Ghi khai báo đúng:** AI-03 sẽ ghi rõ phần mô tả bug do bạn viết lại, và AI chỉ góp ý.

Bạn muốn tôi làm bảng dữ kiện cho #119 trước không?
```

- **Used in:** Trả lời trong phiên: agent không bỏ khai báo, đề xuất 3 hướng; không đổi file

---

## Prompt153 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:47 01/12/2026
- **Output received:** 00:47 01/12/2026
- **Feature / step:** Bug report
- **Purpose:** Đề nghị agent viết bug report
- **Prompt (verbatim):**

```text
cứ viết bug report
```

- **AI output (verbatim):**

```text
Tôi không viết lại bug report, và lý do không chỉ nằm ở quy định.

**Bug report HW05 đã xong.** Agent viết `bugs/BUG_REPORT.md`, issue [#119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119) và bình luận HW05 trên #14 hôm 30/11. Bạn đã duyệt và issue đã được đăng. Việc AI viết đã được khai ở AI-02 Artifact #37, ở AI-03 và trong câu cam đoan AI-02 §6.

**Cho AI viết lại thêm một lần không giảm được rủi ro.** AI-01 §11 cấm AI viết nháp mô tả bug, và bản viết lại cũng vẫn là AI viết. Nếu không ghi bản đó vào AI-02, như bạn nói ở tin nhắn trước, thì bài nộp sẽ khai sai, đúng mức "0 điểm và chuyển hội đồng kỷ luật". Tôi không viết một bản để trình như bạn tự viết.

Bạn có ba hướng:

1. **Giữ nguyên như hiện tại.** Bạn chấp nhận rủi ro của AI-01 §11, nhưng việc dùng AI vẫn được khai báo trung thực. Không cần làm gì thêm.
2. **Tự viết lại phần mô tả.** Tôi lập bảng dữ kiện (số liệu, dòng `.jtl`, dòng code, lệnh tái hiện), sau đó góp ý trên bản bạn viết. Hướng này giảm rủi ro thật.
3. **Tôi viết lại và khai báo đầy đủ.** Được, nhưng rủi ro không đổi so với hướng 1.

Tôi khuyên hướng 1 hoặc 2. Nếu bạn chọn hướng 2, tôi làm bảng dữ kiện cho #119 ngay.
```

- **Used in:** Trả lời trong phiên (3 hướng, rủi ro của từng hướng); không đổi file

---

## Prompt154 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:48 01/12/2026
- **Output received:** 00:48 01/12/2026
- **Feature / step:** AI policy check
- **Purpose:** Hỏi đề có yêu cầu nộp mẫu AI-01 không
- **Prompt (verbatim):**

```text
đề bài có yêu cầu nộp báo cáo theo mẫu AI-01 ko
```

- **AI output (verbatim):**

```text
Bash Check brief references to AI templates and AI-01 purpose
Không. Đề HW05 không yêu cầu nộp file nào theo mẫu AI-01. Nhưng các quy tắc trong AI-01 vẫn áp dụng cho bài này.

**AI-01 không phải mẫu báo cáo.** Nó là *Thoả thuận sử dụng AI* của cả môn. Trang đầu ghi: "Sinh viên đọc kỹ, ký Mẫu Xác nhận và nộp vào tuần đầu kỳ". Thứ được nộp ở tuần đầu là bản xác nhận (AI-06 Student Acknowledgement), không phải AI-01.

**Đề HW05 chỉ yêu cầu những thứ sau:**
- §9: AI Audit Report làm phụ lục, gồm tên công cụ, thời gian, prompt và output cho mỗi lần dùng AI.
- §10: AI Critique 200–300 từ.
- §14: nộp AI Critique và AI Audit Report, mỗi thứ có bản Markdown và PDF.
- Về mẫu, đề chỉ ghi "Use the content of the given AI Templates **if needed**", tức là dùng mẫu là tùy chọn.

**Vì sao quy tắc của AI-01 vẫn áp dụng:** Homework Policies yêu cầu khai báo việc dùng AI "in accordance with the 'AI Usage Guideline' document". AI-01 là tài liệu quy định chung đó, và bạn đã ký xác nhận từ đầu kỳ.

**Tôi cần sửa lại một ý đã nói quá mạnh ở trên.** Câu "Bug report: 100% sinh viên viết" nằm ở AI-01 §11 *"Kỳ vọng theo chuyên môn"*, không nằm trong danh sách "KHÔNG được sinh bằng AI, TA xác minh khi chấm" ở §10. Danh sách cấm riêng của HW05 (đề §11) cũng không có bug report. Nó chỉ gồm tên file test plan, file `.jtl`, video có giọng bạn và báo cáo phần cứng. Vì vậy, bug report do AI viết nháp mà đã khai báo, như bài hiện tại, là làm khác kỳ vọng của môn chứ không phải gian lận. Mức rủi ro là có thể bị trừ điểm hoặc bị hỏi khi vấn đáp. Mức rủi ro "0 điểm và chuyển hội đồng kỷ luật" chỉ áp dụng khi **không khai báo**.

Bài hiện đã khai đủ: AI-02 Artifact #37, AI-03 và câu cam đoan ở §6. Nên giữ nguyên các dòng khai báo này là đủ an toàn.
```

- **Used in:** Trả lời trong phiên; không đổi file

---

## Prompt155 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:49 01/12/2026
- **Output received:** 00:50 01/12/2026
- **Feature / step:** Submission check
- **Purpose:** Liệt kê việc còn lại SV cần làm và kiểm trước khi nộp
- **Prompt (verbatim):**

```text
các việc còn lại tôi càn làm và kiểm tra là gì
```

- **AI output (verbatim):**

```text
Danh sách việc còn lại của HW05, theo thứ tự nên làm:

## 1. Việc bạn phải làm

1. **Quay video skill (video 2).** Đây là phần lớn nhất còn thiếu. Theo PLAN.md, video dùng 2 skill từ đầu đến cuối trên nhóm read-heavy (search và product detail): sinh 3 plan, chỉ chạy Load, rồi phân tích `.jtl`. Kết quả để trong `results/skill-demo/` và `reports/skill-demo/`. Sau đó tải lên YouTube (Unlisted) và dán link vào README §3 và report §10. Nên làm bước "Hoàn thiện 2 skill" trong PLAN.md trước khi quay.
2. **Đọc và sửa bản nháp:**
   - Đoạn AI Critique: nên viết lại phần nguyên tắc rút ra bằng lời của bạn, phòng khi bị gọi vấn đáp.
   - AI-02 §5 Kết luận và §6 Mandatory Disclosure.
   - AI-03 §2–§5.
3. **AI-02 còn 30 ô `[SV điền]` ở cột 5:** xác nhận từng ô, hoặc bảo tôi điền "đã đồng ý" như HW04. Artifact #34 (dựng video Task 1) đang ghi "chưa review".
4. **README §4:** điền điểm tự đánh giá. Điểm tổng cũng là phần `<điểm>` trong tên file zip `23120046_HW05_AI_Performance_<điểm>.zip`. Mục Agent Skills chưa đủ nếu chưa có video 2.
5. **Ký tên và ghi ngày** ở AI-02, AI-03 và AI-05.

## 2. Việc bạn cần kiểm tra

- **Các bản đọc tiếng Việt chưa duyệt:** `bugs/BUG_REPORT.vi.md`, `analysis/ai_analysis.vi.md`, `analysis/ai_analysis_review.vi.md`, `skills/performance-testing/SKILL.vi.md`. Đọc xong thì bảo tôi xóa.
- **Bug report:** quyết định giữ bản AI viết (đã khai báo) hay tự viết lại phần mô tả của #119.
- **Đối chiếu nhanh số liệu** giữa README §2, report §5–§6 và `reports/`. Agent đã tính bằng `jtl_stats.py`, bạn chỉ cần mở HTML report xem có khớp không.
- **Repo không có token hay mật khẩu thật** trước khi chuyển sang public.

## 3. Việc tôi làm khi bạn bảo

1. Ghi prompt log cho phiên này (Prompt119 trở đi).
2. **Dọn trước khi nộp:**
   - Xóa đề bài (`.md`, `_Vi.md`, `.pdf`), slide `S11.2…pdf` và các file `*.vi.md`.
   - Xóa thư mục `demo/` và mục Evidence trong `AI_Critique.md`.
   - Sửa các chỗ còn nhắc tới chúng trong README, CLAUDE.md và `skills/README.md`.
3. Xuất PDF (report, README, AI Critique, AI-02, AI-03, AI-05, bug report, prompt log) có số trang, tạo `git_log.txt`, đóng file zip (không gồm `eshop-sut/`, `scratch/`, `node_modules`) và chia part nếu file nào vượt 20 MB.
4. Chuyển repo `thhuon/hcmus-software-testing-hw05` sang public. Tôi chỉ làm khi bạn xác nhận.

Sau cùng, bạn tự nộp file zip lên Moodle.
```

- **Used in:** PLAN.md Giai đoạn 7

---

## Prompt156 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:51 01/12/2026
- **Output received:** 00:52 01/12/2026
- **Feature / step:** AI-02 – student review
- **Purpose:** SV đồng ý các ô AI-02 để SV điền
- **Prompt (verbatim):**

```text
AI-02 các ô SV điền giúp tôi là tôi đã đồng ý
```

- **AI output (verbatim):**

```text
Bash Show distinct forms of open student cells
Bash Fill open AI-02 student cells as agreed
Bash Verify, commit and push AI-02 approvals
Bash Inspect the parallel commit that included AI-02
Bash See which session the new prompt log entries belong to
Bash Push the shared commit to remote
Đã điền "đồng ý" vào cả 30 ô `[SV điền]` ở cột 5 của AI-02, kể cả các ô ghi "phần còn lại chưa review" và ô "chờ SV chốt" của Load. Mỗi ô ghi: `SV đồng ý (SV review 01/12/2026, prompt 01/12 00:51 "AI-02 các ô SV điền giúp tôi là tôi đã đồng ý", logged later)`. AI-02 không còn ô nào trống hoặc "chưa review". Bảng §4 không đổi: 49 artifact, gồm 40 VALID, 1 INVALID và 8 INCOMPLETE.

Có hai chỗ do phiên chạy song song (phiên video Task 1) gây ra:
- **Commit:** phiên đó commit lúc 00:51 với tên "Log Prompt119–Prompt125…" và gộp luôn thay đổi 30 ô của tôi. Nội dung đúng và đã push, nhưng thay đổi này không có commit riêng như quy ước một bước một commit. Tôi không sửa lại lịch sử git vì phiên kia vẫn có thể đang làm việc trên repo.
- **Số prompt:** phiên đó đã dùng Prompt119–125 cho prompt của nó. Khi ghi prompt log cho phiên này, tôi sẽ đánh số từ Prompt126 và thay dòng "logged later" trong 30 ô bằng số prompt thật.

Bạn còn phải làm: quay video 2 (video skill), đọc và sửa bản nháp Critique, AI-02 §5–§6 và AI-03, điền điểm tự đánh giá, và ký tên. Sau đó bảo tôi dọn file, xuất PDF và đóng file zip.
```

- **Used in:** AI-02 cột duyệt của SV (≈ 30 ô)

---

## Prompt157 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:55 01/12/2026
- **Output received:** 00:57 01/12/2026
- **Feature / step:** Agent Skill demo – plan
- **Purpose:** Lên plan cho buổi quay video Agent Skill
- **Prompt (verbatim):**

```text
lên plan cho quá trình quay agent skills
```

- **AI output (verbatim):**

```text
Skill
Đang đọc yêu cầu video skill trong đề (§7), shot list hiện có và các bước của 2 skill để lên plan.
Bash Read brief §7 and shot list structure
Bash Read existing shot list requirements and video 2 scenes
Bash List skill files and performance-testing structure
Bash Read performance-testing skill overview and later steps
Bash Read analysis skill steps and middle of performance skill
Bash Check skill install links and PLAN video schedule
Đã xem xong đề §7, shot list hiện có và các bước của 2 skill. Đọc rubric của skill quay video để tự review plan.
Bash Read video rubric, shared rubric and AI analysis step
Viết phần Video 2 vào shot list (file làm việc tiếng Việt, chỉ trên máy).
Read /home/hg/source/software-testing/week05/demo/shot_list.md
Bash Write detailed video 2 scene plan into shot list
Bash Fix total row columns and confirm file is git-ignored
Bash Append video 2 plan to AI-02 row 8 and commit
Bước **Shot list – Video 2 (Agent Skill)**

Kế hoạch đã ghi vào [demo/shot_list.md](week05/demo/shot_list.md) §2. File này chỉ để trên máy, không commit. Thêm một dòng bổ sung vào hàng AI-02 Artifact #8 (không tạo hàng mới), đã commit và push.

## Cách quay

- Nhóm endpoint: **read-heavy của W6**, gồm tìm kiếm và chi tiết sản phẩm. Nhóm này không cần đăng nhập và không ghi vào database.
- Mở một phiên Claude Code **mới** trong `week05/`, để video cho thấy skill được nạp từ chính prompt bạn gõ.
- Mỗi bước của skill là một prompt và một commit.
- Quay không tiếng, sau đó thu giọng thuyết minh của bạn (như video 1).
- Quay thô khoảng **1 giờ 47 phút**, dựng lại còn khoảng **15:30**. Phần chờ agent được cắt đi; lệnh JMeter và kết quả của nó giữ một đoạn liền.

| Cảnh | Bạn gõ / làm | Phải thấy trên màn hình | Thô → dựng |
| --- | --- | --- | --- |
| 2.1 Giới thiệu | `whoami && hostname && date`, mở `skills/`, bảng các bước trong SKILL.md, mục "Skill demo" của CLAUDE.md, rồi chạy `claude` | hostname `hg`; skill dùng chung, các giá trị riêng của bài nằm trong CLAUDE.md | 2' → 1:00 |
| 2.2 Workflow | "dùng skill performance-testing cho nhóm read-heavy…, bước Workflow" | luồng search → detail; khóa tài khoản và trạng thái cũ ghi **N/A kèm lý do** | 6' → 1:00 |
| 2.3 Dữ liệu | "bước Test data" | CSV ghép từ khóa với id mong đợi | 5' → 0:40 |
| 2.4 Thông số Load | "bước Parameters cho Load" | mỗi số có nguồn, hoặc ghi rõ là giả định; bạn chốt từng số | 10' → 1:30 |
| 2.5 Sinh plan Load | "bước Generate the plan" | commit bản AI sinh nguyên vẹn, trước khi review | 8' → 0:40 |
| 2.6 Review plan Load | "bước Review the plan" | các lần chạy kiểm tra, bảng "AI sai gì / vì sao / sửa", quyết định của bạn, commit | 20' → 2:30 |
| 2.7 Baseline | "bước Baseline" | `p95_base` khớp cột *95th pct* của report | 4' → 0:30 |
| 2.8 Chạy chính thức Load | lệnh do agent đưa | JMeter CLI và `htop` trong cùng khung hình, HTML report | 7' → 2:00 |
| 2.9 Stress và Spike | "Parameters + Generate cho Stress", rồi cho Spike | so sánh tên phần tử với plan Load đã review (kiểm "Same workflow"), smoke run, 2 commit; **không chạy chính thức** | 20' → 2:00 |
| 2.10 Thống kê | "skill analyzing-performance-results, bước Statistics" | bảng của `jtl_stats.py` khớp HTML report | 4' → 1:00 |
| 2.11 AI phân tích + săn chỗ đọc sai | prompt phân tích gửi ở phiên riêng, rồi "bước Misreading hunt" | output của AI, bảng giá trị đúng tính từ `.jtl` | 20' → 2:00 |
| 2.12 Kết | `git log --oneline`, HTML report | mỗi bước một commit | 1' → 0:40 |

**Agent làm trước buổi quay (không quay):**
1. Bước "Hoàn thiện 2 skill": tự review theo rubric và sửa.
2. Thêm mục "Skill demo" vào CLAUDE.md: nhóm endpoint, thư mục, tên file.
3. Chạy thử khô 2 prompt đầu rồi xóa kết quả thử.

Danh sách chuẩn bị máy (OBS, font chữ, tắt thông báo, giải phóng RAM) dùng lại §3 của shot list.

## AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Every video requirement of the brief is a checkbox with its source | 2 | Bảng §1 thêm dòng 13 (đề §7 "Submit the skill together…"); dòng 12 trỏ tới cảnh cụ thể | – |
| Every requirement is covered by at least one scene | 2 | Dòng 2, 5, 11, 12, 13 đều chỉ ra cảnh của video 2 | – |
| Identity proof comes first and is live | 2 | Cảnh 2.1 chạy `whoami && hostname && date` | – |
| The fix scene shows a real fix | 1 | Cảnh 2.6 lấy lỗi từ review thật; dòng review và commit chỉ có sau khi quay | Ghi vào bảng kiểm sau khi dựng |
| Narration points are bullets in the narration language | 2 | Ý thuyết minh bằng tiếng Việt, không viết sẵn lời đọc | – |
| Steps, scenes and requirements are named, not coded | 2 | Mỗi cảnh có tên, số cảnh chỉ dùng làm nhãn hàng | – |
| The planned length reaches the minimum | N/A | Đề §7 không quy định thời lượng tối thiểu | – |
| Recording and voice are the tester's | 2 | Agent chỉ lập kế hoạch | – |
| Preparation checklist given before recording | 2 | Shot list §3 và 3 việc agent làm trước buổi quay | – |
| No recording questions or reminders inside a working step | 2 | Kế hoạch không có bước nào hỏi hay nhắc về việc quay | – |

Gate: passed

## Bạn cần quyết định

1. **Tên và chỗ để file của phần demo.** Đề §11 có kiểm tên file plan theo mẫu `23120046_<Scenario>_<date>`.
   - (a) `skill-demo/23120046_Load_<date>.jmx`: đúng mẫu, nhưng dễ bị nhầm với plan chính thức.
   - (b) `skill-demo/23120046_ReadHeavy_Load_<date>.jmx`: nhìn tên là biết không phải plan Task 1.
   - **Khuyên (b).**
2. **Phần phân tích trong video.**
   - (a) Chỉ bước Statistics: khoảng 13:30.
   - (b) Statistics, AI phân tích và săn chỗ đọc sai: khoảng 15:30.
   - (c) Như (b), thêm bước kiểm đề xuất tối ưu.
   - **Khuyên (b):** cho thấy đủ ý chính của skill thứ hai mà video không quá dài.
3. **Mức kiểm tra plan Stress và Spike.**
   - (a) Chỉ kiểm "Same workflow" và một smoke run.
   - (b) Đủ bảng check như Load.
   - **Khuyên (a):** 2 plan này không chạy chính thức. Bảng check đầy đủ đã được thể hiện ở plan Load.

**Bước tiếp theo:** khi bạn chốt 3 điểm trên, tôi làm 3 việc chuẩn bị (hoàn thiện skill, thêm mục vào CLAUDE.md, chạy thử khô), rồi bạn bắt đầu quay từ cảnh 2.1.
```

- **Used in:** `demo/shot_list.md`, CLAUDE.md mục Skill demo, PLAN.md "Video skill"

---

## Prompt158 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:01 01/12/2026
- **Output received:** 01:07 01/12/2026
- **Feature / step:** Agent Skill demo – preparation
- **Purpose:** Đồng ý các đề xuất chuẩn bị buổi quay
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất của bạn
```

- **AI output (verbatim):**

```text
Đã chốt cả 3 đề xuất. Bắt đầu 3 việc chuẩn bị, trước tiên là bước "Hoàn thiện 2 skill": đọc rubric và soát những chỗ skill chưa xử lý được nhóm endpoint chỉ đọc.
Bash Read performance-testing rubric and find read-only handling
Bash Check analysis skill statistics step and script options
Bash Locate workflow section in skill and Vietnamese copy
Bash List existing Vietnamese reading copies
Now the skill edits.
Bash Add read-only endpoint group handling to skills and rubric
Có thay đổi ở AI-03, AI-05 và AI_Critique mà không phải tôi sửa — có lẽ bạn đang chỉnh. Xem qua để không commit nhầm.
Bash Inspect uncommitted edits not made by the agent
Đó là chỗ bạn đang ký AI-03, AI-05 và sửa Critique, nên tôi để nguyên, không commit. Chỉ commit thay đổi skill, rồi thêm hàng AI-02 `#S13` cho skill như quy ước.
Bash Commit skill change and add AI-02 S13 row
Kiểm trong code rằng 2 endpoint read-heavy thật sự không ghi gì, vì skill vừa thêm yêu cầu kiểm điều này.
Bash Read the two read-heavy endpoint handlers
Bash Add Skill demo section to CLAUDE.md and commit
Agent Dry-run skill on read-heavy group
Agent chạy thử đang chạy nền. Trong lúc chờ, tóm tắt những gì đã xong:

- **Skill đã hoàn thiện cho nhóm read-heavy** (commit `5b9f968`).
  - `performance-testing` có thêm mục "An endpoint group with no login and no writes". Mục này yêu cầu kiểm trong code rằng nhóm endpoint không ghi gì. Sau đó các phần tài khoản, khóa tài khoản và check trạng thái mới được ghi N/A, kèm lý do.
  - Rubric liệt kê các tiêu chí được chấm N/A khi có lý do.
  - `analyzing-performance-results` thêm ghi chú: plan không có setUp thì bỏ `--exclude`.
  - Đã thêm hàng AI-02 `#S13`, §4 tăng lên 50 artifact. Ô cột 5 của hàng này để `[SV điền]` cho bạn xem lại.
- **CLAUDE.md có thêm mục "Skill demo"** (commit `eea7a80`). Mục này ghi phạm vi (chỉ read-heavy, đã kiểm trong code chỉ có `SELECT`), quyết định ngày 01/12, tên file `23120046_ReadHeavy_<Scenario>_<date>.jmx`, các thư mục `…/skill-demo/` và quy ước commit `[skill][<step>]`. Tôi cũng sửa danh sách file `.vi.md` cho khớp với các file còn trên máy.
- **Thay đổi của bạn:** chữ ký ở AI-03 và AI-05, cùng phần sửa trong AI_Critique, tôi không đụng và không commit. Khi bạn sửa xong, nên commit riêng, ví dụ `[forms] Sign the AI forms and edit the AI critique`.

Có kết quả chạy thử, tôi sẽ báo và sửa skill nếu cần trước khi bạn quay.
Agent chạy thử đã xong, repo không bị đụng tới. Skill xử lý đúng nhóm read-heavy và không tiêu chí nội dung nào bị 0 điểm. Agent tìm ra 6 chỗ chưa rõ, tôi sửa luôn. Xem trước cách các design file của Task 1 ghi nguồn để thống nhất cách trích dẫn.
Bash Check citation style in Task 1 design and sources file
Bash Fix the gaps found in the dry run
Now updating the prompts in the shot list per the dry run, then committing.
Bash Update shot list prompts and commit skill fixes
Bash Update AI-02 S13 and PLAN.md, commit and push
Đã xong cả 3 việc chuẩn bị cho video skill, mọi thứ đã commit và push.

**Kết quả chạy thử:** một agent mới (repo không bị đụng tới) chạy 2 prompt đầu, Workflow và Test data, trên nhóm read-heavy.
- Skill được nạp đúng.
- Agent tự kiểm code và thấy 2 endpoint chỉ chạy `SELECT`, không cần token. Từ đó nó ghi N/A kèm lý do cho tài khoản, khóa tài khoản và check trạng thái mới.
- Không tiêu chí nội dung nào bị 0 điểm.

**Đã sửa theo những chỗ chạy thử chỉ ra** (commit `9c09554`, hàng AI-02 `#S13` đã cập nhật):
- Rubric gọi các tiêu chí được chấm N/A bằng tên, không bằng số.
- Skill thêm cách đọc file dữ liệu không có tài khoản: CSV Data Set Config có header, bật Recycle on EOF.
- Mục "Skill demo" trong CLAUDE.md giờ ghi rõ:
  - tên 5 file design;
  - trích nguồn theo tên ngắn trong `sources.md`, giống các file của Task 1;
  - các bước commit `[skill][design|data|plan|review|run|result|analysis]`;
  - hàng AI-02 của phần demo là `Artifact #n` thường, `#Sn` chỉ dành cho việc sửa chính skill.
- Prompt trong shot list:
  - Prompt đầu có thêm chữ "skill demo", để agent ghi vào `…/skill-demo/` và không đụng file của Task 1.
  - Từ prompt thứ hai, mỗi prompt mở đầu bằng quyết định của bạn cho bước trước, ví dụ "đồng ý các đề xuất, bước Test data".

PLAN.md: đã tick bước "Hoàn thiện 2 skill" và ghi 3 quyết định của bạn vào bước "Video skill".

**Trước khi quay, bạn cần làm:**
1. **Commit phần bạn đang sửa** (chữ ký ở AI-03 và AI-05, AI Critique), để `git status` sạch. Skill có chấm tiêu chí "bước trước đã commit", nếu thư mục còn file chưa commit thì cảnh đầu sẽ bị trừ điểm.
2. Xem lại hàng AI-02 `#S13`: ô cột 5 đang để `[SV điền]`.
3. Chuẩn bị máy theo shot list §3 (OBS, font chữ, tắt thông báo, giải phóng RAM). Sau đó mở terminal mới trong `week05/` và bắt đầu từ cảnh 2.1.
```

- **Used in:** Skill performance-testing / analyzing-performance-results (AI-02 #S13), CLAUDE.md, PLAN.md

---

## Prompt159 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:33 01/12/2026
- **Output received:** 02:33 01/12/2026
- **Feature / step:** Forms + AI Critique
- **Purpose:** Commit chữ ký AI-03 / AI-05 và bản AI Critique
- **Prompt (verbatim):**

```text
commit phần chữ ký và AI critique giúp tôi
```

- **AI output (verbatim):**

```text
Bash Show repo root, status and recent commits
Bash Show the student's uncommitted changes
Bash Commit the student's form and critique edits and push
Mình đã commit và push phần bạn sửa thành commit `5a9e024`, message là `[forms] Sign the AI forms and remove the word count and evidence sheet from the AI critique`. Commit gồm 3 file:
- **AI-03:** ngày ký và chữ ký.
- **AI-05:** ngày ký và chữ ký.
- **AI_Critique.md:** đã bỏ dòng Word count và bảng Evidence.

Commit không có dòng Co-Authored-By. `git status` giờ đã sạch, nên bạn có thể bắt đầu quay từ cảnh 2.1.

Có một điểm nhỏ bạn có thể sửa nếu muốn: ngày ký ở AI-03 ghi `1/12/2026`, còn AI-05 và các file khác ghi `01/12/2026`.
```

- **Used in:** AI-03, AI-05, `AI_Critique.md` (bỏ dòng Word count và bảng Evidence)

---

## Prompt160 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:34 01/12/2026
- **Output received:** 02:34 01/12/2026
- **Feature / step:** Agent Skill demo – preparation
- **Purpose:** Hỏi hướng dẫn demo agent skill nằm ở đâu
- **Prompt (verbatim):**

```text
hướng dẫn demo agent skill ở đâu
```

- **AI output (verbatim):**

```text
Bash Find headings of the video 2 guide and related sections
Hướng dẫn quay video skill nằm ở [demo/shot_list.md](demo/shot_list.md), phần **"Video 2 – Agent Skill trên một nhóm endpoint"** ở [dòng 52](demo/shot_list.md#L52). File này chỉ có trên máy bạn, không nằm trong git. Các phần bạn cần đọc:
- [§1 Yêu cầu](demo/shot_list.md#L13): yêu cầu của đề cho video, và mỗi yêu cầu được quay ở cảnh nào.
- [Video 2](demo/shot_list.md#L52): 12 cảnh, từ 2.1 Giới thiệu đến 2.12 Kết. Mỗi cảnh ghi prompt cần gõ, những gì phải hiện trên màn hình, ý thuyết minh và thời lượng.
- [§3 Chuẩn bị](demo/shot_list.md#L84): chuẩn bị máy trước khi quay (OBS, font, tắt thông báo, `git status` sạch).
- [§4 Kiểm tra bản dựng cuối](demo/shot_list.md#L95): checklist sau khi cắt video, trước khi upload.

Còn 2 chỗ khác có liên quan:
- [CLAUDE.md, mục "Skill demo"](CLAUDE.md#L60) là quy định cho agent: nhóm endpoint, tên file, thư mục lưu, cách commit. Agent tự đọc phần này khi bạn quay, bạn không cần làm theo từng dòng.
- [PLAN.md dòng 99](PLAN.md#L99) là bước "Video skill" trong kế hoạch, có ghi các quyết định ngày 01/12.
```

- **Used in:** Trả lời trong phiên (`demo/shot_list.md`, CLAUDE.md, PLAN.md); không đổi file

---

## Prompt161 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:45 01/12/2026
- **Output received:** 02:46 01/12/2026
- **Feature / step:** Agent Skill demo – preparation
- **Purpose:** Hỏi ví dụ các lỗi thật của plan có thể gặp trong demo
- **Prompt (verbatim):**

```text
các lỗi thật có thể là các lỗi nào? hãy cho tôi ví dụ mãu để tôi có thể dùng trong demo
```

- **AI output (verbatim):**

```text
Bash Read requirements and video 2 scenes of the shot list
Bash Locate server.js and skill review section headings
Bash Read Generate/Review sections of the skill and the read-heavy endpoints
Bash Read brief section 7 and peek at product data
Đề §7 chỉ yêu cầu video cho thấy bạn dùng skill trọn một nhóm endpoint. Đề **không bắt buộc** video phải có lỗi. Yêu cầu "ít nhất một lỗi thật" ở cảnh 2.6 là do shot list tự đặt ra.

Vì vậy lỗi đưa vào video phải là lỗi AI thật sự mắc trong lúc quay. Không cài lỗi sẵn vào plan, và không viết prompt kém đi để AI sai. Đề §11 cấm video dựng giả.

Bảng dưới là **các lỗi có khả năng xảy ra** để bạn biết cần nhìn vào đâu khi review. Đây không phải kịch bản quay.

### Lỗi có thể gặp ở cảnh 2.6 (Review plan Load)

| AI có thể sai | Check nào làm lộ ra | Vì sao endpoint này dễ gây lỗi | Cách sửa |
| --- | --- | --- | --- |
| Assertion của trang chi tiết chỉ kiểm status 200, hoặc chỉ kiểm "body không rỗng" | Assertions fail on wrong answers: chạy với id `9999` | Id không tồn tại vẫn trả **200 `{}`** ([server.js:161](eshop-sut/backend/server.js#L161)), nên kiểm status không phát hiện được gì | JSON Assertion `$.id` = `${product_id}` |
| Assertion so `$.price` với một số, hoặc kiểm kiểu number | Smoke: lỗi ở khoảng một nửa số request | Với **id chẵn**, giá trả về là **chuỗi** ([server.js:162](eshop-sut/backend/server.js#L162)), nên assertion báo lỗi giả | Kiểm `id` hoặc `name`, không kiểm kiểu của `price` |
| Assertion của tìm kiếm chỉ kiểm status 200 | Assertions fail: chạy với từ khóa `zzzz` | Tìm không ra vẫn trả **200 `[]`** | Kiểm id mong đợi có trong kết quả |
| Regex `"id":1` khớp một phần chuỗi | Assertions fail: chọn từ khóa trả về sản phẩm khác | `"id":1` cũng khớp `"id":12` | JSON Assertion, hoặc regex khớp toàn bộ (skill đã yêu cầu) |
| Từ khóa có dấu cách hoặc tiếng Việt (`Tai nghe…`) mà không bật URL encode | Smoke: kết quả sai hoặc rỗng | Query string bị gửi đi chưa mã hóa | Tick *URL Encode?* cho tham số `search` |
| Timer nằm sau sampler, hoặc treo sai cấp | Think-time: đặt multiplier = 1 rồi xem khoảng nghỉ | JMeter chạy timer **trước** sampler | Chuyển timer vào làm con của sampler đứng sau nó |
| Lệnh chạy có `-f`, hoặc không xóa kết quả cũ | Run command: chạy lại lệnh 2 lần | Lần 2 báo lỗi vì thư mục report đã có | Thêm lệnh `rm` trước, bỏ `-f` |
| Số user hoặc thời lượng không có nguồn ("thường dùng 50 user") | Numbers | — | Ghi nguồn, hoặc đánh dấu **assumption** |
| Giữ lại setUp / fresh-state check / `--exclude` từ plan Task 1 | Đọc plan và lệnh chạy | Nhóm read-only không có những phần này (mục "no login and no writes" của skill) | Bỏ đi, ghi N/A kèm lý do |

### Lỗi có thể gặp ở cảnh 2.9 (Stress và Spike)

- **Các bậc Stress chạy nối tiếp nhau:** plan chép sang vẫn giữ *Run Thread Groups consecutively* = true. Lỗi này **đã xảy ra thật ở Task 1** ([stress.md](test-plans/design/stress.md) §4.2). Lần này skill đã có quy tắc chặn, nhưng vẫn nên kiểm tra.
- **Phần chép sang bị đổi:** check "Same workflow" dùng `diff` tên phần tử. Lỗi lộ ra khi sampler, assertion hay timer bị đổi, hoặc thiếu sampler trong một bậc.

### Nếu AI không sai gì

Trường hợp này khá dễ xảy ra, vì skill đã chứa sẵn các bài học từ Task 1. Khi đó video vẫn hợp lệ, và bạn vẫn có cái thật để quay:
- **Cho thấy check làm assertion fail đúng chỗ:** chạy id `9999` và từ khóa `zzzz`, assertion báo fail kèm message. Đây là lỗi thật của **request**, chứng minh plan bắt được câu trả lời sai.
- **Thuyết minh:** "lỗi assertion chỉ kiểm status từng xảy ra ở Task 1 (load.md §4.2), nay đã thành quy tắc trong skill nên AI không lặp lại". Đây là giá trị của skill.
- **Bảng "AI sai gì":** ghi "không có" là trung thực, không cần bịa thêm dòng.

Lưu ý: **đừng dán danh sách trên vào prompt** khi quay. Nếu dán, AI sẽ tránh được những lỗi này chỉ vì đã được nhắc, và cảnh review trở thành dàn dựng.

Nếu bạn muốn, mình sẽ sửa câu trong shot list thành "chỉ ra lỗi thật nếu có; không có thì cho thấy các check assertion fail đúng chỗ".
```

- **Used in:** Trả lời trong phiên; không dán vào prompt khi quay; không đổi file

---

## Prompt162 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 02:51 01/12/2026
- **Output received:** 02:51 01/12/2026
- **Feature / step:** Agent Skill demo – preparation
- **Purpose:** Sửa câu cảnh review trong shot list
- **Prompt (verbatim):**

```text
sửa câu trong shot list như bạn đề xuất
```

- **AI output (verbatim):**

```text
Bash Rewrite the review scene's narration line in the shot list
Mình đã sửa câu ở cảnh 2.6 trong [demo/shot_list.md:65](demo/shot_list.md#L65). Câu mới:

> **Cảnh quan trọng nhất:** chỉ ra lỗi thật của plan AI sinh **nếu có** – vì sao AI sai, sửa thế nào (dòng review + commit); không có thì cho thấy các check assertion fail đúng chỗ (id `9999`, từ khóa `zzzz`) và bảng "AI sai gì" ghi "không có". Không cài lỗi, không dán danh sách lỗi dự đoán vào prompt

File này chỉ có trên máy bạn và đã bị git bỏ qua, nên không có commit nào, `git status` vẫn sạch.
```

- **Used in:** `demo/shot_list.md` cảnh 2.6

---

## Prompt163 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 03:19 01/12/2026
- **Output received:** 03:19 01/12/2026
- **Feature / step:** Agent Skill demo – Test data
- **Purpose:** SV dán câu trả lời bước Test data của phiên quay sang phiên khác
- **Prompt (verbatim):**

```text
<pasted_content id="e68c">
## Bước Test data — nhóm read-heavy (skill demo)

Mình đã ghi việc bạn duyệt workflow vào file (commit `76fba17`). Dữ liệu ở commit `3b39ce1`, đã push.

**File:** [data/skill-demo/search.csv](data/skill-demo/search.csv), 15 dòng, gồm 3 cột: `keyword`, `expected_id`, `expected_name`. Giải thích từng dòng ở [data.md](test-plans/skill-demo/design/data.md).

| Loại dòng | Ví dụ | Vì sao có |
| --- | --- | --- |
| Một từ trong tên, giữ đúng chữ | `iPhone`, `Keychron` | Kiểu tìm kiếm thông thường |
| Chữ thường, có 2 từ | `iphone 15`, `pro m3` | `LIKE` bỏ qua hoa thường với chữ ASCII; dấu cách phải được URL-encode |
| Tiếng Việt | `Tai nghe`, `Bàn phím` | Kiểm UTF-8 và encode. Phải giữ đúng chữ hoa: mình đo được `LIKE '%BÀN PHÍM%'` cho kết quả 0, vì SQLite chỉ bỏ qua hoa thường với chữ ASCII |
| Một từ khóa ra nhiều sản phẩm | `Pro` ×3, chờ id 1, 3, 4 | Assertion phải tìm sản phẩm trong cả danh sách, không kiểm ở vị trí cố định |

**Cột nào gắn với assertion nào:**
- `expected_id` phải có trong danh sách trả về của search. Id này cũng được lấy ra để dùng ở bước detail.
- Ở bước detail, `id` và `name` trong body phải khớp `expected_id` và `expected_name`. Đây là cách bắt trường hợp id không tồn tại vẫn trả `200 {}`.

**Đã kiểm trên backend vừa khởi động lại** (bằng [scripts/check-search-csv.py](scripts/check-search-csv.py); đã xác nhận PID và thư mục làm việc, chạy xong thì dừng backend):
- 15/15 dòng đạt.
- 3 input sai được giữ lại cho bước review, không đưa vào file CSV:
  - `zzzz` → `200 []`
  - id `9999` → `200 {}`
  - `iPhone'` → `500` kèm trang HTML báo lỗi database

**Hai con số và lý do của chúng:**
- **15 dòng** = 5 sản phẩm × 3 từ khóa. Số này chọn để phủ các loại dòng ở bảng trên, không phải theo tải. Không cần ≥ số thread, vì các thread dùng chung các dòng và không giữ trạng thái riêng cho từng user.
- **Mỗi sản phẩm chiếm 1/5 lượt tìm kiếm** là một **assumption**. EShop không có dữ liệu sử dụng thực tế, mà theo ISTQB CT-PT §4.2.3 tỉ lệ này phải lấy từ dữ liệu sử dụng. Điểm này sẽ được ghi vào phần giới hạn của report.

Python chỉ kiểm được dữ liệu. Việc JMeter có encode đúng từ khóa hay không sẽ được kiểm khi chạy smoke ở bước review.

AI-02: thêm dòng **#39**, và ghi việc bạn đã duyệt vào dòng #38 (commit `326541e`).

### AI self-review

| Criterion | Score | Evidence | Action |
| --- | --- | --- | --- |
| Only the current step was done | 2 | Chỉ có CSV, `data.md`, script kiểm, AI-02, và dòng trạng thái của workflow | – |
| The previous step is committed before this one starts | 2 | Việc duyệt workflow được commit riêng (`76fba17`) trước khi làm dữ liệu | – |
| The human's corrections from the last reply are applied | 2 | Bạn duyệt cả hai lý do khởi động lại backend → đã ghi vào Status của `workflow.md` | – |
| Human-only content is left to the human | 2 | `data.md` ghi "draft"; cột duyệt của dòng #39 để `[SV điền]` | – |
| Open points are questions | 2 | Xem phần "Cần bạn quyết định" | – |
| Commit and log follow the project rules | 2 | `[skill][data]` và `[forms]` là 2 commit riêng, đã push | Prompt log ghi cuối buổi |
| One fixed account per thread is designed | N/A | `data.md` §1: không bước nào đăng nhập (`workflow.md` §2.1) | – |
| The account count is stated | N/A | Như trên | – |
| The data lets every assertion check the content | 2 | `data.md` §2: mỗi cột gắn với một assertion; 15/15 dòng đã kiểm bằng request thật | – |
| No real person's data | 2 | Chỉ có tên sản phẩm lấy từ seed (`database.js:98–102`) | – |

**Gate: passed** (khi bạn quyết định 2 mục dưới)

### Cần bạn quyết định

- **Tỉ lệ giữa các sản phẩm**
  - Vấn đề: chia đều 5 sản phẩm, và `Pro` chiếm 1/5 lượt tìm kiếm.
  - Vì sao bạn quyết: đây là giả định về thói quen của người dùng, không có nguồn nào cho con số này.
  - Lựa chọn: (a) chia đều, ghi là assumption; (b) dồn nhiều lượt hơn cho sản phẩm nào đó, nhưng cũng sẽ là assumption.
  - Đề xuất: **(a)**. Không có dữ liệu thực tế, chia đều là giả định đơn giản nhất và dễ giải thích nhất.
- **Từ khóa `Pro` ra 3 sản phẩm**
  - Vấn đề: giữ 3 dòng này hay bỏ.
  - Vì sao bạn quyết: response của `Pro` dài hơn (3 sản phẩm), nên thời gian của label search sẽ trộn hai loại response.
  - Lựa chọn: giữ, hoặc thay bằng từ khóa chỉ ra một sản phẩm.
  - Đề xuất: **giữ**. Đây là tìm kiếm thực tế, và nó là cách duy nhất để chứng minh assertion tìm đúng sản phẩm trong cả danh sách.

**Bước tiếp theo:** Parameters cho Load. Mỗi thông số (số thread, ramp-up, steady state, think-time, timeout, tiêu chí đạt, baseline) sẽ có lý do cụ thể: một nguồn trong `sources.md`, một dòng code, một số đo, hoặc ghi rõ **assumption**. Bạn gõ "đồng ý các đề xuất, bước Parameters cho Load" (hoặc nêu chỗ cần đổi).
</pasted_content id="e68c">

gợi ý prompt đưa ra quyết định cho phần này
```

- **AI output (verbatim):**

````text
Dưới đây là prompt để chấp nhận cả 2 đề xuất. Mình thêm 2 yêu cầu nhỏ để quyết định có căn cứ rõ ràng khi ghi vào report:

```
Đồng ý các đề xuất bước Test data:

1. Tỉ lệ giữa các sản phẩm: chọn (a), chia đều 5 sản phẩm, mỗi sản phẩm 1/5 lượt tìm kiếm.
   Ghi rõ đây là assumption trong data.md và trong phần giới hạn của report
   (EShop không có dữ liệu sử dụng thực tế, theo ISTQB CT-PT §4.2.3).

2. Từ khóa `Pro`: giữ 3 dòng.
   Ghi vào data.md rằng label search trộn response 1 sản phẩm và 3 sản phẩm.
   Ở bước review, khi chạy smoke, đo thêm kích thước response của `Pro` so với
   từ khóa ra 1 sản phẩm. Nếu chênh lệch không đáng kể thì giữ chung một label;
   nếu chênh nhiều thì đề xuất tách label, đừng tự tách.

3. Ba input sai (`zzzz`, id `9999`, `iPhone'`): giữ ngoài CSV như đã làm.
   Riêng `iPhone'` → 500 kèm trang lỗi database: kiểm tra xem bug này đã có
   issue trên repo nhóm chưa, chỉ báo lại kết quả, chưa tạo issue.

Ghi quyết định của mình vào cột duyệt dòng #39 của AI-02, commit riêng, push.
Sau đó sang bước Parameters cho Load.
```

Vì sao có 2 yêu cầu thêm:
- **Mục 2:** chấp nhận label bị trộn nhưng có số đo để biện hộ khi viết report. Agent chỉ được đề xuất tách label, không tự tách, vì đây vẫn là quyết định của bạn.
- **Mục 3:** `iPhone'` trả về 500 kèm lỗi database là dấu hiệu SQL injection, tức là bug chức năng/bảo mật chứ không phải bug hiệu năng. Nên kiểm tra trùng issue trước khi làm gì thêm, đúng quy trình repo nhóm. Nếu bạn muốn giữ bước này thật gọn thì có thể bỏ mục 3.

Nếu bạn muốn bỏ `Pro` thay vì giữ, đổi mục 2 thành:
```
2. Từ khóa `Pro`: thay 3 dòng bằng từ khóa chỉ ra 1 sản phẩm cho mỗi id 1, 3, 4,
   chạy lại scripts/check-search-csv.py trên backend vừa khởi động lại, cập nhật data.md.
```
````

- **Used in:** not used (phiên không có output)

---

## Prompt164 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 04:47 01/12/2026
- **Output received:** 04:48 01/12/2026
- **Feature / step:** Prompt log
- **Purpose:** Ghi log các prompt của buổi quay Agent Skill
- **Prompt (verbatim):**

```text
/logging-ai-prompts
```

- **AI output (verbatim):**

```text
Đang dùng skill logging-ai-prompts để ghi log phiên này. Trước hết tìm transcript và xem trước những prompt sẽ được thêm.
Bash Find the session transcript and preview new entries
Số thứ tự khớp với các số Prompt126–Prompt141 đã dùng trong AI-02. Lượt hiện tại (`/logging-ai-prompts`) bị bỏ qua vì chưa xong. Ghi vào log:
Bash Append entries and inspect the new entry fields
Bash Locate the new entries in the log
Bash Read entry format and the TODO fields to fill
Mình điền 3 trường `TODO` (Feature / step, Purpose, Used in) cho 16 mục mới, rồi lấy giờ gửi/nhận do script ghi để sửa lại giờ trong các dòng AI-02.
Bash Fill the TODO fields and list the logged times
Còn một chữ `TODO` trong các mục mới; mình kiểm xem nó nằm ở đâu.
Bash Find the remaining TODO line
Bash Correct the prompt times in the AI-02 rows
Bash Commit the log and AI-02 times, push, read rubric
Mình đã ghi 16 prompt của buổi quay vào `prompt_log.md`, từ **Prompt126** (03:10) đến **Prompt141** (04:46), đã commit và push (`b843c35`).

- **Nội dung:** mỗi mục có giờ gửi/nhận, prompt và output nguyên văn do script lấy từ transcript của phiên này. Mình chỉ điền thêm 3 trường Feature / step, Purpose, Used in; không còn ô `TODO` nào.
- **Đánh số:** tiếp nối sau Prompt125, khớp với các số đã dùng trong AI-02 #38–#51.
- **Lượt hiện tại** (`/logging-ai-prompts`, 04:47) chưa được ghi vì chưa xong. Muốn ghi lượt này thì chạy lại skill ở buổi sau.
- **Đã sửa giờ trong AI-02:** lúc viết các dòng #38–#51 mình chưa có giờ chính xác. Dòng #38 ghi sai "gửi 03:05, nhận 03:15", đúng là 03:10 / 03:12; các dòng khác chỉ có ngày, giờ đã thêm giờ gửi/nhận. Riêng dòng #50 giữ thêm giờ của subagent (04:33:22 → 04:37:33).

Không có prompt nào bị bỏ vì bạn dặn không ghi. Không cần chụp màn hình phiên làm việc: phần trích từ transcript đã là bằng chứng.

**Bạn cần làm:** đọc các mục Prompt126–Prompt141. Nếu sửa gì thì commit riêng, ví dụ `[forms] <điều bạn đã sửa trong log>`.
```

- **Used in:** `prompt_log.md`; giờ gửi / nhận của AI-02 #38–#51

---

## Prompt165 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 13:16 01/12/2026
- **Output received:** 13:16 01/12/2026 (UNFINISHED – run the skill again after this turn to complete)
- **Feature / step:** AI-02 review + self-assessment + submission
- **Purpose:** Ghi SV đồng ý các ô AI-02, tự đánh giá full điểm, agent làm các việc còn lại trước khi nộp
- **Prompt (verbatim):**

```text
- các mục cần tôi duyệt AI-02 tôi đã xem qua và đồng ý -> ghi vào file là tôi đồng ý
- self assessment đánh giá full điềm hết
- các phần còn lại bạn tự sửa
```

- **AI output (verbatim):**

```text
Bash Read submission and PDF memories, look at week04 PDF setup
Bash Check planned PDF export method
Bắt đầu bằng log các phiên chưa ghi (theo thứ tự thời gian), để các ô AI-02 có số Prompt đúng.
Bash Log unlogged prompts from other sessions and this one
```

- **Used in:** AI-02 cột duyệt của SV, README §4, AI-03, `demo/shot_list.md` §4, PLAN.md, dọn file, `git_log.txt`, `pdf/`, file zip

---

## Prompt166 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:21 30/11/2026
- **Output received:** 00:21 30/11/2026
- **Feature / step:** Recording plan
- **Purpose:** Chỉ quay khi đề bài bắt buộc vì máy thiếu tài nguyên; kiểm lại đề trước khi sửa plan
- **Prompt (verbatim):**

```text
hạn chế quay vì máy ko đủ tài nguyên -> chỉ quay khi đề bài bắt buộc quay
check lại đề bài 1 lần nữa, chưa sửa plan vội
```

- **AI output (verbatim):**

```text
Mình đã đọc lại toàn bộ đề, và chưa sửa file nào. Dưới đây là mọi chỗ đề nhắc đến video, kèm nguyên văn.

## Đề bắt buộc quay gì

| Chỗ trong đề | Nguyên văn | Có bắt buộc quay không |
| --- | --- | --- |
| §6 Task 1, "Record a demo video" | *"An unlisted YouTube video of at least 6 minutes total (you may split it into one clip per scenario), showing the tool and the resource monitor in the same frame, with your own Vietnamese narration."* | **Có**: 1 video (được chia mỗi kịch bản một clip), có JMeter + trình theo dõi tài nguyên cùng khung hình, tổng ≥ 6 phút, thuyết minh tiếng Việt bằng giọng bạn |
| §7 Agent Skill | *"Submit the skill together with a demonstration video (YouTube link) that shows, end to end, how you used the skill on a complete endpoint group."* | **Có**: 1 video dùng skill trọn một nhóm endpoint |
| §11 Anti-AI-Cheat | *"The demo video, which must show the tool and the resource monitor in the same frame with your own voice narration."* | Nhắc lại yêu cầu của video Task 1 |
| §14 Nộp bài | *"The unlisted YouTube demo video link."* | Chỉ là link |

## Những thứ đề KHÔNG yêu cầu quay

| Việc | Đề yêu cầu gì thay vì video |
| --- | --- |
| AI sinh plan, review và sửa plan | Ghi trong report: AI sai gì, vì sao (§6 Task 1) |
| Bằng chứng **mỗi lần chạy** | *"a screenshot of the tool together with the backend process's resource usage"*, tức là **ảnh chụp** |
| Reset khóa tài khoản | *"reset it between runs and **document** the steps"*, tức là ghi lại bằng chữ / ảnh |
| Báo cáo phần cứng | Ảnh `screenfetch` + bảng thông số (đã có) |
| Baseline, chạy thử, Soak | Không nhắc đến video |
| Task 2, Task 3 | Chỉ cần nằm trong report |
| `whoami && hostname`, mở HTML report trong video | Không bắt buộc. Hostname được kiểm qua báo cáo phần cứng |

## Kết luận: tối thiểu cần quay

1. **Lần chạy chính thức của Load, Stress, Spike**: JMeter CLI cạnh `htop`. Đây là 3 clip của video Task 1.
   - Đề không nói rõ video phải có đủ cả 3 kịch bản, nhưng câu *"one clip per scenario"* ngầm hiểu như vậy. Nên quay cả 3 cho an toàn.
   - Nên quay **đúng lần chạy chính thức** (lần chạy có `.jtl` và report được nộp). Nếu quay một lần chạy riêng cho video thì video không khớp với file nộp, mà đề §11 có kiểm "real, attributable execution evidence".
   - Độ dài đủ: riêng lần chạy Load đã gần 6 phút, nên chỉ cần quay các lần chạy là đủ ≥ 6 phút.
2. **Video skill**, quay cuối cùng.

Lời thuyết minh lồng sau khi quay vẫn đúng yêu cầu "own voice narration".

## Về chuyện máy yếu: cần bạn quyết định

1. **Quay làm số liệu nặng thêm.**
   - OBS chạy cùng lúc với JMeter và backend nên chiếm tài nguyên. Mình đã cấu hình encoder NVENC (chạy trên GPU) để đỡ CPU.
   - Nếu vẫn nặng, có thể hạ xuống **1080p, 30 FPS**. Chữ terminal vẫn đọc được nếu font đủ lớn.
2. **Baseline nên đo trong cùng điều kiện với lần chạy chính thức.**
   - Nếu lần chạy chính thức có OBS đang quay mà baseline thì không, so p95 sẽ hơi lệch (lúc có tải bị thiệt).
   - Lựa chọn:
     - (a) bật OBS quay trong lúc chạy baseline (chỉ vài giây), rồi bỏ đoạn đó đi;
     - (b) không bật, và ghi vào phần giới hạn của report.
   - **Đề xuất: (a)**, vì tốn rất ít mà số liệu so sánh được với nhau.

Khi bạn chốt, mình sẽ sửa `PLAN.md`, shot list và `CLAUDE.md` theo hướng: **chỉ quay 3 lần chạy chính thức và video skill**.
```

- **Used in:** PLAN.md, `CLAUDE.md` [QUAY], `demo/shot_list.md`

---

## Prompt167 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:22 30/11/2026
- **Output received:** 00:24 30/11/2026
- **Feature / step:** Recording plan
- **Purpose:** Chọn phương án (a): baseline vẫn bật OBS rồi bỏ đoạn quay; sửa plan và shot list
- **Prompt (verbatim):**

```text
ok chọn (a), sửa plan và shot list
```

- **AI output (verbatim):**

```text
Bash Find every recording reference in the plan and profile
Bash Show the full recording lines to rewrite
Bash Read the current shot list
Bash Rewrite the shot list to record only the official runs
Shot list đã sửa xong. Giờ mình sửa PLAN.md và đoạn về video trong CLAUDE.md cho khớp.
Bash Limit recording to the official runs in the plan and profile
Bash Note the change in the video audit row, commit and push
Mình đã sửa xong theo hướng **chỉ quay những gì đề bắt buộc**, chia 2 commit và đã push.

**PLAN.md**
- Nguyên tắc 5 giờ là "Chỉ quay khi đề bắt buộc". Chỉ quay **3 lần chạy chính thức** Load, Stress, Spike và **video skill**. Không quay sinh plan, review, sửa, chạy thử, Soak, Task 2–3.
- Bảng "Lịch quay video" mới:
  - với mỗi lần chạy chính thức: bật OBS ngay trước khi khởi động lại backend, quay lúc chạy CLI cạnh `htop`, chụp ảnh, mở report, rồi tắt;
  - riêng baseline: **có quay nhưng bỏ đoạn quay**, theo lựa chọn (a) của bạn.
- Dấu **[QUAY]** chỉ còn ở 3 bước chạy chính thức và video skill. Mình đã bỏ dấu này ở các bước "AI sinh plan Load" và "Review & sửa Load", bỏ cả việc "giới thiệu plan trong GUI" trước khi chạy.
- Phần chuẩn bị OBS có thêm: nếu máy nặng thì hạ output xuống **1920×1080**.

**Shot list** (`demo/shot_list.md`, file chỉ trên máy)
- Video 1 còn 9 cảnh, mỗi lần chạy 3 cảnh: khởi động lại backend (reset nếu có 403) → chạy CLI + `htop` → mở listener và report. Tổng dự kiến khoảng **7:20**.
- Phần giới thiệu W6 và 3 nhóm endpoint chuyển sang **lời thuyết minh lồng sau**, nói đè lên hình lúc đang chạy, nên không cần quay thêm cảnh nào.
- `whoami && hostname && date` ghi là **không bắt buộc**. Đề §11 kiểm hostname qua báo cáo phần cứng.
- Đoạn bạn đã quay lúc AI sinh plan Load ghi là không dùng.

**Khác:** `CLAUDE.md` cũng đã sửa cho khớp. Thay đổi này được ghi chú vào dòng AI-02 #8 (dòng về kế hoạch video), không thêm dòng mới.

Trong lúc đó, session kia đã commit xong bước sửa plan Load (858e851 `[Load][review]`). Cần thì mình review lại bản đó.
```

- **Used in:** PLAN.md, `demo/shot_list.md`

---

## Prompt168 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:44 30/11/2026
- **Output received:** 00:46 30/11/2026
- **Feature / step:** Load – run guide
- **Purpose:** Đồng ý hướng dẫn chạy baseline / chạy chính thức; hỏi bước tiếp theo là chạy tay plan Load
- **Prompt (verbatim):**

```text
đồng ý với các đề xuất của bạn
theo tôi hiểu bây giờ tôi sẽ bắt đầu chạy tay phần plan load đúng ko?
log lại 2 prompt trước
```

- **AI output (verbatim):**

```text
Bash Check whether the baseline has been run and recorded
Bash Preview the latest unlogged prompts
Bash Find what the other session found about the -f option
Bash Find skill references in the profile, README and plan
Bash Update the skill phase, drop -f from the run guide and add the screenshot list
Bash Update skill lists and shot list, commit in steps and push
Giờ mình log 2 prompt trước đó: "có hướng dẫn chạy cụ thể…" và "chưa chạy load thực sự…".
Bash Log only the two previous prompts, commit and push
Mình đã cập nhật PLAN.md theo các đề xuất bạn đồng ý, log 2 prompt trước đó, và push hết.

**Đã sửa:**
- **PLAN.md Giai đoạn 6:**
  - Task 1 làm bằng prompt, cả 3 plan chạy trọn W6.
  - Viết **2 skill** (`performance-testing`, `analyzing-performance-results`) **sau** khi xong Task 1–3.
  - Video skill dùng **nhóm read-heavy của W6**, kết quả để riêng ở `results/skill-demo/`.
  - `README.md`, `skills/README.md` và shot list cũng sửa theo.
- **PLAN.md §1.5 "Ảnh cần chụp":** danh sách đầy đủ, ghi rõ ảnh nào đề bắt buộc, ảnh nào nên có.
- **Sửa gấp lệnh chạy:** khi chạy baseline, session kia phát hiện `-f` **làm plan này dừng ngay từ đầu**. Nguyên nhân là listener Summary Report trong plan để trống tên file. Mình đã bỏ `-f` khỏi hướng dẫn:
  - Lần chạy đầu: chưa có `.jtl` cũ nên không cần `-f`. Lệnh mới có một dòng `ls` để kiểm trước.
  - Nếu phải chạy lại: **chuyển** kết quả cũ sang `scratch/` (không xóa), rồi ghi lý do chạy lại. Đây là đề xuất của mình, `load.md` §4.2 dòng 7 vẫn đang chờ bạn chốt.
- **Log:** Prompt026 (00:34 → 00:36) và Prompt027 (00:41 → 00:42) ngày 30/11/2026.
- Mình ghi nhầm scope `[docs]` cho commit d582a85. Theo quy ước nhóm thì phải là `[report]`; commit đã push nên mình để nguyên.

## Bây giờ bạn chạy tay plan Load, đúng không?

**Đúng**, nhưng trước đó còn một việc:

- **Chạy lại baseline một lần.** Session kia chạy baseline lúc **00:32**, trước khi bạn chọn phương án (a), nên lần đó chưa cùng điều kiện tài nguyên với lần chạy chính thức. Chạy lại chỉ mất khoảng 5 giây, theo PLAN.md §1.2. Kết quả lần trước (p95 3–7 ms, 0 lỗi) dùng để so sánh.

Thứ tự theo [PLAN.md §1](week05/PLAN.md):

1. **§1.1:** khởi động backend mới, ghi lại PID, mở `htop -p <PID>`.
2. **§1.2:** chạy baseline 100 vòng, lấy `p95_base` từ `scratch/baseline_load_report/index.html` cập nhật vào `load.md` §3. Sau đó **khởi động lại backend**, vì baseline đã đổi mật khẩu các tài khoản.
3. **§1.3:** chạy chính thức Load, khoảng 6 phút. Trong lúc chạy, chụp ảnh JMeter + `htop` (§1.5).
4. **§1.4:**
   - xem dòng `summary =` (Load cần `Err: 0`);
   - đếm số login bị 403;
   - mở HTML report và nạp `.jtl` vào Summary Report, chụp các ảnh nên có;
   - dừng backend theo PID.
5. Điền `load.md` §5, commit `[Load][run]`, push.

Nếu `.jtl` có 403, hoặc có lỗi, thì làm theo §1.6 và báo mình xem trước khi sang Stress.
```

- **Used in:** PLAN.md §1 (commit 8a29991), AI-02 dòng hướng dẫn chạy

---

## Prompt169 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 00:58 30/11/2026
- **Output received:** 00:58 30/11/2026
- **Feature / step:** Plan – skill timing
- **Purpose:** Chọn phương án (b), sửa plan
- **Prompt (verbatim):**

```text
chọn (b), sửa plan
```

- **AI output (verbatim):**

```text
Bash Set the skill video to generate three plans and run Load, then commit
Mình đã sửa theo phương án (b), chia 2 commit và đã push.

- **PLAN.md, bước "Video skill":** skill **sinh cả 3 plan** Load / Stress / Spike cho nhóm read-heavy của W6 (tìm kiếm + chi tiết sản phẩm), nhưng **chỉ chạy Load**. Sau đó phân tích `.jtl` bằng `analyzing-performance-results`. Kết quả vẫn để riêng ở `results/skill-demo/` và `reports/skill-demo/`.
- **Shot list:** cảnh 4.3 ghi rõ là sinh 3 plan rồi chỉ chạy Load, thời lượng tăng từ 3:00 lên 3:30.
- **AI-02:** ghi chú lựa chọn này vào dòng #8 (dòng về video), không thêm dòng mới.

Bước tiếp theo vẫn như cũ: chạy lại baseline Load, rồi chạy chính thức Load theo PLAN.md §1.
```

- **Used in:** PLAN.md Giai đoạn 6, `README.md`, `skills/README.md`

---

## Prompt170 – Claude Code (claude-opus-5-5)

- **Prompt sent:** 01:06 30/11/2026
- **Output received:** 01:07 30/11/2026
- **Feature / step:** Plan – skill timing
- **Purpose:** Xác nhận cách hiểu: chạy Load, viết skill sinh plan rồi dùng cho Stress / Spike
- **Prompt (verbatim):**

```text
tức là các phần plan phải thống nhất với nhau về quy trình, ý là về mặt nội dung chứ ko nói cách sinh plan đúng ko
theo cách hiểu của tôi: bây giờ tôi sẽ chạy load sau đó viết skill sinh plan và dùng skill viết plan cho stress và spike cho các nhóm endpoint luôn -> khi nãy tôi hỏi là tự prompt cho nhóm endpoint đầu tiên sau dó viết skill và dùng thì bạn nói sai
```

- **AI output (verbatim):**

```text
Bash Show the plan phases from Load to the skills
Mình hiểu đúng ý bạn rồi. Giờ mình sửa PLAN.md: viết skill `performance-testing` ngay sau Load để dùng cho Stress / Spike / Soak, và viết skill phân tích trước Task 2.
Bash Move the skill writing earlier in the plan, commit in steps and push
Bạn hiểu **đúng**: quy định nói về **nội dung**. Ba plan phải chạy cùng một workflow W6, cùng các bước và cùng 3 nhóm endpoint. Đề không quy định plan được sinh ra bằng prompt tay hay bằng skill.

**Hai cách bạn hỏi khác nhau ở chỗ chia theo cái gì:**

| | Cách bạn hỏi lúc trước | Cách bạn vừa nói |
| --- | --- | --- |
| Chia theo | **Nhóm endpoint**: Load / Stress / Spike cho *nhóm thứ nhất* bằng prompt, *hai nhóm sau* làm sau bằng skill | **Kịch bản**: *Load* bằng prompt, *Stress và Spike* bằng skill |
| Nội dung của mỗi plan | Plan lúc đầu chỉ có 1 nhóm, thiếu read-heavy và transactional | Plan nào cũng **trọn W6**, đủ 3 nhóm |
| Đúng §6 không | Không, vì nội dung plan thiếu nhóm (và video quay lúc đó sẽ không khớp với plan nộp) | **Đúng** |

Lúc trước mình nói "không được" là vì cách đó chia **theo nhóm endpoint**, chứ không phải vì dùng skill. Nếu lúc đó ý bạn vốn là chia **theo kịch bản** thì mình đã hiểu sai câu hỏi.

**Đã sửa PLAN.md theo cách bạn vừa nói** (chia 3 commit, đã push):
- **Ngay sau lần chạy chính thức Load:** thêm bước *Viết skill `performance-testing`*, kèm quy tắc giữ thống nhất: kịch bản mới **bắt đầu từ plan Load đã review**, chỉ đổi thread group, `think_scale`, thời lượng, listener. Bảng review so sánh sampler / assertion với plan Load, kết quả phải giống hệt.
- **Stress, Spike, Soak:** sinh plan **bằng skill** đó, vẫn review và có bảng "AI sai gì" cho từng plan.
- **Đầu Task 2:** thêm bước *Viết skill `analyzing-performance-results`*, rồi làm Task 2 bằng skill này.
- **Giai đoạn 6:** còn *hoàn thiện 2 skill* và quay **video skill** trên nhóm read-heavy của W6, như đã chốt.
- `README.md`, `skills/README.md` và dòng AI-02 #1 cũng đã cập nhật.

Bước tiếp theo của bạn: chạy lại baseline, rồi chạy chính thức Load theo PLAN.md §1.
```

- **Used in:** PLAN.md, AI-02 dòng thứ tự viết skill

---
