import argparse, numpy as np, matplotlib.pyplot as plt
import lightkurve as lk
from astropy.timeseries import BoxLeastSquares
from pathlib import Path

def analyze(target="Kepler-10", mission="Kepler"):
    search = lk.search_lightcurve(target, mission=mission)
    if len(search) == 0:
        print("No data found."); return
    lc = search.download().remove_nans()
    Path("figures").mkdir(exist_ok=True)
    lc.plot(title=f"{target} Light Curve ({mission})")
    plt.savefig(f"figures/{target}_lightcurve.png"); plt.close()

    time, flux = lc.time.value, lc.flux.value
    bls = BoxLeastSquares(time, flux)
    periods = np.linspace(0.5, 10, 1000)
    power = bls.power(periods, 0.1)
    best = power.period[np.argmax(power.power)]
    print("Best period:", best)
    plt.plot(power.period, power.power)
    plt.xlabel("Period (days)"); plt.ylabel("BLS Power")
    plt.title("Transit Periodogram")
    plt.savefig(f"figures/{target}_periodogram.png")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", type=str, default="TOI-700")
    parser.add_argument("--mission", type=str, default="Kepler")
    args = parser.parse_args()
    analyze(args.target, args.mission)
