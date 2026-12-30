# How it works

It works like the crane in an automatic warehouse.

1. **Travel.** The rack faces the person and is open on both sides. Behind it, at the wall, a carriage runs along two floor rails, pulled by a belt. It carries an upright mast, and a beam overhead keeps the mast from leaning.
2. **Lift.** A screw moves the fork up and down the mast.
3. **Fork.** Two prongs slide under a tile, lift it a quarter of an inch, and pull it out.
4. **Turntable.** The fork sets the tile on a hub that is narrow enough to stand between the prongs. The hub turns the piece for each photo. The whole turntable rests on a weight sensor.
5. **Back.** The fork returns the tile to its place.

## Numbers

Worked out in `cad/rig.py`; to be measured again on the real machine.

| | |
|---|---|
| Full travel | 62 in in about 8 s |
| Full lift | 15 in in about 19 s |
| Hardest motor job | 0.08 Nm; a common size 17 motor holds about 0.4 Nm |
| Prong droop with 2.7 kg | 0.2 mm |
| Room for the fork when it goes under a tile | 0.05 in (1.3 mm) |
| Speeding up | 0.5 m/s2; a tall thin model tips at about 2 m/s2 |

The model checks each of the 27 places and the turntable, with the arm lowered, lifted and pushed out, and the drive along the track at each height.
