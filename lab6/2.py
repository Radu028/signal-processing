from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

out_dir = Path(__file__).parent / "figs"
out_dir.mkdir(exist_ok=True)

N = 100
x = np.random.rand(N)

fig, axs = plt.subplots(4)
axs[0].plot(x)
for ax in axs[1:]:
    x = np.convolve(x, x)
    ax.plot(x)
fig.savefig(out_dir / "2a.pdf")

x = np.zeros(N)
x[40:60] = 1

fig, axs = plt.subplots(4)
axs[0].plot(x)
for ax in axs[1:]:
    x = np.convolve(x, x)
    ax.plot(x)
fig.savefig(out_dir / "2b.pdf")

plt.show()
