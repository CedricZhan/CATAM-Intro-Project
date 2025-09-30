import numpy as np
import matplotlib.pyplot as plt

f = lambda x: (3*np.sin(x) - 5)/2

x0 = -2
Nmax = 10

x_vals = [x0]
x_old = x0
for _ in range(Nmax):
    x_new = f(x_old)
    x_vals.append(x_new)
    x_old = x_new

x = np.linspace(-5, 5, 400)
y = f(x)

plt.figure(figsize=(6,6))
plt.plot(x, y, label=r"$f(x)=\frac{3\sin(x)-5}{2}$")
plt.plot(x, x, label=r"$y=x$", linestyle="--")

for i in range(len(x_vals)-1):
    plt.plot([x_vals[i], x_vals[i]], [x_vals[i], x_vals[i+1]], "r--")  
    plt.plot([x_vals[i], x_vals[i+1]], [x_vals[i+1], x_vals[i+1]], "r--")  

plt.scatter([x_vals[0]], [x_vals[0]], c="blue", marker="o", s=80, label=r"$x_0$")

plt.scatter(x_vals[1:], x_vals[1:], c="red", zorder=5, label="Iterations")

plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)

plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Fixed-Point Iteration")
plt.show()
