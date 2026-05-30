import numpy as np
import matplotlib.pyplot as plt

r=[2.8, 2.9, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.83]
n_iter= 5000
x= np.zeros(n_iter)
x[0] =0.6
fig, axes = plt.subplots(3, 3, figsize=(10, 10))

for ax, r_value in zip(axes.flat, r):
    for i in range(1, n_iter):
        x[i] =r_value*x[i-1]*(1-x[i-1])

    ax.scatter(np.arange(n_iter),x, s = 1)
    ax.set_title(f'r value = {r_value}' ) 

plt.tight_layout()
plt.show()