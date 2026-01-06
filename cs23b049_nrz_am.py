import numpy as np
import matplotlib.pyplot as plt

# -------- Message Data --------
data = [1, 0, 1, 0, 1, 1, 0]
samples_per_bit = 200

# NRZ encoding (+1 for 1, -1 for 0)
nrz_signal = []
for bit in data:
    value = 1 if bit == 1 else -1
    nrz_signal.extend([value] * samples_per_bit)

nrz_signal = np.array(nrz_signal)
t = np.arange(len(nrz_signal))

# -------- Carrier Signal --------
fc = 20  # carrier frequency
carrier = np.sin(2 * np.pi * fc * t / len(t))

# -------- AM Modulation --------
am_signal = nrz_signal * carrier

# -------- Plotting --------
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, nrz_signal)
plt.title("Message Signal (NRZ)")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, carrier)
plt.title("Carrier Signal")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, am_signal)
plt.title("AM Modulated Signal")
plt.grid(True)

plt.tight_layout()
plt.savefig("amplots.pdf")
plt.show()
