import numpy as np
import matplotlib.pyplot as plt

# Parámetros de la señal
fs = 10000          # Frecuencia de muestreo
t = np.arange(0, 0.01, 1/fs)  # Vector de tiempo
fm = 100            # Frecuencia del mensaje (Hz)
fc = 1000           # Frecuencia de la portadora (Hz)
Am = 1              # Amplitud del mensaje
Ac = 1              # Amplitud de la portadora
mu = 0.5            # Índice de modulación

# Señal del mensaje
m = Am * np.cos(2 * np.pi * fm * t)

# Señal portadora
c = Ac * np.cos(2 * np.pi * fc * t)

# Señal modulada AM
s = (1 + mu * m) * c

# Señal con ruido
noise = 0.2 * np.random.randn(len(t))
s_noise = s + noise

# Graficar resultados
plt.figure(figsize=(12,8))

plt.subplot(3,1,1)
plt.plot(t, m)
plt.title("Señal del mensaje (100 Hz)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.subplot(3,1,2)
plt.plot(t, c)
plt.title("Señal portadora (1000 Hz)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")

plt.subplot(3,1,3)
plt.plot(t, s, label="AM pura")
plt.plot(t, s_noise, label="AM con ruido", alpha=0.7)
plt.title("Señal modulada AM")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.legend()

plt.tight_layout()
plt.show()
