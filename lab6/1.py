from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

out_dir = Path(__file__).parent / "figs"
out_dir.mkdir(exist_ok=True)

B = 1
t = np.linspace(-3, 3, 1000)
x = np.sinc(B * t) ** 2

fig, axs = plt.subplots(2, 2)
for ax, fs in zip(axs.flat, [1, 1.5, 2, 4]):
    Ts = 1 / fs
    k = int(3 / Ts)
    n = np.arange(-k, k + 1)
    xn = np.sinc(B * n * Ts) ** 2
    x_hat = np.sinc((t[:, None] - n * Ts) / Ts) @ xn

    ax.plot(t, x)
    ax.plot(t, x_hat, "--")
    ax.plot(n * Ts, xn, "o")
fig.savefig(out_dir / "1.pdf")

plt.show()
