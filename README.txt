[FILENAME]: DESCRIPTION



[Ephemeride PosVel Data Extractor.py]: Utility script to extract data from ephemerides in files with "horizons_results" in their name, and store an array in text form in "body data.txt"
[body data.txt]: stores an array in text, the array containing the names, masses, positions and velocities of bodies in the format [[name, mass, [r1, r2, ...], [v1, v2, ...]], ...]

[Particle.py]: Module containing Particle class, is imported by most of the scripts. 
[ParticleData.py]: Module containing Attribute and ParticleData classes for easier data management and graph plotting, imported by plotting scripts
[Simulation.py]: Script containing the simulate method used to run simulations.
[PlotTemplate.py]: Template for importing the data file and plotting the data with help from the ParticleData module.

[Simulate Solar System.py]: Specific simulation script for containing the simulate function and additional code to load the required ephemeris data and to run the simulate method. Can be easily modified to give different simulations. Used for simulating solar system bodies
[Simulate Projectile Motion.py]: Specific simulation script for containing the simulate function and additional code to set up the Particle objects and to run the simulate method.

[Plot Solar System.py]: Specific plotting script for plotting the paths of solar system bodies from a data file. Can be easily modified, using the Attribute and ParticleData objects, in order to produce all sorts of plots
[Plot Projectile Motion.py]: Specific plotting script for plotting the trajectory of a projectile over the Earth's surface from a data file. Can be easily modified, using the Attribute and ParticleData objects, in order to produce all sorts of plots

[README.txt]: This file, for a brief explanation of each file here. For more details see the docstrings/comments in the files, or the DESIGN section of the report