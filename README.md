# THE LAST TRAIN
### Two Beats

An unofficial animated fan film. Miles and Gwen have one second to catch a falling Brooklyn subway train. When the rain stops in midair, the A arrives. Miles finds Uncle Aaron beside a seat he saved for him. What Aaron taught him on a neighborhood court will determine what happens to the people on the other train.

The wide cut runs 2 minutes 54 seconds, with 4,176 frames at 24 fps. The vertical story edit runs 60 seconds. The widescreen teaser runs 15 seconds. The animation includes rapid cuts and brief flashes.

## Editorial map

| Time | Beat | Source |
| --- | --- | --- |
| 0–16.25 | Reflection in the lens, the child’s question, the broken track, Miles’s promise and Gwen’s snapped web | wet.inc, night.py and rush.py |
| 16.25–31 | The rain freezes and another train arrives | metro.py |
| 31–39.25 | A view from the carriage shows the other train with one second left | second.py |
| 39.25–54 | Miles recognizes Aaron and takes off his mask | reunion.py, second.py |
| 54–57.75 | They joke about how tall Miles has grown | beats.py |
| 57.75–60.125 | Aaron reminds Miles of a shot he took at age nine | summer.py |
| 60.125–68.5 | On a summer afternoon Miles learns the rhythm. The basketball gives way to Aaron’s memorial | summer.py |
| 68.5–75.42 | Back in the carriage Miles lowers the photo. Aaron pats the seat | summer.py, together.py, reunion.py |
| 75.42–82.875 | Miles leans in and asks for one more stop | together.py |
| 82.875–114 | A call for help, two taps across time and the last goodbye | together.py, reunion.py |
| 114–120.5 | Fall through the doorway | dive.py |
| 120.5–130.5 | Ink, spray paint, crayon, broken glass and Brooklyn | worlds.py |
| 130.5–151.5 | Fractured coupling, failed catch, two beats and the net | refrain.py |
| 151.5–174 | The child’s answer, the reflection, the headphones and the title | refrain.py and dive.py |

## The photograph

Miles carries the same photograph into and out of the memory. The jersey, high sun and perforated edges belong to the past. When the picture drops, the amber moving carriage surrounds him again. Two taps in the compartment bring the lesson back in a split screen. The same rhythm lets Miles act when time restarts outside. The empty seat keeps the photograph and headphones after Aaron’s final line. The last 2.3 seconds of the seat have just a trace of room tone.

## Making the film

The actors are procedural 3D figures. Their mesh generation, materials, projected joint chains, depth buffering and shading are in prism.cpp and family.h. Expressions, breath, eye movements and poses are controlled in talent.py and choreo.py. The sets combine procedural projection with layered Cairo drawings. The closing compartment and headset were modeled and lit by carriage.py in Blender, then rendered to the transparent bench.png plate. The final scene moves sunlight and scenery behind and over the plate. Ink, halftones, small color offsets and bloom are applied in screen.cpp. The major transitions, title and panels are drawn in code. The reference material informed the fan characters. No frames or sound from a trailer are in the edit.

The score is voice and environment only. The original English a cappella song uses the phoneme and pitch score in voices.py. The speaking cast is synthesized locally in castvoice.py. The read curves in direct.py guide the pace, pitch and intensity of the reunion. The graphics sample performance.json and shapes.json to animate the faces. The 40 cues use Flite RMS for Aaron, AWB for Miles and SLT in separate registers for Gwen and the child. The four treatments use different timing, vocal effort, pitch curves, breath levels and reflections. The performers are synthetic voices and do not imitate the film cast. The mouth movement is an approximation. Unmasked close-ups use the measured speech envelope and spectral balance to approximate opening and lip rounding, while the masked performances use lens and head movement.

The three 24-bit FLAC stems in audio/ are synchronized from frame zero. Vocal is at 24 kHz, effects and dialogue at 48 kHz. Keep their original rates on import. The speaker mix lowers the singing and background effects before each line. The master has two selectable English subtitle streams. One follows the lyrics, leaving the dialogue to the comic lettering. The second includes speaker labels, dialogue and lyrics. The two .srt files can also be used separately.

To revoice a character, use cues.json for the starts and ends in seconds. Export the replacement as a 174-second, stereo 48 kHz floating-point WAV named dialogue.wav, then call `python -c 'import effects as e; e.finish()'` and `bash master.sh` in a built project. This preserves the existing mouth animation. Run the sound and graphics stages again if changing the timing of a synthetic performance.

The reel uses a second camera and two simultaneous exposures for many shots. boards.py contains the source and output timings. vertical.py composites the panels and reletters them for a phone. trailer.py and remix.py handle the separate teaser edit and short sound mixes.

## Rebuild

Use Linux with Bash, GNU C++17, Python 3.11–3.13, Pycairo, NumPy, SciPy, FFmpeg with libx264, AAC, FLAC and both the Flite and Rubber Band filters, and Fontconfig with Oswald, Barlow Condensed and Caveat. The tested build used a CPU renderer and Blender 4.3.2. Use a machine with about 10 GB RAM and several GB of free disk space. Blender is optional when using the bundled bench.png.

Run from a fresh extracted directory.

```bash
bash build.sh
```

To use different Python installs for the graphics and sound code, or rebuild the compartment with Blender, run the following command.

```bash
VIDEO_PYTHON=/usr/bin/python3 SOUND_PYTHON=python REBUILD_BENCH=1 bash build.sh
```

For a fast still preview, run the following commands before a full build.

```bash
mkdir -p still
bash compile
python3 proof.py 0.25 2.5 4 5.7 7.25 10.125 13.9 34.5 58.9 62 66.2 67.8 69.5 78.5 82.2 104.2 112.5 149.25 169.3
```

To change a shot after the full render, each segment contains two seconds. For example, run `python3 pickups.py 69 70` and then `bash master.sh` to replace seconds 138–142. To regenerate the social cuts after changes, run the last four commands of build.sh. The teaser uses pickup_teaser.py to redraw one shot with its shortened line. The current cover is rendered by portrait.sh. The earlier ensemble sheet and two alternate covers are included for reference. The compiled shared libraries are rebuilt locally. Font substitutions, compiler settings and platform differences may cause small rendering changes.

This is independent fan work. The characters belong to their respective rights holders.
