from ansys.fluent.core import launch_fluent
import numpy as np

session = launch_fluent(
    mode = 'solver',
    dimension = 2,
    precision= 'double',
    processor_count= 4

)
case_path = 'D:\\ddse\\pod_vortex_street\\data\\FFF-1.cas.h5'
data_directory = 'D:\\ddse\\pod_vortex_street\\data'
session.tui.file.read_case(case_path)

solution = session.fields.solution_variable_data

U = np.zeros( (12615, 300) )
V = np.zeros( (12615, 300) )



for i in range(300):
    time_stamp = str(i)
    if len(time_stamp) ==1:
        time_stamp = '00'+time_stamp
    elif len(time_stamp)==2:
        time_stamp = '0'+time_stamp
    
    data_path = data_directory+ '\\FFF-1-00'+time_stamp+'.dat.h5'
    session.tui.file.read_data(data_path)

    u_record = solution.get_data(
        variable_name = 'SV_U',
        zone_names = ['surface_body'],
        domain_name = 'mixture'
    )
    v_record = solution.get_data(
        variable_name = 'SV_V',
        zone_names = ['surface_body'],
        domain_name = 'mixture'
    )

    U[:, i] = u_record['surface_body']
    V[:, i] = v_record['surface_body'] 

#read the mesh centroids
centroids = solution.get_data(
    variable_name = 'SV_CENTROID',
    zone_names = ['surface_body'],
    domain_name = 'mixture'
)
centroids_raw = centroids['surface_body']
centroids_2d = centroids_raw.reshape(-1,2)


np.savez('vortex_street_dataset.npz', 
         u_vel = U, v_vel = V, 
         coord = centroids_2d)
