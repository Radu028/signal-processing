from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from serie import genereaza_serie

out_dir = Path(__file__).parent / "figs"
out_dir.mkdir(exist_ok=True)

# a)
N = 1000
t, y, trend, sezon, zgomot = genereaza_serie(N)

fig, axs = plt.subplots(4, figsize=(8, 8), sharex=True)
for ax, values, label in zip(
    axs, [y, trend, sezon, zgomot], ["Serie", "Trend", "Sezon", "Zgomot"]
):
    ax.plot(t, values)
    ax.set_ylabel(label)
axs[-1].set_xlabel("Timp")
fig.tight_layout()
fig.savefig(out_dir / "1a.pdf")

# b)
yc = y - y.mean()
r = np.correlate(yc, yc, mode="full")[N - 1 :]
r = r / r[0]

fig, ax = plt.subplots()
ax.plot(r)
ax.set_xlabel("Decalaj in esantioane")
ax.set_ylabel("Autocorelatie")
fig.tight_layout()
fig.savefig(out_dir / "1b.pdf")


def fit_ar(series, p, m):
    end = len(series)
    rows = np.arange(end - m, end)
    Y = series[rows[:, None] - np.arange(1, p + 1)]
    target = series[rows]
    return np.linalg.solve(Y.T @ Y + 1e-8 * np.eye(p), Y.T @ target)


# c)
p = 20
m = 500
split = 800
x_star = fit_ar(y[:split], p, m)

y_pred = np.array([x_star @ y[i - 1 : i - p - 1 : -1] for i in range(split, N)])

fig, ax = plt.subplots()
ax.plot(t, y, label="Serie")
ax.plot(t[split:], y_pred, label=f"AR cu p={p}, m={m}")
ax.set_xlabel("Timp")
ax.legend()
fig.tight_layout()
fig.savefig(out_dir / "1c.pdf")

# d)
ps = [2, 5, 10, 15, 20, 30, 50]
ms = [50, 100, 200, 300, 500, 700]
test_start = 950

best_mse = np.inf
best_pm = None
for p_val in ps:
    for m_val in ms:
        preds = []
        for idx in range(test_start, N):
            w = fit_ar(y[:idx], p_val, m_val)
            preds.append(w @ y[idx - 1 : idx - p_val - 1 : -1])
        mse = np.mean((y[test_start:] - np.array(preds)) ** 2)
        if mse < best_mse:
            best_mse = mse
            best_pm = (p_val, m_val)
            best_preds = preds

print(f"best p={best_pm[0]}, m={best_pm[1]}, MSE={best_mse:.4f}")

fig, ax = plt.subplots()
ax.plot(t[test_start:], y[test_start:], label="Serie")
ax.plot(t[test_start:], best_preds, label=f"AR cu p={best_pm[0]}, m={best_pm[1]}")
ax.set_xlabel("Timp")
ax.legend()
fig.tight_layout()
fig.savefig(out_dir / "1d.pdf")

plt.show()
