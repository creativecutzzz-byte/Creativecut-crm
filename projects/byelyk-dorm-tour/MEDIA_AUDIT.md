# BYELYK dorm-tour sample: media and reference audit

Status as of 2026-12-06. **3 of 19 clips reviewed.** The other 16 could not be downloaded:
Google Drive returned *"Quota exceeded – too many users have viewed or downloaded this file
recently"* for every clip, including the three key clips (C8259, C7748, C7757). Nothing in this
audit is guessed. Rows that depend on unreviewed clips are marked `PENDING_FOOTAGE` in `edit_plan.csv`.

## 1. Inventory (from Drive listing + ffprobe/Sony XML where on disk)

| Clip | Size | On disk | Notes |
|---|---|---|---|
| C8259 | 15.30 GB | no | Doorway/host take (lead). Longest clip by far |
| C7748 | 1.61 GB | no | Branded ELYK desk coverage (lead) |
| C7757 | 1.75 GB | no | Chair/shelving coverage (lead) |
| C7759 | 2.69 GB | no | |
| C7760 | 1.95 GB | no | |
| C7758 | 538 MB | no | |
| C7749, C7750, C7764 | 336 MB each | no | |
| C7762, C7763, C7765 | 269 MB each | no | |
| C7751, C7755, C7756, C7761 | 135 MB each | no | |
| **C7752** | 135 MB | **yes** | 3840×2160 HEVC 4:2:2 10-bit, 24000/1001, 7.508 s (180 f), PCM 2ch 48 k, TC 13:35:13:20 |
| **C7753** | 135 MB | **yes** | same spec, 9.009 s (216 f), TC 13:35:21:08 |
| **C7754** | 135 MB | **yes** | same spec, 8.008 s (192 f), TC 13:35:30:08 |

Camera metadata (all three): **Sony ZV-E1, S-Log3 / S-Gamut3.Cine**, capture 23.98p, LTC 24 NDF.
Colour is untagged in the stream (`color_space=unknown`). It must be interpreted as S-Log3,
not as Rec.709. `luts/SLog3SGamut3Cine_to_Rec709_33.cube` does that transform.
Proxies: none supplied, so no proxy sync check was needed.

**Editorial frame rate locked: 23.976 (24000/1001)**, the rate of every reviewed clip. Confirm
C8259 matches once it downloads (`tools/media_audit.py` reports it).

## 2. Clip log (reviewed clips only, frame-verified after the LUT)

| Clip | Range (src frames, out exclusive) | Content | Audio | Edit role |
|---|---|---|---|---|
| C7752 | 0–60 | Gimbal arc: scooter, black shelving, desk with laptop and green cutting mat, monitor edge | Room tone only (RMS −33.7 dBFS), no speech | Desk geography B-roll, **used V05** |
| C7752 | 90–180 | Continues to shelving + wall art (Japanese print, geometric prints) | Room tone | Alt shelf/wall cutaway |
| C7753 | 0–96 | Wide shelving, lamp, scooter | Room tone (RMS −32 dBFS) | Alt wide |
| C7753 | 144–192 | Slow push-in to the pink KAWS figure on the top shelf | Room tone | Personality detail, **used V07** |
| C7754 | 0–192 | Scooter detail + tilt; a person (likely the operator) is visible in the mirror mid-clip (legs only) | Room tone, no speech | Not used (mirror reflection of operator) |

Whisper (small.en, VAD) found **no speech** in any reviewed clip, so all of Kyle's dialogue has to
come from clips not yet downloaded (most likely C8259).

## 3. Reference audit

| Reference | Status | What was confirmed |
|---|---|---|
| St-zB0TNZv4 (primary) | **UNREVIEWED** | Title via oEmbed only: "DORM WARS \| College Dorm Tours \| University of Houston \| ft. @filmedbydaniel", channel ELYK. |
| N3hubWcdt7E | **UNREVIEWED** | "COLLEGE MOVE-IN DAY + DORM TOUR VLOG \| University of Houston \| BYELYK" |
| C_bLnX0FpDI | **UNREVIEWED** | "COLLEGE MOVE-IN DAY VLOG \| University of Houston \| BYELYK" |
| LpGmoxXzgx0 (secondary) | **UNREVIEWED** | "Day In The Life at the University of Houston", Brian Ariyo (different channel) |

YouTube blocks this cloud environment with a sign-in / bot check, and the watch pages render
no content. So **none** of these items could be logged: first voice, first reveal, shot lengths,
graphics, music vs room sound. The only usable evidence is the titles. They consistently say
"Dorm Tour" and "University of Houston", which is the basis for the title card text in G01. The title
font is a fallback (Cormorant Garamond), **not** BYELYK's own font. Swap `CONFIG.FONT` once it's identified.

## 4. Opening moments

**Not yet selectable.** Both candidate moments have to come from Kyle's on-camera dialogue,
which is in the clips that are not downloaded. No dialogue is quoted anywhere in this package,
because none has been confirmed from source. Once C8259 is on disk:

```
python3 tools/media_audit.py MEDIA_DIR audit --expected C7748,...,C8259
```

That writes a word-level transcript with frame numbers (`audit/transcripts/C8259.json`). From it,
pick the two candidate lines, choose the stronger one by personality plus reason-to-see-the-room,
and fill the V01/V02/V03/V08/A01 source in/out columns.
