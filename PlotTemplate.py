import numpy as np
from matplotlib import pyplot as plt
from Particle import Particle
from ParticleData import ParticleData, Attribute

filename = input("Enter name of .npy file to use:")
if filename[-4:] != ".npy":
    filename += ".npy"
    
Data = np.load(filename, allow_pickle=True)
##Data = np.load("test.npy", allow_pickle=True)



t = Attribute("Time", "s", Data[:, 0])
bodies = [ParticleData(Data[:, b]) for b in range(1, len(Data[0]))]


for b in bodies:
    xLabel, x = b.r(0)
    yLabel, y = b.r(1)
    zLabel, z = t()

    plt.plot(x, y,
        marker="o", markersize=2
    )
##    plt.scatter(x, y, c=z,
##        marker="o", s=2
##    )
    

plt.xlabel(xLabel)
plt.ylabel(yLabel)

##colorbar = plt.colorbar()
##colorbar.set_label(zLabel)

plt.show()
