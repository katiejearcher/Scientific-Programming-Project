import numpy as np
from Particle import Particle
import copy

earthMass = 5.97237e24     # https://en.wikipedia.org/wiki/Earth
earthRadius = 6371 * 1e3   # https://en.wikipedia.org/wiki/Earth
Earth = Particle(
    position=np.array([0, -earthRadius, 0]),
    velocity=np.array([0, 0, 0]),
    acceleration=np.array([0, 0, 0]),
    name="Earth",
    mass=earthMass
)

Projectile = Particle(
    position=[0, 0, 0],
    velocity=[10, 10, 0],
    acceleration=np.array([0, 0, 0]),
    name="Projectile",
    mass=1.0
)

def simulate(particles, steps, timeStep, stepsPerSample=100, method="euler"):
    """
    Function to run a gravitational simulation with the provided Particle objects and both return and store an array of deep copies of the objects at different times in the simulation.

    Args:
        particles (Particle array): Array of the Particle objects for the bodies being simulated.
        steps (int):                Number of simulation steps (iterations) to run through before stopping.
        timeStep (float):           The amount of time in seconds to progress the simulation by each iteration.
        stepsPerSample(int):        How many iterations to run through before storing a new deep copy of all the particles.
        method (string):            The numerical approximation to be used, passed to the Particle.update method.
                                    (Defaults to the Euler method, but if 'Cromer' is found in the string (case-insensitive) will use the Euler-Cromer method)
    
    Returns:
        ([[time, Particle,...],...] 2D array):  An array of deep copies of the Particle objects involved in the simulation and the time they were taken. Every stepsPerSample iterations, a new time and set of deep copies is appended.
    """
    if type(particles) == Particle:# if particles is a Particle rather than a list of Particle objects, it converts it into a list containing the Particle
        particles = [particles]
    else:
        particles = particles
            
    Data = []
    for i in range(steps):
        for j in range(len(particles)):
            bodies = particles[:j] + particles[j+1:]# the list of Particle objects in self.particles, excluding the particle at index j
            particles[j].updateGravitationalAcceleration(bodies)# calculate the acceleration of the Particle at index j in self.particles, passing it all particles excluding itself

        for j in range(len(particles)):
                particles[j].update(timeStep, method)

        if i % stepsPerSample == 0:
            Data.append([(i+1)*timeStep]+[copy.deepcopy(p) for p in particles])
    
    np.save("projectile motion", Data, allow_pickle=True) # stores the Data 2D array in a 'test.npy' file
    return Data # returns the Data 2D array


Data = simulate([Earth, Projectile], 20000, 0.0001, method="cromer")

print(Data[-1][2])
