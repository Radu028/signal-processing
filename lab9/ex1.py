import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab8.serie import genereaza_serie

out_dir = Path(__file__).parent / "figs"
out_dir.mkdir(exist_ok=True)

t, y, trend, sezon, zgomot = genereaza_serie()
test_start = 900


def medie_si_erori(q):
    medie = np.zeros(len(y))
    for i in range(q, len(y)):
        medie[i] = np.mean(y[i - q : i])
    return medie, y - medie


if __name__ == "__main__":
    fig, ax = plt.subplots()
    ax.plot(t, y, label="Serie")
    ax.plot(t, trend + sezon, label="Trend + sezon")
    ax.set_xlabel("Timp")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "1.pdf")
    plt.show()
