import numpy as np
import matplotlib.pyplot as plt

# === PARAMETER FISIK ===
A = 0.01          # luas penampang reservoir (m^2)
q_in = 0.005      # laju aliran masuk konstan (m^3/s)
Kv = 0.02         # konstanta aliran linear
Kg = 0.02         # konstanta aliran gravitasi

# === SETUP SIMULASI ===
dt = 0.01
t_end = 20
t = np.arange(0, t_end, dt)

# === DEFINISI SINYAL KONTROL ===
def u_step(t):
    return np.where(t >= 2, 1.0, 0.0)

def u_impulse(t):
    # pulsa singkat sekitar t=2s
    return np.where((t >= 2) & (t < 2.2), 5.0, 0.0)

def u_ramp(t):
    return np.minimum(t / 10.0, 1.0)

def u_sinusoid(t):
    return 0.5 + 0.5 * np.sin(2 * np.pi * 0.2 * t)

signals = {
    "Step": u_step,
    "Impulse": u_impulse,
    "Ramp": u_ramp,
    "Sinusoid": u_sinusoid
}

# === SIMULASI UTAMA ===
def simulate(u_func, model="gravity"):
    h = np.zeros_like(t)
    for i in range(1, len(t)):
        u = u_func(t[i])
        if model == "linear":
            # aliran keluar linear terhadap tinggi
            q_out = Kv * h[i-1]
        else:  # model gravitasi
            q_out = Kg * np.sqrt(max(h[i-1], 0)) * u
        dhdt = (q_in - q_out) / A
        h[i] = h[i-1] + dhdt * dt
        if h[i] < 0:
            h[i] = 0  # tidak boleh negatif
    return h

# === PLOTTING HASIL ===
fig, axs = plt.subplots(4, 3, figsize=(12, 12))
fig.suptitle("Simulasi Sistem Dispenser / Reservoir", fontsize=14)

for idx, (name, u_func) in enumerate(signals.items()):
    u_values = u_func(t)
    h_linear = simulate(u_func, "linear")
    h_gravity = simulate(u_func, "gravity")

    axs[idx, 0].plot(t, h_linear)
    axs[idx, 0].set_title(f"{name} - Model Linear")
    axs[idx, 0].set_ylabel("h(t) [m]")
    axs[idx, 0].grid(True)

    axs[idx, 1].plot(t, h_gravity)
    axs[idx, 1].set_title(f"{name} - Model Gravity")
    axs[idx, 1].grid(True)

    axs[idx, 2].plot(t, u_values)
    axs[idx, 2].set_title(f"{name} - Input u(t)")
    axs[idx, 2].set_xlabel("Waktu [s]")
    axs[idx, 2].grid(True)

plt.tight_layout()
plt.subplots_adjust(top=0.93)
plt.show()

# === HITUNG STEADY STATE (untuk model gravitasi) ===
u0 = 1.0
h_ss = (q_in / (Kg * u0)) ** 2
print(f"Steady-state h_ss (model gravitasi, u=1) = {h_ss:.5f} m")
