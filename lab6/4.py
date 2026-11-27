import numpy as np

n = 20
x = np.random.rand(n)
d = 7
y = np.roll(x, d)

z1 = np.fft.ifft(np.conj(np.fft.fft(x)) * np.fft.fft(y)).real
z2 = np.fft.ifft(np.fft.fft(y) / np.fft.fft(x)).real

print("d:", d)
print("cu inmultire:", np.argmax(z1))
print(np.round(z1, 2))
print("cu impartire:", np.argmax(z2))
print(np.round(z2, 2))
