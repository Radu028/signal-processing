import matplotlib.pyplot as plt
import numpy as np
from statsmodels.tsa.arima.model import ARIMA

from ex1 import medie_si_erori, out_dir, t, test_start, y

train_end = 800
best_mse = np.inf

for q in range(1, 21):
    medie, eps = medie_si_erori(q)
    for p in range(1, 21):
        model = ARIMA(
            eps[q:train_end],
            order=(p, 0, q),
            trend="n",
            enforce_stationarity=False,
            enforce_invertibility=False,
        )
        fit = model.fit(
            method="hannan_rissanen", method_kwargs={"unbiased": False}, cov_type="none"
        )

        if np.any(np.abs(fit.arroots) <= 1) or np.any(np.abs(fit.maroots) <= 1):
            continue

        validare = fit.extend(eps[train_end:test_start])
        pred = medie[train_end:test_start] + validare.fittedvalues
        mse = np.mean((y[train_end:test_start] - pred) ** 2)
        if mse < best_mse:
            best_mse = mse
            best_p, best_q = p, q
            best_model = validare

print(f"ARMA: p={best_p}, q={best_q}, MSE validare={best_mse:.4f}")

medie, eps = medie_si_erori(best_q)
test = best_model.extend(eps[test_start:])
pred = medie[test_start:] + test.fittedvalues
mse = np.mean((y[test_start:] - pred) ** 2)
print(f"MSE test={mse:.4f}")

fig, ax = plt.subplots()
ax.plot(t[test_start:], y[test_start:], label="Serie")
ax.plot(t[test_start:], pred, label=f"ARMA cu p={best_p}, q={best_q}")
ax.set_xlabel("Timp")
ax.legend()
fig.tight_layout()
fig.savefig(out_dir / "4.pdf")
plt.show()
