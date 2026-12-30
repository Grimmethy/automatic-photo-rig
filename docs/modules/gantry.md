# Gantry plans

The gantry is four smaller modules: **travel**, **lift**, **fork** and **control**. Any row of one table can be combined with any row of another. State: options, nothing chosen or bought. Prices are not looked up yet.

## Travel: along the rack, 62 in
| Plan | How | For | Against |
|---|---|---|---|
| T1 Wheels on profile | V-wheels on 2040 aluminium profile lying on the counter, belt | cheap, standard parts, forgives an uneven counter | about 1/4 in less height for the pieces; wheels wear |
| T2 Linear rail | 12 mm rail on a flat board, belt | stiffest and lowest | long rail, needs a flat base, dust |
| T3 Printed rack and gear | gear on the carriage runs along printed teeth | any length from short prints, no belt | noisy, much printing, joints must line up |

## Lift: up the mast, 15 in
| Plan | How | For | Against |
|---|---|---|---|
| L1 Fine screw | 8 mm screw, 2 mm per turn | holds when the power goes off | slow, about 19 s for the full height |
| L2 Fast screw | 8 mm screw, 8 mm per turn | about 5 s | may sink without power, needs a test |
| L3 Belt and counterweight | belt over the top, weight behind the mast | fast and quiet | more parts, the balance changes with each piece |

## Fork: into the rack, 5.5 in
| Plan | How | For | Against |
|---|---|---|---|
| F1 Belt | prongs on a short rail, belt loop | smooth, worked out in the model | needs a belt tightener in a tight spot |
| F2 Rack and gear | same prongs and rail, printed teeth and a gear on the motor | fewer parts, easy to print | a little play |
| F3 Hook | a hook pulls the tile onto a shelf | simplest | the tile slides and jolts, a thin model can fall |

## Control
| Plan | How | For | Against |
|---|---|---|---|
| C1 Arduino Uno, CNC shield, GRBL | three motors: travel, lift, fork. The turntable gets its own Arduino | each module is tested alone, common parts | two boards |
| C2 Arduino Mega, RAMPS, grbl-Mega-5X | all four motors on one board | one board and one program | modules depend on each other, more setup |
| C3 ESP32 board, FluidNC | settings in a file, network control | newest, actively developed | not an Arduino Uno or Mega |

## Three complete plans
| Plan | Parts | When |
|---|---|---|
| **A Workshop (suggested)** | T1, L1, F2, C1 | cheap, uses Arduino parts, safe without power |
| B Precise | T2, L1, F1, C2 | if wheels turn out too loose in a test |
| C Quick | T2, L2, F1, C3 | if waiting for the gantry ever becomes the slow part |

The rail for the fork and the rail for the lift are short, so they stay linear rails in every plan.

## Test order
1. Fork alone on a table: pick up and set down one loaded tile 100 times.
2. Lift with the fork: the same at three heights, and pull the power plug with a load up.
3. Travel with everything on it: stop within 0.5 mm of the same place, again and again.
