import numpy as np
import matplotlib.pyplot as plt
import scipy.io as sio

from compute import compute_sta

# Load MATLAB dataset
data = sio.loadmat('data.mat')

stim = data['stim'].squeeze()
rho = data['rho'].squeeze()

sampling_period = 2
num_timesteps = 150

sta = compute_sta(stim, rho, num_timesteps)

time = (np.arange(-num_timesteps, 0) + 1) * sampling_period

plt.plot(time, sta)
plt.xlabel('Time (ms)')
plt.ylabel('Stimulus')
plt.title('Spike-Triggered Average')
plt.show()
plt.savefig("sta_graph.png")