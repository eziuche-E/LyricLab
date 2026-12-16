# Learning from our work · Snowfall

[Open the local viewer](index.html) in a browser. Use the Globe button to compare the same beat, then advance each player independently. The group player checks drift periodically. For exact frame IDs use the strips and CSVs. Stills use the nearest frame to the labeled time, so V3 at 3.25 s rounds to frame 98 while browser playback can display 97.

| Cut | Sound preview | Every decoded frame | Measurements |
|---|---|---|---|
| 10 s · 24 fps | [V1](preview-1.mp4) | [240](strip-1.jpg) | [CSV](frames-1.csv) |
| 20 s · 24 fps | [V2](preview-2.mp4) | [480](strip-2.jpg) | [CSV](frames-2.csv) |
| 65 s · 30 fps | [V3](preview-3.mp4) | [1,950](strip-3.jpg) | [CSV](frames-3.csv) |

Each strip runs left to right with one second per row. Read the original film's clock from zero. The CSVs measure luma, mean absolute grayscale change and median optical flow on a 160-pixel square proxy, in pixels per second. Differences include cuts, moving type and moving subjects. They do not isolate camera speed. These are automated measurements of every frame, with focused visual and audio review at selected moments.

## Feedback from the creator

Keep the falling snow. Give the girl a role in the story. Show the singer alone and crying when he questions himself. The 20-second version still missed the reference style. The request for a longer cut followed the reference study. No final preference for V3 has been recorded.

## Where the versions differ

![Three versions at one, three and a quarter, five and eight seconds](versions.jpg)

- At 1 s, V3 anchors the words to the arch. Check if the smaller letters remain legible on a phone.
- At 3.25 s, V1 looks at her, V2 shows him alone, V3 turns their meeting into a keepsake. Keep the couple centered through the change of scale to make the connection easier to follow.
- At 5 s, V2 gives the tears the most space. V3 keeps the globe visible, but the moon competes with the lettering. Try moving the moon and holding the close-up another beat.
- At 8 s, the same heart exchange survives in all three. Test the scarf changing hands so its later appearance underwater has a clear cause.

## What the references do differently

![Reference pairs on the left and our 65-second version on the right](comparison.jpg)

1. **Scale** · Ref 11, frames 401–452. A centered heart survives the pullback. In V3, step through frames 80–105 to see how the couple jumps across the cut. Match positions before beginning the pullback.
2. **Reading time** · Ref 05, frames 195–214. A letter becomes a doorway after it has been read. V3 frame 387 shows part of the ship lettering hidden. Move the letters ahead of the projecting hull, check from the moving camera, then let the rail wipe the shot.
3. **Reveal** · Ref 07, frames 496–544. The full heart emerges in 1.6 seconds between these selected stills. The V3 stills span 7.5 seconds. Test a faster rise with an unobstructed hold on the final shape. These intervals describe the pictures shown, not precise shot boundaries.

## Maintaining the study

The three 320px mono study previews retain the frame counts of the original exports. Keep this material local unless sharing is cleared. Original filenames and SHA-256 hashes are in [versions.json](versions.json). Reference IDs map to [the catalog](../catalog.json). To regenerate, run python learning/compare.py from LyricLab with the study dependencies, original files in ../Snowfall, reference files in source, and FFmpeg on PATH or its executable path in FFMPEG. This script replaces the study outputs. For the next version, append a dated feedback entry with the time, observed problem, proposed change and verdict.

## Red Tide · 17-second environment study

[Study preview with sound](preview-tide.mp4) · [Six moments](tide.jpg) · [510 frames at 30 fps](tide-strip.jpg)

The user wants background activity that follows the mood, including intentional emptiness. Improve character construction, body movement and water. This test uses seconds 41.68–58.68 of the supplied recording.

- Frames 22 and 134. Watch the eyes, hands and shoulders first. The harbor, gulls and fish should reward a second viewing. Place lettering clear of both the foreground silhouette and bright flames.
- Frame 264. Release fingers before separating arms. Keep a colored thread in the gap to bridge the cut into the water.
- Frames 317 and 388. Let the scarf become a school of fish. Increase the size and contrast until individual bodies read on a phone. Watch for overlap with the face.
- Frame 479. Use the same space with less activity to communicate isolation. Review the change with the music muted before adding more decoration.

This is a separate study, not an aligned fourth opening. No user verdict yet.
