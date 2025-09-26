#!/usr/bin/env python3
"""
Triple-loop experimental analysis for time complexity.
Run:
    python experiment_triple_loop.py --max-n 1800 --trials 3
Outputs:
    - CSV file with results
    - PNG plots
"""
import time, math, statistics, argparse
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def triple_loop_sum(n: int) -> int:
    Sum = 0
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            j2 = j * j
            if j2 > n:
                break
            for k in range(j2, n + 1):
                Sum += 1  # mimics Sum += a[i]*b[j]*c[k]
    return Sum

def theoretical_ops(n: int) -> int:
    m = int(math.isqrt(n))
    total = 0
    for j in range(1, m + 1):
        total += j * (n - j*j + 1)
    return total

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-n", type=int, default=1800, help="Maximum n to test.")
    ap.add_argument("--step", type=int, default=200, help="Step size for n values.")
    ap.add_argument("--trials", type=int, default=3, help="Trials per n for timing.")
    ap.add_argument("--out-prefix", type=str, default="triple_loop", help="Output filename prefix.")
    args = ap.parse_args()

    n_values = list(range(100, args.max_n + 1, args.step))
    rows = []
    for n in n_values:
        times = []
        for _ in range(args.trials):
            t0 = time.perf_counter()
            ops = triple_loop_sum(n)
            t1 = time.perf_counter()
            times.append(t1 - t0)
        t_avg = statistics.mean(times)
        t_std = statistics.pstdev(times)
        theo = theoretical_ops(n)
        rows.append({"n": n, "ops_measured": ops, "time_seconds_avg": t_avg, "time_seconds_std": t_std, "theoretical_ops": theo})

    df = pd.DataFrame(rows)
    df["n_squared"] = df["n"] ** 2

    x = df["n_squared"].to_numpy(dtype=float)
    y = df["time_seconds_avg"].to_numpy(dtype=float)
    c_fit = float((x @ y) / (x @ x))
    df["c_n_squared"] = c_fit * df["n_squared"]

    x2 = df["theoretical_ops"].to_numpy(dtype=float)
    d_fit = float((x2 @ y) / (x2 @ x2)) if (x2 @ x2) != 0 else 0.0
    df["d_theoretical_ops"] = d_fit * df["theoretical_ops"]

    csv_path = f"{args.out_prefix}_results.csv"
    df.to_csv(csv_path, index=False)

    # Plot 1: Time vs Scaled n^2 (linear)
    plt.figure()
    plt.plot(df["n"], df["time_seconds_avg"], marker="o", label="Experimental time")
    plt.plot(df["n"], df["c_n_squared"], marker="x", label="Scaled n^2 (fit)")
    plt.xlabel("n"); plt.ylabel("Time (seconds)")
    plt.title("Experimental Time vs Scaled n^2")
    plt.legend()
    plt.savefig(f"{args.out_prefix}_plot_linear.png", bbox_inches="tight", dpi=180)
    plt.close()

    # Plot 2: Time vs Scaled theoretical ops (log-log)
    plt.figure()
    plt.loglog(df["n"], df["time_seconds_avg"], marker="o", label="Experimental time")
    plt.loglog(df["n"], df["d_theoretical_ops"], marker="x", label="Scaled theoretical ops (fit)")
    plt.xlabel("n (log scale)"); plt.ylabel("Time (seconds, log scale)")
    plt.title("Log-Log: Time vs Theoretical Ops")
    plt.legend()
    plt.savefig(f"{args.out_prefix}_plot_loglog.png", bbox_inches="tight", dpi=180)
    plt.close()

    print(f"Wrote {csv_path}, plots, and fitted constants c={c_fit:.6g}, d={d_fit:.6g}")

if __name__ == "__main__":
    main()
