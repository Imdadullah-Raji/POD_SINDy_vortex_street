import numpy as np
from scipy.interpolate import RBFInterpolator
import matplotlib.pyplot as plt

# centroids: (12615, 2), U/V: (12615, 300)
def compute_vorticity_rbf(centroids, U, V, neighbors=50):
    n_points, n_steps = U.shape
    vorticity = np.zeros((n_points, n_steps))

    for t in range(n_steps):
        u_t = U[:, t]
        v_t = V[:, t]

        # RBF interpolants for U and V
        rbf_u = RBFInterpolator(centroids, u_t, neighbors=neighbors, kernel='thin_plate_spline')
        rbf_v = RBFInterpolator(centroids, v_t, neighbors=neighbors, kernel='thin_plate_spline')

        # Numerical gradient via small perturbation
        eps = 1e-5
        cx, cy = centroids[:, 0], centroids[:, 1]

        pts_px = np.column_stack([cx + eps, cy])
        pts_mx = np.column_stack([cx - eps, cy])
        pts_py = np.column_stack([cx, cy + eps])
        pts_my = np.column_stack([cx, cy - eps])

        dVdx = (rbf_v(pts_px) - rbf_v(pts_mx)) / (2 * eps)
        dUdy = (rbf_u(pts_py) - rbf_u(pts_my)) / (2 * eps)

        vorticity[:, t] = dVdx - dUdy

        print(f"Processing: [{t+1}/{n_steps}] ({(t+1)/n_steps*100:.1f}%)", end="\r")

    return vorticity

if __name__ == '__main__':
    
    data_path = 'D:\\ddse\\pod_vortex_street\\vortex_street_dataset.npz'
    data = np.load(data_path)

    U = data['u_vel']
    V = data['v_vel']
    coords = data['coord']
    x= coords[:, 0]
    y = coords[:, 1]

    vorticity = compute_vorticity_rbf(coords, U, V)

    np.savez('computed_vorticity.npz', vorticity = vorticity)

    plt.figure(figsize=(10,4))
    plt.scatter(x,y, c = vorticity[:, 100], s =2, cmap = 'jet' )
    plt.axis('equal')
    plt.colorbar('vorticity')
    plt.title('Vorticity Map')
    plt.show()

