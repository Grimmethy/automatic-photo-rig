# Testing before building

| Test | Tells us | State |
|---|---|---|
| Fit and reach | nothing collides, parked or moving | done, `cad/rig.py` |
| Shake | sway, settling, what a model on the tile feels | first run done, `cad/shake.py` |
| Bending | how far mast, prongs and plates bend under load | done by hand for mast, prongs and beam; plates and brackets to do |
| Formation and camera angle | how much the models hide each other through a full turn | done with stand-in figurines, `cad/formation_test.py` |
| Tolerances | does the fork still fit when each part is a little off | to do, before parts are cut |
| Tip and bump | what happens when a tile catches on a ledge | to do |
| Full cycle | rack to turntable and back with real motor steps, and how long a full rack takes | to do |
| Control dry run | the motor program on an Arduino with nothing attached | to do |

## First shake test, travel, fork at the top with a full load

![Shake test](shake.png)

| Build | Natural shake | Sway, plain start | Sway, eased start |
|---|---|---|---|
| Loose | 5 Hz | 1.05 mm | 0.78 mm |
| Normal | 8 Hz | 0.44 mm | 0.24 mm |
| Stiff | 12 Hz | 0.18 mm | 0.11 mm |

That was the first frame with 0.9 kg. The stronger frame, normal build and plain start: 0.21 mm with 0.9 kg, 0.29 mm with 2.7 kg, 0.40 mm with 5 kg.

At 0.5 m/s2. The fork has 1.3 mm of room. The shaking about doubles what the piece feels, to 1.0 m/s2; a thin model tips at about 2.0. At twice that acceleration, with a plain start, it reaches the tipping point.

A stiffer belt or carriage helps more than a thicker mast. The stiffness of belt, wheels and joints is estimated, so the test covers a loose, a normal and a stiff build. The first real part gets a tap test (a phone's motion sensor is enough) and the measured number replaces the estimate.

## Formation and camera angle

![Formations](formations.png)

Four stand-in figurines (rifle, sword and shield, heavy gun, banner) on 32 mm bases, in CAD, photographed by a virtual camera at 16 turns of the table. The number is how much of the most hidden figurine is seen in a typical view.

| Formation | Circle | 5 deg | 15 | 25 | 35 | 45 | 55 |
|---|---|---|---|---|---|---|---|
| 5, staggered lines | 4.6 in | 28% | 42% | 54% | 66% | 81% | 92% |
| 5, ring | 5.6 in | 40% | 66% | 88% | 100% | 100% | 100% |
| 10, staggered lines | 8.1 in | 8% | 30% | 49% | 66% | 81% | 90% |
| 10, ring | 8.3 in | 17% | 45% | 78% | 93% | 100% | 100% |
| 20, staggered lines | 10.7 in | 4% | 25% | 47% | 62% | 76% | 85% |
| 20, ring | 13.1 in | 10% | 41% | 65% | 79% | 93% | 98% |

A tall banner or shield still hides a neighbour in single views (5 in a ring at 35 deg: 46% in the worst view), so the worst views are skipped, not the angle changed. The lens angle (38 deg across) is assumed. To run: export `u5-ring` in `cad/figures` with PartCAD, then `python cad/formation_test.py run u5-ring u10-ring`.

Twenty in two rings with room between them (7 inside, 13 outside, 13.5 in): 89% at 35 deg, 99% at 45. `cad/carousel.py` renders a turning preview of any formation.
