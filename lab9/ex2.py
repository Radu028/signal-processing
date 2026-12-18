import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import least_squares

from ex1 import out_dir, t, test_start, y

L = round(1 / (0.5 * (t[1] - t[0])))


def predictii(x, alpha, beta=None, gamma=0):
    s = x[0]
    b = 0 if beta is None else x[1] - x[0]
    c = np.zeros(L)
    pred = np.empty(len(x))
    pred[0] = s

    for i in range(1, len(x)):
        k = i % L
        pred[i] = s + b + c[k]
        s_vechi = s
        s = alpha * (x[i] - c[k]) + (1 - alpha) * (s + b)
        c[k] = gamma * (x[i] - s - b) + (1 - gamma) * c[k]
        if beta is not None:
            b = beta * (s - s_vechi) + (1 - beta) * b
    return pred


def erori(params):
    x = y[:test_start]
    return predictii(x, *params)[2:] - x[2:]


nume = ["Simpla", "Dubla", "Tripla"]
fix = [[0.3], [0.3, 0.1], [0.3, 0.1, 0.2]]

fig, axs = plt.subplots(3, figsize=(9, 8), sharex=True)
for i, ax in enumerate(axs):
    opt = least_squares(erori, fix[i], bounds=(0, 1)).x
    ax.set_ylabel(nume[i])
    ax.plot(t[test_start:], y[test_start:], color="0.65", label="Serie")

    for label, params in [("Fix", fix[i]), ("Optimizat", opt)]:
        pred = predictii(y, *params)[test_start:]
        mse = np.mean((y[test_start:] - pred) ** 2)
        print(nume[i], label, np.round(params, 4), f"MSE={mse:.4f}")
        ax.plot(t[test_start:], pred, label=label)

axs[0].legend()
axs[-1].set_xlabel("Timp")
fig.tight_layout()
fig.savefig(out_dir / "2.pdf")
plt.show()
