import numpy as np

from os import listdir
from os.path import isfile, join

import pathlib
path = pathlib.Path().absolute()

files = [i for i in listdir(path) if isfile(join(path, i))]

files = [i for i in files if "horizons_results" in i]

print(files)

bodies = [] # bodies = [[name, mass, [r1, r2, ...], [v1, v2, ...]], ...]
for i in files:
    f = open(i, 'r')
    text = f.read()
    f.close()

    eph = text.split("$$SOE")[1].split("$$EOE")[0].split("\n")
    pos = []
    vel = []
    for i in range(len(eph)):
        if ("VX" in eph[i]) and ("VY" in eph[i]) and ("VZ" in eph[i]):
            pos.append(eph[i-1])
            vel.append(eph[i])
    
    pos = [[1e3*float(i.strip().replace("=", " ").split()[j]) for j in [1,3,5]] for i in pos]
    vel = [[1e3*float(i.strip().replace("=", " ").split()[j]) for j in [1,3,5]] for i in vel]

    name = text.split("Target body name: ")[1].strip().split()[0]
    if name == "134340":
        name = "Pluto"
    elif name == "136199":
        name = "Eris"
    

    if name == "Neptune":
        mass = 102.4126 * 1e24 #JPL
    elif name == "Triton":
        mass = 1427.6 / 6.67259e-20 #JPL
    elif name == "Eris":
        mass = 1.6466e22 # https://en.wikipedia.org/wiki/Eris_(dwarf_planet)
    else:
        # print(name)
        massdata = text.split("Mass")[1]
        massorder = int(massdata.split("10^")[1][:2])
        massnum = massdata.split("=")[1].strip().split()[0]
        numchar = "1234567890."
        # print(name, massdata[:100])
        while massnum[0] not in numchar:
            massnum = massnum[1:]
        num = ""
        for i in massnum:
            if i in numchar:
                num += i
            else:
                break
        massnumber = float(num)
        mass = massnumber * 10**massorder

    #print(text)
    # print(pos)
    # print(vel)
    # print(name)
    # print(mass)

    bodies.append([name, mass, pos, vel])

for b in bodies:
    print(b[0])

f = open("body data.txt", 'w')
f.write(str(bodies))
f.close()