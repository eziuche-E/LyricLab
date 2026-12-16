# LyricLab

A shared notebook for making songs feel like places you can travel through.

**Start with [the field notes](FIELDNOTES.md)**, then [the Snowfall storyboard](SNOWFALL.md). Open [review.html](review.html) in a browser on this computer. Choose 11, enter 401 and step right through 452. Then try 07 at 460 and 05 at 174. The small decoded image is authoritative if the browser seek lags.

## Study 001 · December 16, 2026

12 files from drive-download-20261216T220104Z-1-001.zip. 16,389 decoded frames at 30 fps, 546.3 seconds of video including credits, repeated material and app endings. Ten square, two portrait. IDs follow sorted filename order on first import. [Catalog](catalog.json) records SHA-256, dimensions, frame count, and time base.

All decoded frames were checked in presentation order against the stream count and the 30 fps timestamp grid. All were included in thumbnail sequences and measured. Close visual reading and listening focused on selected passages. These are observations and working hypotheses, not full-resolution annotations of 16,389 images or model training.

## Add a batch

Keep original MP4s in source/ with distinct filenames. Keep old files there too. Source videos, rendered thumbnails and temporary files stay local. On a fresh checkout restore the matching originals before generating the viewer. Run from this directory with Python 3.12.

    python -m pip install -r requirements.txt
    python study.py
    python verify.py

The current importer handles the studied format of 30 fps constant-rate MP4s with indexed video and audio. It stops on an unexpected rate, count or timestamp. Inspect exceptions before generalizing to other formats. Existing hashes retain IDs. To regenerate local sheets for a clip remove its local/ID.jpg overview and rerun. Optional detail.py and inspect_moves.py generate study 001 comparisons. Open review.html after verification. Inspect the end of the last page for each new clip. Blank cells beyond its count are padding.

Add observations to FIELDNOTES.md with ID, inclusive frame interval, visible action, sound cue if checked, and an original production idea. Record corrections and user choices in DECISIONS.md. Review the diff and commit each batch separately. Keep media out of commits.

## Reading frames/ID.csv

Zero-based display frame, source PTS, seconds, grayscale mean, mean absolute grayscale difference from previous frame, median horizontal and vertical flow, median flow magnitude, median radial expansion, audio level. Optical flow uses Farneback on 120px-wide proxies, sampled every four pixels. Units are proxy pixels per frame, positive right/down. Expansion is a fractional radial estimate about center. Audio is the maximum decoded audio-block RMS assigned by nearest block start, zero when no block maps there. These proxies cannot establish musical beats, exact camera travel, or cuts. Fast letters, flashes and moving characters also change them. No frame was discarded for being static.

## Repository scope

Keep only lessons, feedback, reusable creative rules, analysis tools and evidence needed to study a technique. Include selected stills or short audio excerpts when they help explain a specific lesson. Document the source and time range. Keep production scripts, renders, full songs and raw video archives outside version control.

## Learning from our work

[Compare the three Snowfall versions](learning/README.md) or [open the synchronized viewer](learning/index.html). Compact review copies with sound and selected reference stills are included for this study. Full exports and production code remain outside the current tree.
