# Testing before building

| Test | Tells us | State |
|---|---|---|
| Fit and reach | nothing collides, parked or moving | done, `cad/rig.py` |
| Shake | sway, settling, what a model on the tile feels | first run done, `cad/shake.py` |
| Bending | how far mast, prongs and plates bend under load | done by hand for mast, prongs and beam; plates and brackets to do |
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
