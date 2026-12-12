import numpy as np

class Particle:
    """
    Class for approximating massive objects as point-like and managing their behaviour in gravitational simulations.

    Args:
        position (float array):     A 3-vector describing the inital position of the particle in m.
        velocity (float array):     A 3-vector describing the inital velocity of the particle in m/s.
        acceleration (float array): A 3-vector describing the inital acceleration of the particle in m/s^2.
        name (string):              Text identifier for the particle.
        mass (float):               Mass of the particle in kg.
    
    Attributes:
        position (float array):     A 3-vector describing the position of the particle in m.
        velocity (float array):     A 3-vector describing the velocity of the particle in m/s.
        acceleration (float array): A 3-vector describing the acceleration of the particle in m/s^2.
        name (string):              Text identifier for the particle.
        mass (float):               Mass of the particle in kg.
        G (float):                  Gravitational constant G in m^3/kg/s^2.
    """
    def __init__(
        self,
        position=np.array([0, 0, 0], dtype=float),
        velocity=np.array([0, 0, 0], dtype=float),
        acceleration=np.array([0, 0, 0], dtype=float),
        name='Ball',
        mass=1.0
    ):
        """
        Particle object initialiser. Assigns the supplied parameters to attributes, along with the gravitational constant G.
        """
        self.position = np.array(position, dtype=float)
        self.velocity = np.array(velocity, dtype=float)
        self.acceleration = np.array(acceleration, dtype=float)
        self.name = name
        self.mass = mass
        self.G = 6.67408E-11

    def __str__(self):
        """
        Overloading the str() operator to return the values of the particle's attributes in a readable text form.

        Returns:
            (string):   Particle: name, Mass: mass, Position: position, Velocity: velocity, Acceleration: acceleration
        """
        return "Particle: {0}, Mass: {1:.3e}, Position: {2}, Velocity: {3}, Acceleration: {4}".format(
            self.name, self.mass,self.position, self.velocity, self.acceleration
    )

    def update(self, deltaT, method="euler"):
        """
        Performs a numerical approximation to calculate and change the particle's position and velocity to what they would be after deltaT seconds, based on the current acceleration of the particle.

        Args:
            deltaT (float):     The time interval over which to evaluate and update the position and velocity of the particle.
            mehtod (string):    An optional string to control which numerical approximation to use.
                                (Defaults to the Euler method, but if 'Cromer' is found in the string (case-insensitive) will use the Euler-Cromer method)
        """
        if "cromer" in method.lower():
            #Euler-Cromer method
            self.velocity += self.acceleration * deltaT
            self.position += self.velocity * deltaT
        else:
            #Euler method (default)
            self.position += self.velocity * deltaT
            self.velocity += self.acceleration * deltaT

    def updateGravitationalAcceleration(self, bodies):
        """
        Calculates the current acceleration of the particle from the position and masses of other bodies in the simulation.

        Args:
            bodies (Particle array):    Array containing the Particle objects of the other bodies in the simulation.
        """
        self.acceleration = np.array([0, 0, 0], dtype=float) # Resets acceleration to zero vector so that adding all the acceleration contributions to it gives the resultant acceleration
        if type(bodies) == Particle:# if bodies is a Particle rather than a list of Particle objects, it converts it into a list containing the Particle
            bodies = [bodies]
        for body in bodies:
            selfToBodyVector = body.position - self.position  # Vector from the current Particle's position to body's position
            self.acceleration += (self.G * body.mass / np.linalg.norm(selfToBodyVector)**3) * selfToBodyVector # Adds the acceleration contribution from body
                    

    def kineticEnergy(self):
        """
        Calculates the current Kinetic Energy of the particle in J.

        Returns:
            (float): KE in Joules given by the formula KE = (1/2)mv^2.
        """
        return 0.5 * self.mass * np.linalg.norm(self.velocity)**2

    
    def linearMomentum(self):
        """
        Calculates the current momentum (p) of the particle in kgm/s.

        Returns:
            (float): Momentum in kgm/s given by the formula p = mv.
        """
        return self.mass * self.velocity

    def angularMomentum(self):
        """
        Calculates the current angular momentum (L) of the particle in kgm^2/s.

        Returns:
            (float): Angular momentum in kgm^2/s given by the formula L = r x p.
        """
        return np.cross(self.position, self.linearMomentum())
    
    
