# The machine: one turntable, swap trays, camera rail with ring light, decorated backstop

The main design since 2026-12-29. The rack and gantry (`cad/rig.py`) stay as a parked plan for shooting a big batch alone.

![Machine](machine.png)

A person arranges a unit on a spare tray while the machine shoots the one before it, then swaps trays. The machine only turns the tray and raises or lowers the camera.

![What the camera sees at 6 and 37 degrees](machine-camera-view.png)

| Module | Now | Other plans to work out |
|---|---|---|
| Turntable | 14 in lift-off tray, bearing, belt drive | direct drive, worm drive |
| Camera and light | camera in the middle of a 12 in ring light; a leaning rail on the counter lifts them, a second motor tilts them to stay on the models; the foot slides closer for small units | long swing arm on the turntable (first plan, kept in `turntable.py`), hand-set stand |
| Backstop | swap-in picture panel, loose ruins and pillars in front | themes per faction, plain sheet |

Checked with `cad/machine_test.py check`: 46 parts match the CAD export, none overlap, and the moving parts touch nothing at up to 9 heights and 3 foot positions. 51.6 in long, 23 in deep, highest point 25.6 in. For twenty models the camera runs from 6 to 37 degrees at 25 to 27 in; with the foot 14 in closer it is about 13 in away and is stopped at 45 degrees. The backstop fills the picture at both ends when it is cropped to 32 degrees across. Lifting 1.5 kg takes about 0.014 Nm on a T8 screw with 2 mm pitch.

The ring light's size sets the highest angle under a 26 in shelf (camera 26 in away): 8 in ring 45 degrees, 10 in 42, 12 in 39, 14 in 36, 18 in 31. Its control box points sideways, so it adds no height.

Not done: bearings and screws, tray pins, cables, end switches, shake test of the rail, parts list.
