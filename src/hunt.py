import os
import csv
import lightkurve as lk
import numpy as np


RESULTS_PATH = os.path.join(os.path.dirname(__file__), "..", "results", "candidates.csv")


def hunt(star: str, min_period: float = 0.5, max_period: float = 15.0):
    """Run a simple transit search for a given star using TESS light curves and log results."""

    # 1. Search SPOC 2-minute cadence data
    search = lk.search_lightcurve(star, author="SPOC", exptime=120)
    if len(search) == 0:
        # 2. Fall back to QLP if SPOC data not available
        search = lk.search_lightcurve(star, author="QLP")
    if len(search) == 0:
        print(f"No TESS data for {star}, try another star.")
        log_row(star, tic_id="none", period=None, depth=None, power=None, note="no_data")
        return None

    # 3. Download and stitch first three sectors
    lc = search[0:3].download_all().stitch().remove_nans()

    # 4. Flatten and remove upward outliers
    flat = lc.flatten(window_length=401)
    flat = flat.remove_outliers(sigma_upper=4, sigma_lower=np.inf)

    # 5. Box Least Squares periodogram
    grid = np.linspace(min_period, max_period, 20000)
    bls = flat.to_periodogram(method="bls", period=grid, frequency_factor=500)

    period = bls.period_at_max_power
    t0 = bls.transit_time_at_max_power
    depth = bls.depth_at_max_power
    power = bls.max_power

    tic_id = lc.meta.get("TICID", "unknown")

    # 6. Print summary
    print(f"Star: {star} | TIC: {tic_id}")
    print(f"Best period: {period:.4f} days")
    print(f"Depth: {depth:.5f} ({depth * 100:.3f} percent)")
    print(f"Power score: {power:.4f}")

    # 7. Log result to CSV
    log_row(
        star=star,
        tic_id=str(tic_id),
        period=float(period),
        depth=float(depth),
        power=float(power),
        note="ok",
    )

    return {
        "star": star,
        "tic_id": tic_id,
        "period": period,
        "t0": t0,
        "depth": depth,
        "power": power,
        "search": search,
        "lightcurve": lc,
        "flat": flat,
        "bls": bls,
    }


def log_row(star: str, tic_id: str, period, depth, power, note: str):
    """Append one row to results/candidates.csv, creating header if needed."""

    os.makedirs(os.path.join(os.path.dirname(__file__), "..", "results"), exist_ok=True)

    file_exists = os.path.isfile(RESULTS_PATH)

    with open(RESULTS_PATH, mode="a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["star", "tic_id", "period_days", "depth", "power", "note"])
        writer.writerow([star, tic_id, period, depth, power, note])


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python src/hunt.py \"STAR NAME\"")
        sys.exit(1)

    star_name = " ".join(sys.argv[1:])
    hunt(star_name)