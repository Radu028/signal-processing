from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import signal

out_dir = Path(__file__).parent / "figs"
out_dir.mkdir(exist_ok=True)

data = np.genfromtxt(
    Path(__file__).parent.parent / "lab5" / "Train.csv",
    delimiter=",",
    skip_header=1,
    usecols=2,
)

# a)
start = 1056
x = data[start : start + 3 * 24]

# b)
fig, ax = plt.subplots()
ax.plot(x)
for w in [5, 9, 13, 17]:
    ax.plot(np.convolve(x, np.ones(w), "valid") / w)
fig.savefig(out_dir / "6b.pdf")

# c)
fs = 1 / 3600
fc = 1 / (6 * 3600)
Wn = fc / (fs / 2)
print("fc:", fc, "Hz")
print("Wn:", Wn)

# d)
b_butter, a_butter = signal.butter(5, Wn, btype="low")
b_cheby, a_cheby = signal.cheby1(5, 5, Wn, btype="low")

# e)
fig, ax = plt.subplots()
ax.plot(x)
ax.plot(signal.filtfilt(b_butter, a_butter, x))
ax.plot(signal.filtfilt(b_cheby, a_cheby, x))
fig.savefig(out_dir / "6e.pdf")

# f)
fig, axs = plt.subplots(3)
for ax in axs:
    ax.plot(x)
for ordin in [3, 5, 7]:
    b, a = signal.butter(ordin, Wn, btype="low")
    axs[0].plot(signal.filtfilt(b, a, x))
    b, a = signal.cheby1(ordin, 5, Wn, btype="low")
    axs[1].plot(signal.filtfilt(b, a, x))
for rp in [1, 5, 10]:
    b, a = signal.cheby1(5, rp, Wn, btype="low")
    axs[2].plot(signal.filtfilt(b, a, x))
fig.savefig(out_dir / "6f.pdf")

plt.show()
