# Prompt log: AI analysis session

This file holds the first two prompts of the analysis session and the AI's final answer to each one, verbatim. Tool calls and the short progress notes written between them are not included.

---

## Prompt 1

````markdown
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
````

## Output 1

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

---

## Prompt 2

```text
lưu kết quả này vào 1 file md
```

## Output 2

Kết quả này đã có sẵn trong file Markdown [output/ai_analysis.md](output/ai_analysis.md), nên tôi không tạo file mới. File dài 382 dòng (38 KB) và giống hệt nguyên văn tài liệu ở câu trả lời trước, kể cả các chỉnh sửa cuối cùng.

Các script đã dùng để tính số liệu cũng nằm trong `output/`:
- `analyze.py`: script chính, toàn bộ đầu ra của nó được lưu ở `analysis_results.txt`.
- `regime.py`, `regime_detail.py`, `overlap_check.py`, `resources_detail.py`, `final_checks.py`, `overview.py`: các phân tích bổ sung.

Nếu bạn muốn một bản thứ hai ở chỗ khác hoặc tên khác, ví dụ ở thư mục gốc, hãy cho tôi biết đường dẫn.
