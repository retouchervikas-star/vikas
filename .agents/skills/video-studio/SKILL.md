---
name: video-studio
description: Create image-to-video shots, cinematic edits, product ads and Instagram reels, key solid backgrounds and grade video. Use for video editing, animation and batch exports.
---

# Video Studio

Run from the repository root with Python 3.9+ and FFmpeg with libx264 on PATH. Set V to .agents/skills/video-studio/scripts/video.py or use that path directly. Use new output filenames. All helper outputs are silent and limited to six seconds by default. Set --seconds to the desired duration, checking source length first. Use square-pixel SDR sources. Keep private footage out of Git.

## Image to video

For AI motion, use the user's chosen available image-to-video model only with explicit instructions to use it. Supply the original as first frame. Describe one camera move, subject motion and locked features. For products lock label lettering, silhouette, reflections and proportions. Inspect first, middle and last frames for drift. If unavailable explain and offer local camera motion. For local movement run `python "$V" photo still.jpg shot.mp4 --seconds 5`. Allow 4 percent edge clearance for zoom.

## Cinematic edit

Trim the intended shot first. Run `python "$V" cinema shot.mp4 cut.mp4 --seconds 5` for a landscape fit, gentle contrast and fades. Match duration to actual clip for the closing fade. For sequences, cut on action and apply fades to the assembled sequence only.

## Product advertising

Use an opaque white-background packshot. Run `python "$V" ad pack.jpg hero.mp4`. Check for edge seams and readable labels. For a campaign sequence follow the hero with a supplied detail shot and approved call to action. Never invent claims.

## Reels

Run `python "$V" reel clip.mp4 vertical.mp4 --seconds 15`. This fits the full frame with black padding. For batches iterate over input clips, use a separate output directory and unique stems, and report failed renders. Check faces and captions at phone size.

## Background and color

For a uniform screen sample a representative hex color and run `python "$V" key clip.mp4 matte.mov --color 00FF00 --similarity 0.18`. Inspect alpha over black and white. Lower similarity if subject detail disappears. Complex scenes need a separate segmentation or rotoscoping workflow. Run `python "$V" grade clip.mp4 graded.mp4` for mild SDR correction. Compare skin and brand colors to the source.

Verify duration, dimensions and pixel format with ffprobe. Review frames before returning. If audio is needed, handle the requested supplied audio separately and verify sync.
