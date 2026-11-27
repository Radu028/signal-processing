from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

out_dir = Path(__file__).parent / "figs"
out_dir.mkdir(exist_ok=True)


def dreptunghi(N):
    return np.ones(N)


def hanning(N):
    n = np.arange(N)
    return 0.5 * (1 - np.cos(2 * np.pi * n / N))


fs = 2000
f = 100
Nw = 200
n = np.arange(Nw)
t = n / fs
x = np.sin(2 * np.pi * f * t)

fig, axs = plt.subplots(2)
axs[0].plot(t, x * dreptunghi(Nw))
axs[1].plot(t, x * hanning(Nw))
fig.savefig(out_dir / "5.pdf")

plt.show()
