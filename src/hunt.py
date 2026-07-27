import lightkurve as lk
import numpy as np


def hunt(star: str, min_period: float = 0.5, max_period: float = 15.0):
    """Run a simple transit search for a given star using TESS light curves."""

    # 1. Search SPOC 2-minute cadence data
    search = lk.search_lightcurve(star, author="SPOC", exptime=120)
    if len(search) == 0:
        # 2. Fall back to QLP if SPOC data not available
        search = lk.search_lightcurve(star, author="QLP")
    if len(search) == 0:
        print(f"No TESS data for {star}, try another star.")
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

    # 6. Print summary
    tic_id = lc.meta.get("TICID", "unknown")
    print(f"Star: {star} | TIC: {tic_id}")
    print(f"Best period: {period:.4f} days")
    print(f"Depth: {depth:.5f} ({depth * 100:.3f} percent)")
    print(f"Power score: {power:.4f}")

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


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python src/hunt.py \"STAR NAME\"")
        sys.exit(1)

    star_name = " ".join(sys.argv[1:])
    result = hunt(star_name)

    if result is None:
        sys.exit(0)