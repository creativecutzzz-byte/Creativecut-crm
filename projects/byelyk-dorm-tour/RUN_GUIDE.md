# BYELYK dorm-tour sample: run guide

Folder contents

| File | What it is |
|---|---|
| `edit_plan.csv` | Locked plan: one row per shot, audio edit, graphic, grade, marker. Whole frames @ 24000/1001, out-points exclusive |
| `build_byelyk_sample.jsx` | After Effects builder (ES3 ExtendScript), driven by the CSV |
| `luts/SLog3SGamut3Cine_to_Rec709_33.cube` | Technical transform for the ZV-E1 S-Log3 footage |
| `luts/BYELYK_Look_33.cube` | Creative look (soft S-curve, warm highs / cool lows, −8% sat, skin protected) |
| `fonts/CormorantGaramond-Medium.ttf` | Fallback title font (OFL). Replace with BYELYK's title font when confirmed |
| `tools/media_audit.py` | Inventory + Sony metadata + word-level transcript of every clip |
| `tools/beat_sync.py` | Detects the music's beat grid and snaps `snap=beat` cuts to it (±3 f) |
| `tools/render_preview.py` | ffmpeg review render of the plan (no AE needed) |
| `tools/test_jsx_mock.js` | Dry-runs the JSX in Node against a mock AE DOM |
| `MEDIA_AUDIT.md` | What was reviewed, what wasn't, and why |

## 1. Get the footage onto disk
Download the Drive folder (all 19 MP4s, ~26 GB) into one folder, e.g. `D:/BYELYK/MEDIA`.

## 2. Audit + finish the plan (needs C8259, C7748, C7757)
```
pip install faster-whisper numpy
python3 tools/media_audit.py D:/BYELYK/MEDIA audit --expected C7748,C7749,C7750,C7751,C7752,C7753,C7754,C7755,C7756,C7757,C7758,C7759,C7760,C7761,C7762,C7763,C7764,C7765,C8259
```
Open `audit/transcripts/C8259.json` (each word has `frame_in`). For each `PENDING_FOOTAGE` row, fill
`source_in_frame`, `source_out_frame` and the TCs, set `status` to `VERIFIED`, and adjust
`comp_in`/`comp_out` to the performance. Move G01 (title) to the verified door-reveal frame F
(keyframes F, F+8, end−6, end).

## 3. Music + beat sync (once the client picks a track)
```
python3 tools/beat_sync.py MUSIC.wav edit_plan.csv edit_plan.snapped.csv --music-offset 96
```
This snaps every `snap=beat` cut within ±3 frames of a beat (source in-points move with them, so
dialogue sync holds) and writes `edit_plan.snapped.beats.csv` for downbeat markers.
Then set `PLAN_FILE: "edit_plan.snapped.csv"` and `MUSIC_FILE` in the JSX CONFIG.

## 4. Build in After Effects (2022+; H.264 render needs 2023+)
1. Install `fonts/CormorantGaramond-Medium.ttf` (or set `CONFIG.FONT` to BYELYK's font's PostScript name).
2. Edit CONFIG at the top of `build_byelyk_sample.jsx`: `MEDIA_ROOT` (and `MUSIC_FILE`).
3. File > Scripts > Run Script File… > `build_byelyk_sample.jsx`.
   It imports, builds, saves `BYELYK_DormTour_Sample.aep`, reopens it to check links, renders
   `BYELYK_DormTour_Sample.mp4` and writes `build_report.txt` (missing assets, warnings, log).
4. Manual steps the script cannot do (they are listed in the report):
   - `PICTURE_graded` > `GRADE_SLog3_to_709` > Lumetri > Basic Correction > **Input LUT** = `luts/SLog3SGamut3Cine_to_Rec709_33.cube`
   - `GRADE_Look` > Lumetri > Creative > **Look** = `luts/BYELYK_Look_33.cube`
   - `ROTO_Kyle_over_title`: precompose, Roto Brush 2 on Kyle over the title frames, then enable the layer. The title then sits behind him.
   - Re-render (Ctrl+M) after these steps.

Layer layout. Main comp: ROTO (top, disabled) › TITLE + SUB › PICTURE_graded › DLG / ROOM / MUSIC.
`PICTURE_graded`: grade adjustment layers above the V1 shots.
Markers: HOOK 0, REVEAL 96, DESK BEAT 240, PAYOFF 576.

## 5. Review render without AE
```
python3 tools/render_preview.py D:/BYELYK/MEDIA review.mp4 [--music MUSIC.wav] [--plan edit_plan.snapped.csv]
```

## 6. Test the builder without AE
```
node tools/test_jsx_mock.js D:/BYELYK/MEDIA
```
