# Tonight's Solar System

A fly-through of the solar system as it is right now, in one HTML file.

**Live:** https://toys.paperhurts.com/orrery/

## What it does

- **Real positions.** The planets and the Moon sit where they are at the date shown, at true size and true distance. Earth has its real coastlines and is turned to the Sun the way it is at that minute.
- **Flying.** Drag to look, pinch to zoom, tap a name to fly there, or hold Thrust and steer. Autopilot reports its speed in multiples of light speed.
- **Light distance.** Every world in view is tagged with how long light takes to reach you from it. Each trip gives the gap in distance, light-time, and light-years.
- **Time.** Tap the clock for a date picker, a speed slider (one year per second, in either direction), and jumps to a few events.
- **Eclipses.** Worlds cast shadows on each other, so solar and lunar eclipses happen on the right dates, and Jupiter's moons drop shadows on its clouds.
- **Ambient.** `?ambient` in the address, or the Ambient button, clears the screen and tours by itself: a minute or so at each world, turning slowly round it, then an unhurried flight to the next, with only the world's name coming up as it arrives. Tap for the music; double-tap, or Escape, brings the instruments back. The screen is kept awake while it runs.
- **Music.** Each world drones on its own orbital period, raised by whole octaves until it can be heard. Earth's year is 136.1 Hz, 32 octaves up. Tuned in just intonation.

## How it works

Everything is drawn by one fragment shader on a full-screen triangle (WebGL 2). Each body reaches the shader as a unit direction plus a distance from the camera, computed in double precision in JavaScript, so a moon 2,000 km across stays sharp at 30 AU from the Sun. Orbit outlines are a second pass of line loops. There is no build step and no dependency: open `index.html`.

## Accuracy

| Thing | Source | How good |
| --- | --- | --- |
| Planets | JPL approximate Keplerian elements (Standish), valid 1800 to 2050 | Arcminutes |
| Moon | Leading terms of ELP-2000/82 as tabulated by Meeus, *Astronomical Algorithms* ch. 47 | Puts the shadow axis within about half a degree of the published track for the 2017, 2024 and 2026 solar eclipses |
| Earth's rotation | Earth Rotation Angle | Sub-solar point within a fraction of a degree |
| Earth's coastlines | 1024 x 512 land mask built from the `global-land-mask` package (`tools/mkland.py`) | About 40 km per cell |
| Moons of Jupiter and Saturn | Circular orbits at the right distance and period | Position along the orbit is approximate |
| Every other surface | Procedural | Not a map |

Dates outside 1800 to 2050 are clamped, because the planetary elements stop being trustworthy there.

## Known limits

- Tested in headless Chrome at phone size. Frame rate on a real phone is unmeasured; the renderer lowers its resolution if frames run slow.
- On an iPhone, the ringer switch on silent mutes the music.

## Publishing

Merging to `main` does not publish by itself. The toys site rebuilds daily and picks up `main` then; to
publish now, run:

```
gh workflow run deploy.yml -R paperhurts/toys
```
