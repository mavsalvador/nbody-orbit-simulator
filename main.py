import math
import numpy as np
import matplotlib.pyplot as plt

# Newton's Law of Gravitation Constants
gravConst = 6.6743*10**(-11)
dt = 60**3

# point masses initial configuration

m1 = 1.989*10**30
m2 = 5.97*10**24
pos1 = np.array([0, 0], dtype=float)
pos2 = np.array([1.496*10**11, 0], dtype=float)
v1 = np.array([0, 0], dtype=float)
v2 = np.array([0, 29800], dtype=float)

dx = pos2[0] - pos1[0]
dy = pos2[1] - pos1[1]
rdist = math.sqrt(dx**2 + dy**2)
gravForce = (gravConst*m1*m2)/(rdist**2)
Fx = gravForce*(dx/rdist)
Fy = gravForce*(dy/rdist)

a1 = np.array([Fx/m1, Fy/m1], dtype=float)
a2 = np.array([-Fx/m2, -Fy/m2], dtype=float)


pos1_history = []
pos2_history = []
e_history = []

for i in range(10000):
    pos1 += v1*dt + 0.5*a1*dt**2
    pos2 += v2*dt + 0.5*a2*dt**2

    dx = pos2[0] - pos1[0]
    dy = pos2[1] - pos1[1]
    rdist = math.sqrt(dx**2 + dy**2)
    gravForce = (gravConst*m1*m2)/(rdist**2)
    Fx = gravForce*(dx/rdist)
    Fy = gravForce*(dy/rdist)

    a1_init = a1.copy()
    a2_init = a2.copy()

    a1 = np.array([Fx/m1, Fy/m1])
    a2 = np.array([-Fx/m2, -Fy/m2])

    v1 += 0.5*(a1_init + a1)*dt
    v2 += 0.5*(a2_init + a2)*dt

    ke1 = 0.5*m1*(np.linalg.norm(v1))**2
    ke2 = 0.5*m2*(np.linalg.norm(v2))**2
    pot_e = (-gravConst*m1*m2)/rdist
    tot_e = ke1+ke2+pot_e

    e_history.append(tot_e)
    pos1_history.append(pos1.copy())
    pos2_history.append(pos2.copy())

pos1_history = np.array(pos1_history)
pos2_history = np.array(pos2_history)
e_history = np.array(e_history)

plt.figure(figsize = (10, 10))
plt.plot(pos1_history[:, 0], pos1_history[:, 1], label="Mass 1")
plt.plot(pos2_history[:, 0], pos2_history[:, 1], label="Mass 2")
plt.scatter(pos1_history[0, 0], pos1_history[0,1], marker="o", color="orange")
plt.scatter(pos2_history[0, 0], pos2_history[0,1], marker="o", color="blue")
plt.xlabel("x")
plt.ylabel("y")
plt.title("2-Body Orbit Coordinate Graph")
plt.legend()
plt.axis("equal")
plt.show(block=False)

time = np.arange(len(e_history)) * dt
relative_drift = (e_history - e_history[0]) / e_history[0]

plt.figure(figsize=(10, 10))
plt.plot(time, relative_drift)
plt.xlabel("Time (s)")
plt.ylabel("Relative Energy Drift")
plt.title("Energy Conservation Check")
plt.show()



