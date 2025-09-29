import numpy as np
import matplotlib.pyplot as plt


def F(x):
    return 2*x - 3*np.sin(x) + 5

x_vals = np.linspace(-10, 10, 400)
y_vals = F(x_vals)

plt.figure(figsize=(8,5))
plt.axhline(0, color="black", linewidth=0.8)   # x轴
plt.axvline(0, color="black", linewidth=0.8)   # y轴
plt.plot(x_vals, y_vals, label=r"$F(x)=2x-3\sin x+5$")

plt.title("Function $F(x)$ and its root")
plt.legend()
plt.grid(True)
plt.savefig("Fx_plot.png", dpi=300, bbox_inches="tight")

