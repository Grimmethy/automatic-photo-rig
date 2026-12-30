# Automatic Photo Rig

An open-source machine that photographs painted miniatures from all sides. You set a unit of up to 20 on a swap tray; the machine turns the tray and swings the camera and ring light up and down. An older plan with a rack of 27 pieces and a gantry is kept in the repo.

Status: **design.** Nothing is built or bought yet. The movement is worked out and tested in the 3D model; holes, screws and wiring are not designed yet.

![The current design, lit by its own ring light](docs/photo-machine.png)

[Watch it move](docs/bent-arm-lit.mp4): the tray turns, the arm swings and slides, and the cutout shows what the camera sees.

In a small work room, tucked into the corner of a counter under a shelf:

![The machine in the corner of a work room](docs/room-corner.png)

![The whole room](docs/room.png)

All pictures are drawn from the 3D model with [cadforge](https://github.com/Grimmethy/cadforge).

This is the master repo: requirements, decisions, the options list, the bill of materials, the 3D model and a page for each piece. Shared tools live in the repos named in `repos.yaml`.

| Doc | What it holds |
|---|---|
| `docs/modules/` | The machine in modules, with several plans for each; the gantry first |
| `docs/parts/` | One page per piece: made parts, bought parts and assembly |
| `docs/requirements.md` | What the machine must do |
| `docs/decisions.md` | Settled and open decisions, with dates |
| `docs/architecture.md` | How the machine works, with the numbers behind it |
| `docs/machine.md` | The main design: turntable, bent camera arm with ring light, decorated backstop |
| `docs/testing.md` | Tests done in the computer before anything is built, shake test included |
| `docs/plan-2026-06.md` | The first plan, a turntable with fixed camera and lights, kept in full |
| `options/options.yaml` | Every part and the candidate products for it |
| `bom/` | Bill of materials, in the `bomforge` format |
| `cad/rig.py` | The one source of every size; running it checks for collisions |
| `cad/rig.step` | The whole machine, for other CAD programs |

## Working on it

```
python3 cad/rig.py            # checks, numbers, PartCAD package
python3 cad/pages.py          # rewrites docs/parts (needs Pillow)
python3 -m unittest tests/test_rig.py
```

Change a size in `cad/rig.py`, never in a page.
