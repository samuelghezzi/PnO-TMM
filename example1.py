import numpy as np
import torch
from tmm_fast import coh_tmm as tmm
from tmm_fast import plot_stacks 
from tmm_fast.gym_multilayerthinfilm.utils import get_n_from_txt, get_N

import matplotlib.pyplot as plt



# Paths were material txt-files are stored are gathered in a list
Nb2O5 = "Material files/Nb2O5_tab.txt"
Si = "Material files/Si_JAW_tab.txt"
SiN = "Material files/SiN_tab.txt"
SiO2 = "Material files/SiO2_Malitson_tab.txt"

# Stack specification
material_path_list = [SiN,Si]
thickness_list     = np.array([40, 200000])     #nm

# Specification of angular and spectral range of interest
angles_degrees = [0,20,45]                      #degree
angles = np.array(angles_degrees) *np.pi/180    #rad
lambda_min = 350                                #nm
lambda_max = 900                                #nm                                    
nb_wl = 1000

#Create wl
wl_nm = np.linspace(lambda_min, lambda_max, nb_wl)  #in nm

#Create M
N = get_N(material_path_list, lambda_min, lambda_max, points=wl_nm.shape[0], complex_n=True)
N = np.vstack((np.ones((1, N.shape[1])),N, np.ones((1, N.shape[1]))))                           #add air layers with n=1 in front and behind.
M  = N[np.newaxis, :, :]                                                                        #add stack index (in this example only 1 stack is considered)

#create t
T = np.concatenate(([np.inf], thickness_list, [np.inf]))                                        # infinitely thick air layers
T  = T[np.newaxis, :]                                                                           #add stack index (in this example only 1 stack is considered)


#tmm:
O = tmm('s', M, T, angles, wl_nm, device='cpu')

print(':)')


for i in range(len(angles_degrees)):
    plt.figure()
    plt.plot(wl_nm,O["R"][0,i,:])
    plt.title(f"Reflectivity at {angles_degrees[i]} degrees.")
    plt.show()



