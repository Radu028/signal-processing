import matplotlib.pyplot as plt
import numpy as np

from ex1 import medie_si_erori, out_dir, t, test_start, y

q = 10
medie, eps = medie_si_erori(q)

start = 2 * q
E = np.zeros((len(y), q))
for i in range(start, len(y)):
    E[i] = eps[i - q : i][::-1]

theta = np.linalg.lstsq(E[start:test_start], eps[start:test_start], rcond=None)[0]
pred = medie[test_start:] + E[test_start:] @ theta
mse = np.mean((y[test_start:] - pred) ** 2)
print(f"MA: q={q}, MSE test={mse:.4f}")

fig, ax = plt.subplots()
ax.plot(t[test_start:], y[test_start:], label="Serie")
ax.plot(t[test_start:], pred, label=f"MA cu q={q}")
ax.set_xlabel("Timp")
ax.legend()
fig.tight_layout()
fig.savefig(out_dir / "3.pdf")
plt.show()
