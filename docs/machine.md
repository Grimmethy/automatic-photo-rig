# The machine: one turntable, swap trays, camera arm, decorated backstop

The main design since 2026-12-29. The rack and gantry (`cad/rig.py`) stay as a parked plan for shooting a big batch alone.

![Machine](machine.png)

A person arranges a unit on a spare tray while the machine shoots the one before it, then swaps trays. The machine only turns the tray and raises or lowers the camera.

![What the camera sees at 5 and 45 degrees](machine-camera-view.png)

| Module | Now | Other plans to work out |
|---|---|---|
| Turntable | 14 in lift-off tray, bearing, belt drive | direct drive, worm drive |
| Camera arm | one motor, 0 to 45 degrees, pivot level with the models so the camera always points at them; camera slides in for small units | hand-set arm with a pin, two arms |
| Backstop | swap-in picture panel, loose ruins and pillars in front | themes per faction, plain sheet |
| Lights | two bars over the tray | side lights, soft box |

Checked with `cad/machine_test.py check`: 42 parts match the CAD export, none overlap, the arm touches nothing at 10 heights and 3 camera distances, highest point 25.4 in. The backstop fills the picture at 5 and 45 degrees when it is cropped to 32 degrees across. The arm needs about 0.32 Nm at the motor through a 50 to 1 worm gear, so it gets a size 23 motor.

Not done: bearings and screws, tray pins, cables, end switches, shake test of the arm, parts list.
