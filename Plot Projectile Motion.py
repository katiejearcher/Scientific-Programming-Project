import numpy as np
from matplotlib import pyplot as plt
from Particle import Particle
from ParticleData import ParticleData, Attribute


Data = np.load("projectile motion.npy", allow_pickle=True)

g = 9.80665 #https://en.wikipedia.org/wiki/Gravity_of_Earth

t = Attribute("Time", "s", Data[:, 0])
bodies = [ParticleData(Data[:, b]) for b in range(1, len(Data[0]))]


b = bodies[1]

xLabel, x = b.r(0)
yLabel, y = b.r(1)
zLabel, z = t()

plt.plot(x, y,
    marker="", markersize=2, label="Simulation"
)
    

T = np.linspace(0, 2, 200)
X = x[0] + 10 * T
Y = y[0] + 10 * T - 0.5 * g * T**2
plt.plot(X, Y,
         marker="", markersize=2, linestyle="--", label="Projectile Motion Equations")

plt.xlabel(xLabel)
plt.ylabel(yLabel)
plt.title("The Trajectories of the Projectile from the Simulation and from Kinematics")
plt.legend()

plt.show()

plt.plot(z, [np.linalg.norm([x[i]-X[i], y[i]-Y[i]]) for i in range(len(x))])
plt.xlabel(zLabel)
plt.ylabel("Position Error Magnitude[m]")
plt.title("The Distance from the Simulated Position to the Position Expected from Kinematics over Time")

plt.show()