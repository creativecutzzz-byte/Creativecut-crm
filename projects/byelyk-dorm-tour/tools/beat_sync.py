#!/usr/bin/env python3
"""Detect the beat grid of the chosen music track and snap edit_plan.csv cut points to it.

usage: python3 beat_sync.py MUSIC.wav edit_plan.csv OUT.csv [--music-offset FRAMES] [--tol 3]
 - rows with snap=beat get comp_in moved to the nearest beat within +/- tol frames (23.976 fps)
 - the previous row on the same track gets its comp_out moved with it, so there are never gaps
 - source in/out frames shift by the same delta, so sync with dialogue is preserved
Also writes OUT.beats.csv (beat frame, downbeat flag) for markers in After Effects.
"""
import csv, subprocess, sys
import numpy as np
FPS = 24000 / 1001

def load(path, sr=22050):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768, sr

def beats(x, sr, hop=128):
    n = 2048; win = np.hanning(n)
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * win
    mag = np.log1p(np.abs(np.fft.rfft(frames, axis=1)))
    flux = np.maximum(np.diff(mag, axis=0), 0).sum(1)
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fr = sr / hop
    ac = np.correlate(flux, flux, 'full')[len(flux) - 1:]
    lags = np.arange(len(ac)) / fr
    ok = (lags > 60 / 180) & (lags < 60 / 70)            # 70-180 BPM
    i = np.flatnonzero(ok)[np.argmax(ac[ok])]
    y0, y1, y2 = ac[i - 1], ac[i], ac[i + 1]                 # parabolic sub-sample peak
    lag = i + 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2 + 1e-12)
    period = lag / fr
    phase = max(range(int(lag)), key=lambda o: flux[np.round(np.arange(o, len(flux) - 1, lag)).astype(int)].sum())
    bt = (phase + np.arange(0, (len(flux) - phase) / lag) * lag) / fr + (0.8 * n + hop) / sr   # analysis latency, calibrated on a 120 BPM click track
    while bt[0] - period >= -0.25 * period: bt = np.insert(bt, 0, bt[0] - period)          # extend grid back to t=0
    bt = np.clip(bt, 0, None)
    # downbeat: strongest of the 4 bar phases
    strength = [flux[(np.round(bt[k::4] * fr)).astype(int).clip(0, len(flux) - 1)].sum() for k in range(4)]
    db = int(np.argmax(strength))
    return 60 / period, bt, db

def main():
    music, plan, out = sys.argv[1:4]
    off = int(sys.argv[sys.argv.index('--music-offset') + 1]) if '--music-offset' in sys.argv else 96
    tol = int(sys.argv[sys.argv.index('--tol') + 1]) if '--tol' in sys.argv else 3
    x, sr = load(music)
    bpm, bt, db = beats(x, sr)
    grid = [int(round(t * FPS)) + off for t in bt]
    print(f'tempo {bpm:.1f} BPM, {len(grid)} beats, first downbeat index {db}')
    with open(out.replace('.csv', '') + '.beats.csv', 'w') as fh:
        fh.write('beat_frame,downbeat\n')
        fh.writelines(f'{f},{int((i - db) % 4 == 0)}\n' for i, f in enumerate(grid))
    rows = list(csv.DictReader(open(plan)))
    last_on_track = {}
    for r in rows:
        if r['snap'] == 'beat' and r['comp_in'] and r['type'] in ('video', 'marker', 'text', 'audio'):
            ci = int(r['comp_in']); best = min(grid, key=lambda g: abs(g - ci))
            d = best - ci
            if d and abs(d) <= tol:
                r['comp_in'] = str(best)
                if r['source_in_frame']: r['source_in_frame'] = str(int(r['source_in_frame']) + d)
                prev = last_on_track.get(r['track'])
                if prev is not None and int(prev['comp_out']) == ci: prev['comp_out'] = str(best)
                print(f"  {r['id']}: comp_in {ci} -> {best} ({d:+d}f)")
        if r['comp_out']: last_on_track[r['track']] = r
    w = csv.DictWriter(open(out, 'w', newline=''), rows[0].keys()); w.writeheader(); w.writerows(rows)

if __name__ == '__main__':
    main()
