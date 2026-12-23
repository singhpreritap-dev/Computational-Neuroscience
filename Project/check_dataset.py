from scipy.io import loadmat

data = loadmat("data.mat")

for key, value in data.items():
    if not key.startswith("__"):
        print(key, value.shape, value.dtype)