# The machine: one turntable, swap trays, camera rail with ring light, decorated backstop

The main design since 2026-12-29. The rack and gantry (`cad/rig.py`) stay as a parked plan for shooting a big batch alone.

![Machine](machine.png)

A person arranges a unit on a spare tray while the machine shoots the one before it, then swaps trays. The machine only turns the tray and raises or lowers the camera.

![What the camera sees at 7 and 45 degrees, edges cropped](machine-camera-view.png)

| Module | Now | Other plans to work out |
|---|---|---|
| Turntable | 14 in lift-off tray, bearing, belt drive | direct drive, worm drive |
| Camera and light | camera in the middle of a 12 in ring light, each on its own 1/4 in screw; a leaning rail beside them, on the same base as the turntable, lifts them, a second motor tilts them to stay on the models; the foot slides up to 6 in closer | rail behind the camera (13 in longer), long swing arm on the turntable, hand-set stand |
| Backstop | swap-in picture panel, loose ruins and pillars in front | themes per faction, plain sheet |

Checked with `cad/machine_test.py check`: 46 parts match the CAD export, none overlap, and the moving parts touch nothing at up to 9 heights and 3 foot positions. 38.6 in long, 23 in deep, highest point 24.5 in (the backstop); the ring light reaches 22.7 in.

The camera is a 4K webcam with a 73 degree view (maker's figure, taken as corner to corner: about 65 degrees across). It is 19 in from the middle of the tray for twenty models, 13 in with the foot forward, and runs from 7 to 45 degrees. The raw picture sees past the backstop, so the sides are cropped. The crop follows the camera: about 41 degrees across at both ends of the rail and 44 halfway up, where the camera is an inch closer. With that all twenty models stay in the picture; a fixed crop clips the outer ones halfway up. It is tightest at the lowest angle.

[The machine moving, next to its camera view](machine-moving.mp4) (drawn by `cad/animate.py`).

Not done: bearings and screws, tray pins, cables, end switches, shake test of the rail, parts list.
