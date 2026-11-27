import numpy as np

N = 5
p = np.random.randint(-10, 10, N + 1)
q = np.random.randint(-10, 10, N + 1)

r = np.convolve(p, q)

L = len(p) + len(q) - 1
r_fft = np.fft.ifft(np.fft.fft(p, L) * np.fft.fft(q, L)).real
r_fft = np.round(r_fft).astype(int)

print("p:", p)
print("q:", q)
print("direct:", r)
print("fft:   ", r_fft)
