from scipy.interpolate import RBFInterpolator
import numpy as np
import matplotlib.pyplot as plt

t = 250
data_path = 'D:\\ddse\\pod_vortex_street\\'
vorticity_data = np.load(data_path+'computed_vorticity.npz')
data = np.load(data_path+'vortex_street_dataset.npz')
vorticity = vorticity_data['vorticity']
centroids = data['coord']
# Build a regular grid
nx, ny = 500, 200
xi = np.linspace(centroids[:,0].min(), centroids[:,0].max(), nx)
yi = np.linspace(centroids[:,1].min(), centroids[:,1].max(), ny)
Xi, Yi = np.meshgrid(xi, yi)
grid_pts = np.column_stack([Xi.ravel(), Yi.ravel()])

# Interpolate vorticity onto grid
w = vorticity[:, t]
rbf = RBFInterpolator(centroids, w, neighbors=50, kernel='thin_plate_spline')
Wi = rbf(grid_pts).reshape(ny, nx)

#mask the cylinder
r = 0.02/2
dist = np.sqrt(Xi**2+Yi**2)
mask = dist<r
Wi_masked = np.ma.array(Wi, mask = mask)

vlim = np.abs(np.percentile(w, 10))

plt.imshow(Wi_masked, origin='lower', cmap='coolwarm',
           extent=[xi.min(), xi.max(), yi.min(), yi.max()],
           vmin=-vlim, vmax=vlim)
plt.show()