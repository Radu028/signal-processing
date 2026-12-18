import numpy as np


def genereaza_serie(N=1000, seed=0):
    t = np.linspace(0, 10, N)
    trend = 0.05 * t**2 + 0.2 * t + 1
    sezon = 1.5 * np.sin(2 * np.pi * 0.5 * t) + 0.8 * np.cos(2 * np.pi * 1.2 * t)
    zgomot = np.random.RandomState(seed).normal(0, 0.3, N)
    y = trend + sezon + zgomot
    return t, y, trend, sezon, zgomot
