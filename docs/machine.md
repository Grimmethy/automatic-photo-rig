# The machine: one turntable, swap trays, bent camera arm with ring light, decorated backstop

The main design since 2026-12-29. The rack and gantry (`cad/rig.py`) stay as a parked plan for shooting a big batch alone.

![Machine](machine.png)

A person arranges a unit on a spare tray while the machine shoots the one before it, then swaps trays. The machine only turns the tray and swings the camera up or down: two motors.

[The rig moving, seen from one side round to the other](bent-arm-showcase.mp4) (drawn by `cad/showcase.py`)

![What the camera sees at 25 degrees, edges cropped](machine-camera-view.png)

| Module | Now | Other plans to work out |
|---|---|---|
| Turntable | 14 in lift-off tray, bearing, belt drive | direct drive, worm drive |
| Camera and light | an arm that pivots beside the tray, level with the models, and bends round to the front; the camera sits low in a 12 in ring light that is turned 45 degrees, so its control box and screw are at the lower corner next to the arm | camera rail beside the tray (`RIG_PLAN=rail`, [picture](machine-rail-plan.png)), long swing arm, hand-set stand |
| Backstop | swap-in picture panel, loose ruins and pillars in front | themes per faction, plain sheet |

## Bent arm (in use)

The pivot is level with the middle of the models, so the camera stays aimed at them at every angle and every arm length. For twenty models it sits 19 in away, and one crop, about 41 degrees across, fits every angle.

The arm is two flat bars, 1 1/2 x 1/4 in, standing on edge. The outer bar has a groove, the inner bar two bolt holes 4 in apart; two carriage bolts with lock washers and wingnuts hold them. The bar under the camera has its own groove to centre the camera sideways.

| Camera distance | Longest it gets, working | Highest at 45 degrees | Highest on the way to folded |
|---|---|---|---|
| 13 in | 28 in | 20.2 in | 20.6 in |
| 16 in | 31 in | 22.3 in | 23.3 in |
| 19 in | 34 in | 24.4 in | 26.0 in |
| 21 in | 36 in | 25.8 in | 27.8 in |

The backstop is 24.5 in high. Folded straight up the rig is 21.6 in long; slide the arm in to 16 in first when there is a shelf 26 in above the counter.

![Short, for five models](machine-short.png) ![Folded over the tray](machine-folded.png)

Checked with `cad/machine_test.py bend 13` (16, 19, 21): 46 parts match the CAD export, none overlap, and the arm touches nothing at every 5 degrees from 5 to 90 at all four lengths. In the video the arm slides from 19 to 14 in and back; on the real arm that is set by hand. The arm motor carries the weight of the arm, light and camera; a worm gear is planned so that it does not drop when the power is off.

## Camera rail (other plan)

A leaning rail lifts the camera and light, a second motor tilts them, and the foot slides up to 6 in closer. 46 parts, no contact at up to 9 heights and 3 foot positions, 38.6 in long, 7 to 45 degrees. The camera is an inch closer halfway up, so the crop has to follow it (41 to 44 degrees across). [Moving, next to its camera view](machine-moving.mp4) (drawn by `cad/animate.py`).

## The camera

A 4K webcam with a 73 degree view (maker's figure, taken as corner to corner: about 65 degrees across). The raw picture sees past the backstop, so the sides are cropped.

Not done: bearings and screws, tray pins, cables, end switches, weights, arm gear, shake and sag test of the arm, inch marks, parts list.

## Light from the ring

![The rig lit by its ring light](ring-light-rig.png)

[The rig moving, lit by its own ring](bent-arm-lit.mp4) (drawn by `cad/showcase_lit.py`). A flat glossy face that points straight at the camera flares white for a moment; it covered at most 0.3% of the camera's view, in 3 of 150 frames over 0.2%.

`cad/light.py` draws what the camera sees with the ring as the main light: 24 small lights round the ring, each with its own shadows, shine on glossy paint, and a little even light. The drawing itself is done by `ring_light` in [cadforge](https://github.com/Grimmethy/cadforge) (numpy only); clone it beside this repo. Odd-numbered models are glossy, even ones matte.

It was checked against Blender (`cad/blend_light.py`), same scene and same camera:

![Blender on the left, light.py on the right](ring-light-compare.png)

| | camera at 25 degrees | camera at 10 degrees |
|---|---|---|
| average brightness against Blender | +1% | +1% |
| pixels within 10% of Blender | 86% | 81% |
| pixels within 20% of Blender | 95% | 94% |

The rest is mostly edges, shadow borders, and light that bounces from one surface to another, which `light.py` leaves out. The strength of the real ring light is a guess, so read the pictures for where shadows and reflections fall, not for how bright they are.
