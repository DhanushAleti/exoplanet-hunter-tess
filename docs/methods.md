## 7. Sample survey results

The batch script `src/batch_search.py` was run on a list of ~20 bright stars and
known planet hosts (stored in `data/targets.txt`). For each target, the pipeline
either logged a candidate transit signal (`note = ok`) or recorded `no_data` if
no suitable TESS light curves were available.

In the current `results/candidates.csv`, several systems show strong repeating
signals with small transit depths and high BLS power scores, including:

- Pi Mensae (HD 39091 / TIC 261136679): stable period and depth across multiple runs.
- HD 63433 (TIC 130181866): shallow but coherent transit-like dip.
- AU Mic (TIC 441420236): deeper transit depth and high BLS power.

Other targets, such as specific labeled planets where TESS has limited or no
coverage, appear with `note = no_data`, which is expected behavior for the
pipeline. Overall, the survey demonstrates that the code can be applied in a
systematic way to a set of stars, producing a structured catalog that separates
“good-signal” cases from “no data” or “null” results.