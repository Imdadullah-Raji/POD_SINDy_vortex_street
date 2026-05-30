import numpy as np
import matplotlib.pyplot as plt


data_path = 'D:\\ddse\\pod_vortex_street\\vortex_street_dataset.npz'
vorticity_path = 'D:\\ddse\\pod_vortex_street\\computed_vorticity.npz'
data = np.load(data_path)
vorticity_data = np.load(vorticity_path)

U = data['u_vel']
V = data['v_vel']
coords = data['coord']
vorticity = vorticity_data['vorticity']

x = coords[:, 0]
y = coords[:, 1]

size = x.shape[0]

w = vorticity[:, 250]  # one timestep

vmin = np.percentile(w, 15)
vmax = np.percentile(w, 85)

plt.figure(figsize=(10, 4))
plt.scatter(x, y,
            c=w, cmap='coolwarm',
            vmin=vmin, vmax=vmax,
            s=1, alpha = 0.8)  # small dot size helps too


#plt.scatter(x, y, c=vorticity[:, 200], cmap='jet', s=2)
plt.colorbar(label='vorticity')
plt.axis('equal')
plt.title('Vorticity Visualized')
plt.show()

# print("first 15 x-coords:", x[0:15])
# print("first 15 y-coords", y[0:15])