import numpy as np
from Particle import Particle
import copy


def simulate(particles, steps, timeStep, stepsPerSample=100, method="euler", filename="test"):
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
            print(100 * i / steps)
            Data.append([(i+1)*timeStep]+[copy.deepcopy(p) for p in particles])
    
    np.save(filename, Data, allow_pickle=True) # stores the Data 2D array in a 'test.npy' file
    return Data # returns the Data 2D array



f = open("body data.txt", 'r')
text = f.read()
f.close()

bodydata = eval(text) # bodydata = [[name, mass, [r1, r2, ...], [v1, v2, ...]], ...]
T = 0
body = {i[0]:Particle(position=i[2][T], velocity=i[3][T], name=i[0], mass=i[1]) for i in bodydata}


sun = [body["Sun"]]
planets = [body["Mercury"], body["Venus"], body["Earth"], body["Mars"], body["Jupiter"], body["Saturn"], body["Uranus"], body["Neptune"]]
moons = [body["Moon"], body["Io"], body["Europa"], body["Ganymede"], body["Callisto"], body["Titan"], body["Triton"]]
dwarfs = [body["Pluto"], body["Eris"]]

particles = sun + planets + moons + dwarfs
yrs = 10
dt = 1e3
method = "Cromer"
sampleEvery = 1000

# data = np.load("sun and planets and moons 1yrs dt[100s] {0} every 10.npy".format(method), allow_pickle=True)
# particles = list(data[-1][1:])
# print(particles)
# Data = simulate(particles, int(824), dt, stepsPerSample=sampleEvery, method=method,
#                 filename = "sun and planets and moons (leap year)" + " {0}yrs dt[{1}s] {2} every {3}".format(yrs, int(dt), method, sampleEvery)
#                 )

# 3.154e+7
Data = simulate(particles, int(yrs*3.16224e7/dt), dt, stepsPerSample=sampleEvery, method=method,
                filename = "pluto and heavier bodies" + " {0}yrs dt[{1}s] {2} every {3}".format(yrs, int(dt), method, sampleEvery)
                )

# print(Data[-1][2])
