# Automatic Photo Rig
### Screaming Goat Collectibles — Miniature Photography & Identification System

---

## Overview

The Automatic Photo Rig is a fully automated photography and identification system for Screaming Goat Collectibles miniatures. Once a miniature is placed on the rig, the system takes over entirely — rotating the figure, capturing photos from multiple angles across three distinct shooting modes, and running an AI identification pass to recognise the miniature and log it. The operator's only responsibilities are placing the miniature on the turntable at the start and bagging it at the end.

---

## Operator Workflow

1. Select shooting mode (Detail, Exhibition, or Epic)
2. If using Epic mode, swap in the decorated backdrop and floor panel
3. Place miniature on the turntable
4. Start the rig (single command or button)
5. The system handles everything automatically
6. Collect the bagged miniature when the rig signals completion

---

## Shooting Modes

The rig supports three shooting modes, each producing a distinct style of photo:

### Detail
- **Background:** White
- **Camera:** Close-up position on the rail, zoomed in
- **Purpose:** High-resolution product shots showing paint quality and fine detail
- **Lighting:** Full diffused illumination, no shadows

### Exhibition
- **Background:** White
- **Camera:** Mid-range position on the rail, standard zoom
- **Purpose:** Clean full-figure shots suitable for listings and catalogue use
- **Lighting:** Full diffused illumination, no shadows

### Epic
- **Background:** Decorated themed backdrop and floor panel (manually swapped in by operator)
- **Camera:** Mid-range to wide position, standard zoom
- **Purpose:** Atmospheric presentation shots for promotional or display use
- **Lighting:** Adjustable — diffusers removed for more dramatic light and shadow

---

## What the Rig Does

1. **Rotates** the miniature on a motorised turntable through a full 360°, stopping at set intervals to capture photos from multiple angles
2. **Captures** a high-resolution photo at each position using a USB camera with autofocus and zoom, at the settings for the selected mode
3. **Identifies** the miniature using an AI vision program, matching it against known inventory (Gravelord Sorted.xlsx)
4. **Logs** the result — linking the captured photos to the correct inventory entry
5. **Signals completion** so the operator knows the miniature is ready to bag

---

## Gantry Design

The gantry is a custom-built frame constructed from **aluminium extrusion profile (2020 or 2040)** — modular, reconfigurable, and widely available. It surrounds the turntable and provides fixed mounting points for the camera and lights.

### Frame Layout

```
        [ Camera Rail ]
              |
 [Light]  [Overhead Arm]  [Light]
    |           |              |
    |      [ Backdrop ]        |
    |           |              |
    +------[ Turntable ]-------+
              |
         [ Base Plate ]
```

### Camera Mounting
- Camera slides on a **vertical rail** on the overhead arm
- Three **marked and lockable positions** correspond to Detail, Exhibition, and Epic modes
- Fine zoom and focus adjustment handled in software via gPhoto2
- Camera attaches via standard **1/4"-20 screw mount**

### Lighting
- Two **LED panel lights** on articulating arms, positioned left and right of the turntable
- Optional overhead fill light on the crossbar
- **Diffuser panels** clip onto the light arms for white background modes (Detail, Exhibition)
- Diffusers are removed for Epic mode to allow directional, dramatic lighting

### Backdrop System
- **Slide-in panel tracks** built into the back uprights of the frame
- **White acrylic or foam board** panel and floor piece for Detail and Exhibition modes
- **Decorated backdrop panel and floor tile** slide in for Epic mode — operator swaps these manually between sessions
- Floor piece sits on the turntable base and lifts out without tools

---

## Component Parts

### Hardware

| Component | Purpose | Key Requirements |
|---|---|---|
| **USB Camera** | Captures high-resolution photos | Autofocus, 10MP+ resolution, optical zoom, 1/4" screw mount, USB connection |
| **Motorised Turntable** | Rotates miniature to each angle | USB or serial controlled, precise step positioning |
| **Aluminium Extrusion Frame** | Supports camera, lights, and backdrop | 2020 or 2040 profile, with corner brackets and slide-in track channels |
| **LED Panel Lights (x2)** | Illuminate the miniature | Adjustable arms, diffuser-compatible, consistent colour temperature |
| **Diffuser Panels** | Soften light for white background modes | Clip-on or slide-in, sized to cover LED panels |
| **Backdrop Panels** | Provide shooting backgrounds | White acrylic/foam board + decorated panel, slide-in format |
| **Floor Pieces** | Provide shooting surface on turntable | White base + decorated floor tile, lift-out format |
| **Camera Vertical Rail** | Allows camera repositioning for each mode | Compatible with extrusion frame, lockable at three positions |
| **Linux Computer** | Controls all components and runs the software | The Claude-enabled machine this rig is connected to |

### Software

| Component | Purpose |
|---|---|
| **gPhoto2** | Controls the USB camera — triggers captures, adjusts zoom and focus per mode |
| **Turntable Control Script** | Sends rotation commands to the turntable over USB/serial |
| **AI Identification Program** | Analyses captured photos using Claude's vision API to identify the miniature |
| **Inventory Matcher** | Compares identification result against Gravelord Sorted.xlsx to find the correct entry |
| **Orchestration Script** | Ties everything together — coordinates mode settings, rotation, capture, identification, and logging |

---

## System Architecture

```
Operator selects mode + places mini
              |
              v
      Orchestration Script
              |
              |-- Apply mode settings (camera position, zoom, lighting)
              |
              |-- Turntable Control --> Rotate to position
              |-- gPhoto2 -----------> Capture photo
              |        (repeats for each angle)
              |
              |-- AI Vision (Claude API) --> Identify miniature
              |-- Inventory Matcher ------> Match to Gravelord Sorted.xlsx
              |-- Logger -----------------> Save photos + update inventory record
              |
              v
    Signal completion --> Operator bags miniature
```

---

## Planned Angle Positions

To be determined based on turntable resolution and miniature size. Default starting point:
- 0° (front)
- 45°
- 90°
- 135°
- 180° (rear)
- 225°
- 270°
- 315°

---

## Notes

- The rig is connected directly to the Claude-enabled Linux machine, allowing Claude to control the camera, turntable, and identification pipeline in real time
- Camera selection is pending — see camera requirements in the Hardware table above
- Turntable model is pending selection — must support USB or serial control from Linux
- Epic mode backdrop and floor panels are operator-swapped — no automation required for background changes

## License

MIT, see `LICENSE`.
