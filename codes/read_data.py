from ansys.fluent.core import launch_fluent
import numpy as np
import matplotlib.pyplot as plt

session = launch_fluent(
    mode = 'solver',
    dimension=2,
    precision='double',
    processor_count=4
    )

session.tui.file.read_case('D:\\ddse\\pod_vortex_street\\data\\FFF-1.cas.h5')

session.tui.file.read_data('D:\\ddse\\pod_vortex_street\\data\\FFF-1-00200.dat.h5')

#print(dir(session.fields))

solution = session.fields.solution_variable_data

u_rec = solution.get_data(
    variable_name = 'SV_U',
    zone_names = ['surface_body'],
    domain_name= 'mixture'
)
u = u_rec['surface_body']

# Extract the cell coordinates
coords_rec = solution.get_data(
    variable_name = 'SV_CENTROID',
    zone_names = ['surface_body'],
    domain_name = 'mixture'
)
print(type(u))
print(len(u))
print(u[:10])
centroids_raw = coords_rec['surface_body']

centroids_2d = centroids_raw.reshape(-1,2)

x = centroids_2d[:,0]
y = centroids_2d[:, 1]

# # centroids will be a NumPy array of shape (12615, 3)
# x = centroids[:, 0]  # X physical positions
# y = centroids[:, 1]  # Y physical positions

# print("Coordinates array shape:", centroids.shape)
# print("First cell location (X, Y):", x[0], y[0])

plt.figure(figsize=(10, 4))
plt.scatter(x, y, c=u, cmap='jet', s=2)
plt.colorbar(label='U Velocity')
plt.axis('equal')
plt.title('Unstructured Snapshot Verification')
plt.show()

