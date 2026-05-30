import numpy as np
import matplotlib.pyplot as plt

#do POD on vortex data
#caveat: SVD is sensitive to outliers 

dataset_path = 'D:\\ddse\\pod_vortex_street\\computed_vorticity.npz'
coord_data_path = 'D:\\ddse\\pod_vortex_street\\vortex_street_dataset.npz'

dataset = np.load(dataset_path)
coords_data = np.load(coord_data_path)

vorticity = dataset['vorticity'][:, 100:] #avoid the transient
coords = coords_data['coord']

#mean subtracted data
mean_vorticity = np.mean(vorticity, axis = 1).reshape(-1,1)

shifted_vorticity = vorticity-mean_vorticity

#svd
U, S, Vh = np.linalg.svd(shifted_vorticity, full_matrices=False)

np.savez('POD_data.npz',left_singular_vectors= U, 
         singular_values = S, 
         right_singular_vectors= Vh, mean_field= mean_vorticity )

print(vorticity.shape)
print(mean_vorticity.shape)
print(f"First three singular values: {S[0]}, {S[1]}, {S[2]}")


