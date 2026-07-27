## 6. Candidate catalog

The script `src/hunt.py` logs every run to `results/candidates.csv` with the fields:

- `star`: target name used with Lightkurve.
- `tic_id`: TESS Input Catalog identifier from the light-curve metadata.
- `period_days`: best-fit orbital period from the BLS search.
- `depth`: fractional transit depth (dimensionless), where 0.001 corresponds to a 0.1% dip.
- `power`: BLS power score for the strongest repeating schedule.
- `note`: status flag (e.g., `ok`, `no_data`).

A sample of the current catalog includes:

- Pi Mensae (TIC 261136679), period ≈ 13.7 days, depth ≈ 0.00094, high BLS power.
- HD 63433 (TIC 130181866), period ≈ 7.11 days, very shallow depth and moderate power.
- AU Mic (TIC 441420236), period ≈ 14.46 days, deeper 0.0027 transit depth and high power.

This table acts as a starting point for a methods-style project: selecting stars,
running a standardized search, and evaluating which targets justify deeper vetting
using the notebook’s visual checks and external catalogs (ExoFOP-TESS, NASA Exoplanet Archive).