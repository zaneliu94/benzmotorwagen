# Benz Motorwagen 360

The 360-degree view of the Benz Patent-Motorwagen at https://zaneliu94.github.io/benzmotorwagen/, linked from
https://www.zaneliu.com/benzmotorwagen. One page, no libraries: `index.html` and the pictures in `f/`.

## How it shows the car

The car is 360 pictures, one for each degree. Nothing about what is shown is reduced: every angle, at the size the screen needs
(never less than the 1536-pixel frames the page had before). Only whole pictures are ever shown; nothing is blended.

How it moves:

- **Opening turn:** from the side view, 64 degrees back to the resting view (picture 71), in about 0.8 s. It gathers speed over
  0.45 s and is then let go, coming to rest exactly as a flung car does.
- **Drag:** the car follows the hand exactly; a drag across the stage is one turn.
- **Let go while moving:** it carries on at the hand's speed and slows as a scrolled page does: in proportion to its speed while fast
  (to a third every 320 ms), then at a steady 500 degrees a second each second, so it stops in a finite time. With one picture a
  degree, a stop that creeps shows its last pictures one at a time, which reads as stutter.
- **Arrow keys:** 8 degrees a press, 30 with Shift.

The Urban Rover 360 (`zaneliu94/urbanrover`) is the same page with its own pictures and numbers. Keep the two in step.

What makes it quick is the order in which things arrive:

1. **The first picture at once.** A tiny copy of it is inside `index.html`, so the car is on screen before anything else is fetched.
2. **The opening turn's pictures**, at full size, in the order it shows them. The turn starts as soon as they are arriving fast
   enough to stay ahead of it (well under a second on a fast connection). On a slow connection the ones still missing come small.
3. **Every angle in a small size** (a spread of angles first, then the ones between), so the car can be turned by hand almost at once.
4. **Every angle at full size**, nearest to where the car is looking first.

An angle is always drawn in the best size that has arrived for it, and the angle the car is coming to rest at jumps the queue,
so it is sharp by the time the car stops. The only time a smaller picture can be seen is while turning the car slowly by hand
during the first seconds, before that angle's full-size picture has come.

Before, the page fetched all 360 frames (67 MB) one after another and showed only a percentage until the last one was in.

| | before | now |
|---|---|---|
| car on screen | 25 s on 50 Mbps, 97 s on 9 Mbps | 0.2 s |
| car can be turned | the same | at once (every angle in by 4 s / 13 s) |
| every angle at full size | the same | 8 s / 36 s on a desktop, 7 s / 27 s on a phone |
| fetched in all | 67 MB | 39 MB on a desktop, 29 MB on a phone |

(Measured in headless Chrome with the connection throttled. Not measured on real devices.)

## The pictures

`f/<size>/<n>.webp`, n from 1 to 360. Each is the original render put on white and cut to one box (the same for all, so they line up).

| folder | picture | as wide as a whole frame of | used |
|---|---|---|---|
| `f/s` | 675×475 | 800 | first, for every angle |
| `f/m` | 972×684 | 1152 | the working size on phones |
| `f/l` | 1296×912 | 1536 (the old frames' size) | the working size on larger screens |
| `f/x` | 1620×1140 | 1920 (the renders' own size) | only the angle the car rests at, on screens that can show it |

Measured against the original renders, the `f/l` pictures are closer to them than the old JPEGs of the same size were
(40.7 dB against 36.7 dB) at well under half the bytes.

## Type and footer

The type is zaneliu.com's: the system typeface on Apple devices, Open Sans elsewhere (loaded after the page, and only fetched by
devices that use it). The footer is zaneliu.com's footer, rebuilt from measurements of the live site at widths from 320 to 1920.
If the site's footer changes, change it in `tools/template.html` (the `footer` styles and markup).

## Changing it

- The page is built from `tools/template.html` by `python3 tools/build.py` (needs Pillow). Edit the template, not `index.html`.
- The pictures are made by `python3 tools/encode.py <folder of the original renders> .` The original renders (1920×1440 PNGs with
  transparency) are in `benz3/` on the `master` branch.
- `tools/scan.py` finds the box the car occupies across all the renders, if the renders ever change.

## What was removed (it is all still in the history)

`node_modules/`, `bower_components/`, jQuery and the threesixty-slider plugin, the 360 JPEG frames in `benz3/`, the old style
sheets, the build files for the plugin, three 1500-pixel logo pictures, and the Google Analytics tag (a Universal Analytics
property, a kind Google no longer collects data for).
