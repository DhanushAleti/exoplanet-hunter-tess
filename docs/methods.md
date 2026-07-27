## Project overview

This project implements a laptop-only pipeline for hunting transiting exoplanets in
NASA TESS data. Using the Lightkurve Python library, it pulls light curves directly
from the MAST archive, flattens and cleans the data, and then applies a Box Least
Squares (BLS) periodogram to search for repeating box-shaped dips in stellar
brightness.

The pipeline is validated by re-discovering the known planet Pi Mensae c, using
its TESS light curve to recover a strong, repeating transit signal and a radius
estimate that matches published values within a few percent. The same logic is
then exposed as a command-line script (`src/hunt.py`) and a batch runner
(`src/batch_search.py`) which scan multiple target stars and log results to
`results/candidates.csv`, including TIC ID, orbital period, transit depth, and
BLS power score.

Because it operates directly on public space telescope data and produces a
structured catalog of candidate signals, this project is suitable as a methods-
style research piece for coursework, science fairs, or as part of a portfolio
demonstrating capability in scientific data processing and astrophysical signal
analysis.