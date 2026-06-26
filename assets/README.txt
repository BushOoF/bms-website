BMS Smart Home — intro media
============================

preview.mp4          The cinematic background video shown on the intro screen.
preview-poster.jpg   A still frame used as the poster / animated fallback.

These were generated as a tasteful placeholder from the site's own background
image (a slow "Ken Burns" zoom).

To use YOUR Figma design as the intro:
  1. Open the Figma Make prototype and play it.
  2. Screen-record the preview (or use Figma's export / a screen recorder).
  3. Save the recording as:   assets/preview.mp4
     (16:9, H.264/MP4, ~10-20s, ideally a loop, kept small e.g. < 10 MB)
  4. Optionally update the poster:
       ffmpeg -i assets/preview.mp4 -frames:v 1 -q:v 3 assets/preview-poster.jpg

No code changes are needed — index.html already points at these files, and the
site falls back to the animated poster automatically if the video is missing.
