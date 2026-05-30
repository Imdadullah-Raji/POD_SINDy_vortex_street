import matplotlib.pyplot as plt
import numpy as np 

data_path = 'D:\\ddse\\pod_vortex_street\\POD_data.npz'
coord_path = 'D:\\ddse\\pod_vortex_street\\vortex_street_dataset.npz'
pod_data = np.load(data_path)

U = pod_data['left_singular_vectors']
S = pod_data['singular_values']
V = pod_data['right_singular_vectors']
mean_field = pod_data['mean_field']
coord_data = np.load(coord_path)
coords = coord_data['coord']
x = coords[:, 0]
y = coords[:, 1]

energy = np.cumsum(S)/np.sum(S)

fig, ax = plt.subplots(2,2, figsize = (10,4))

vlim0 = np.abs(np.percentile(U[:, 0], 10))
vlim1=  np.abs(np.percentile(U[:, 1], 10))
vlim2=  np.abs(np.percentile(mean_field, 10))

ax[0,0].plot(np.arange(200), energy, markersize = 5, marker= 'o')
ax[0,1].scatter(x, y, c=U[:,0], cmap= 'coolwarm', 
                vmin= -vlim0 , vmax = vlim0 ,s =1 )
ax[1,0].scatter(x, y, c=U[:, 1], cmap= 'coolwarm', 
                vmin= -vlim1 , vmax = vlim1 ,s =1 )
ax[1,1].scatter(x,y, c= mean_field, cmap= 'coolwarm',
                vmin= -vlim2 , vmax = vlim2 , s=1)
ax[0,0].set_title("Cumulative Energy")
ax[0,1].set_title("POD mode 1")
ax[1,0].set_title("POD mode 2")
ax[1,1].set_title("Mean field")
plt.tight_layout()


plt.savefig('proper_orthogonal_decomposition.png')
plt.show()


