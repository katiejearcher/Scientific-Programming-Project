import numpy as np
from matplotlib import pyplot as plt
from Particle import Particle
from ParticleData import ParticleData, Attribute


Data = np.load("pluto and heavier bodies 10yrs dt[1000s] Cromer every 1000.npy", allow_pickle=True)

t = Attribute("Time", "s", Data[:, 0])
bodies = [ParticleData(Data[:, b]) for b in range(1, len(Data[0]))]
# bodies = [ParticleData(Data[:, b]) for b in [6, 11, 12, 13, 14]]

centre = bodies[0]
centre_r = centre.r.array
for b in bodies:
    xLabel, x = b.r(0)
    yLabel, y = b.r(1)
    zLabel, z = t()

    if b != centre:
        plt.plot((x-centre_r[:, 0])[:], (y-centre_r[:, 1])[:],
            marker="", markersize=1, linestyle="-"
            , label=b.name
        )
    else:
        plt.plot([0], [0], marker="o", markersize=2, linestyle="None"
            , label=b.name
            )
    
plt.xlabel(xLabel)
plt.ylabel(yLabel)
plt.title("Paths of All Objects as Massive as Pluto or Greater in the XY Plane Relative to the Sun")
plt.legend()

plt.show()
