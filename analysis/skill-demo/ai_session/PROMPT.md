Work only with the files in this folder (read `CONTEXT.md` first). Do not open any file outside it.

Analyse the raw results of the Load run (`results/*.jtl`, `resources/resources.csv`) and write the analysis to `output/ai_analysis.md` in English. You may write and run your own scripts (put them in `output/`).

1. Per label (`01 Search products`, `02 Product detail`) and in total: p95 response time, error rate and throughput. Say how you computed each one (which rows, which time span, which percentile method).
2. The bottlenecks you see and the evidence for each one in the data.
3. The thresholds you would set for this endpoint group (p95, error rate, throughput) and why.
4. Optimisations you would propose for the backend, each with its evidence in the code (`backend/`) or in the results.

Give every number with its unit.
