# Triple Nested Loop — Asymptotic Analysis

**Goal:** Empirically and theoretically analyze the runtime of the program:

```text
for (int i = 1 to n) {
  for (int j = i to n) {
    for (int k = j*j to n) {
      Sum += a[i]*b[j]*c[k];
    }
  }
}
```

## Theory (no computer)
For fixed `j`, inner iterations = `max(0, n - j^2 + 1)`.
For each such `j`, there are `j` values of `i` in `1..j`. Therefore,
```
T(n) = sum_{j=1}^{floor(sqrt(n))} j * (n - j^2 + 1) = Θ(n^2).
```

## Repo Contents
- `experiment_triple_loop.py` — run experiments, write CSV, and generate plots.
- `test_triple_loop.py` — correctness test: measured count vs closed-form count.
- `triple_loop_results.csv` — (generated) experimental results.
- `triple_loop_plot_linear.png`, `triple_loop_plot_loglog.png` — (generated) plots.

## How to Run
```bash
python experiment_triple_loop.py --max-n 1800 --step 200 --trials 3 --out-prefix triple_loop
```
