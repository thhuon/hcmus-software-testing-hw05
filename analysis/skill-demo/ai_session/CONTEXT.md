# Context of the run (facts only)

- **System under test:** the backend API of a small web shop (Node.js + Express, SQLite), code in `backend/`. It runs on `http://localhost:3000`, on the same laptop as the load generator (Apache JMeter 5.6.3). Hardware: `hardware_spec.txt`.
- **Endpoint group tested:** read-only product endpoints, no login:
  - `01 Search products` = `GET /api/products?search=<keyword>`
  - `02 Product detail` = `GET /api/products/<id>` (the id taken from the search response)
- **One iteration of a virtual user:** pause, `01`, pause, `02`. Pauses (uniform random): 2–8 s before `01`, 1.5–6 s before `02`. A failed step ends the iteration. Keywords and expected products: `data/search.csv`, read in order by all threads together.
- **Test plan:** `test-plans/23120046_ReadHeavy_Load_20261201.jmx` (all settings are in it).
- **Load profile of this run:** 50 threads, ramp-up 50 s, total duration 350 s (ramp-up included), loops until the duration ends. Connect timeout 5 s, response timeout 30 s.
- **Run:** 1 December 2026, about 04:05:58 to 04:11:46 local time (UTC+7), command `jmeter -n -t … -l results/23120046_ReadHeavy_Load_20261201.jtl -e -o … -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1`. The backend was restarted just before the run.
- **Raw results:** `results/23120046_ReadHeavy_Load_20261201.jtl` (JMeter CSV, one row per request, header in the first line). No setUp rows: every row is one of the two labels above.
- **Backend resources:** `resources/resources.csv`, one row per second from `pidstat` for the backend process: `timestamp,pid,cpu_percent,rss_kb,vsz_kb,mem_percent` (CPU in % of one core). The logger started a few seconds before the run and stopped a few seconds after it.
- **Scenario:** a Load test (expected user load).
