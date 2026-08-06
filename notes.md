# Notes
These are where I track my progress and milestones in this project, as well as graphs for references.

## 8/4/2026:
- Began project
- Explore creating a 2-Body Orbit Simulator
    - tested using realistic values of Earth and Sun system
![Test masses orbital graph](./images/Implicit_Euler/Figure_1_Euler.png)


## 8/5/2026:
- Added a relative energy drift plot to check for leaks
    - energy drift accumulates in higher ranges
![Implicit Euler's relative energy drift](./images/Implicit_Euler/Figure_2_Euler.png)
- Tested 2nd method, Verlet integration
    - energy drift is less than Euler's (more obvious in range = 10000)
![Verlet Integration's relative energy drift](./images/Verlet_Integration/Figure_2_Verlet.png)