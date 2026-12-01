# Exoplanet Hunter: a TESS transit search, checked against known planets

A laptop-sized transit search over public NASA TESS light curves. It pulls light curves from the
MAST archive with [Lightkurve](https://docs.lightkurve.org/), searches for repeating box-shaped dips
with a Box Least Squares (BLS) periodogram, and logs each signal to a CSV catalog.

**What the check shows:** on 9 stars with known transiting planets, the search finds the published
period for 5 and half the period for 1, and misses 3. On 7 stars with no known transiting planet it
still logs a signal for every one, 6 of them between 12.6 and 14.8 days, close to TESS's own
13.7-day orbit. BLS power alone doesn't separate planets from that systematic. Details below.

![The Streamlit app running the search on Pi Mensae](images/streamlit_pi_mensae.png)

## How it works

`src/hunt.py` takes a star name (for example `"HD 189733"`) and:

1. Searches TESS SPOC 2-minute light curves, falling back to QLP if there are none.
2. Downloads and stitches the first three sectors, then removes NaNs.
3. Flattens the light curve (window 401) and clips upward outliers above 4σ.
4. Runs BLS over periods from 0.5 to 15 days.
5. Appends `star, tic_id, period_days, depth, power, note` to `results/candidates.csv`
   (`note` is `ok` when data existed, `no_data` otherwise).

`src/batch_search.py` runs the same search over every star in `data/targets.txt`, and `app.py` is a
Streamlit front end that shows the numbers and a folded transit plot.

## Checking it against known planets

Published periods are from the NASA Exoplanet Archive (Planetary Systems table, default parameter
sets), queried 1 Dec 2026. A period counts as a match when it is within 0.1% of a published
transiting planet's period or a simple multiple of it.

| Host | Period found (d) | Published transiting planet (d) | Outcome |
| --- | --: | --- | --- |
| HD 189733 | 2.2183 | b: 2.2186 | recovered |
| HD 209458 | 3.5249 | b: 3.5247 | recovered |
| HD 149026 | 2.8759 | b: 2.8759 | recovered |
| HD 63433 | 7.1080 | b: 7.1079 | recovered |
| HD 219134 | 6.7650 | c: 6.7646 (b at 3.0929 not found) | recovered (c) |
| HD 17156 | 10.6085 | b: 21.2164, outside the 15-day search range | half-period alias |
| Pi Mensae | 13.7167 | c: 6.2678 | missed |
| AU Mic | 14.4627 | b: 8.4634 | missed |
| HD 80606 | 14.0988 | b: 111.4368, outside the search range | missed |

Seven hosts in `data/targets.txt` have no known transiting planet in the archive (HD 10180,
HD 20794, HD 28185, HD 40307, HD 69830, HD 179949, HD 73256). All seven were logged as `ok`, at
6.31, 13.35, 13.37, 13.37, 13.15, 12.59 and 14.76 days. TESS orbits Earth every 13.7 days, and
data gaps and scattered light at that period produce box-like features that BLS picks up.

**What this means for the catalog:** an `ok` row means "data existed and BLS returned a peak",
not "candidate planet". The misses on Pi Mensae and AU Mic land in the same 13–15-day band.

## Next steps

- Mask or down-weight periods near 13.7 days and its harmonics before ranking.
- Add vetting as functions (odd/even depth, secondary eclipse) and a signal-to-noise cut.
- Turn the table above into a test, so every change is scored against the same known planets.

## Run it

```bash
python3 -m venv venv
source venv/bin/activate
pip install lightkurve numpy streamlit

python src/hunt.py "HD 189733"     # one star; appends to results/candidates.csv
python src/batch_search.py         # every star in data/targets.txt
streamlit run app.py               # web front end
```

More detail on the method is in [`docs/methods.md`](docs/methods.md).
