#!/usr/bin/env python3
"""Inventory every MP4 in a media folder: stream specs, Sony XML (start TC, gamma, gamut, camera),
audio level, and a timestamped Whisper transcript (word level) for the dialogue log.

usage: python3 media_audit.py MEDIA_DIR OUT_DIR [--expected C7748,C7749,...]
writes OUT_DIR/media_inventory.csv and OUT_DIR/transcripts/<clip>.json
"""
import csv, json, os, re, subprocess, sys
import numpy as np

def probe(path):
    j = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-print_format', 'json',
                                            '-show_streams', '-show_format', path]))
    v = next((s for s in j['streams'] if s['codec_type'] == 'video'), {})
    a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), {})
    return j['format'], v, a

def sony_xml(path):
    with open(path, 'rb') as fh:
        head = fh.read(4 * 1024 * 1024)
        fh.seek(max(0, os.path.getsize(path) - 4 * 1024 * 1024)); tail = fh.read()
    blob = (head + tail).decode('latin-1')
    def grab(rx):
        m = re.search(rx, blob); return m.group(1) if m else ''
    ltc = grab(r'LtcChange frameCount="0" value="(\d{8})"')
    tc = ''
    if ltc:  # Sony stores BCD as FFSSMMHH
        ff, ss, mm, hh = ltc[0:2], ltc[2:4], ltc[4:6], ltc[6:8]
        tc = f'{hh}:{mm}:{ss}:{ff}'
    return dict(start_tc=tc, tc_fps=grab(r'tcFps="(\d+)"'),
                capture_fps=grab(r'captureFps="([^"]+)"'),
                gamma=grab(r'CaptureGammaEquation" value="([^"]+)"'),
                gamut=grab(r'CaptureColorPrimaries" value="([^"]+)"'),
                camera=grab(r'modelName="([^"]+)"'))

def audio_stats(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1',
                                   '-ar', '16000', '-f', 's16le', '-'])
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    if a.size == 0: return a, None, None
    return a, 20*np.log10(np.abs(a).max()+1e-9), 20*np.log10(np.sqrt((a**2).mean())+1e-9)

def main():
    media, out = sys.argv[1], sys.argv[2]
    expected = []
    if '--expected' in sys.argv: expected = sys.argv[sys.argv.index('--expected')+1].split(',')
    os.makedirs(f'{out}/transcripts', exist_ok=True)
    from faster_whisper import WhisperModel
    model = WhisperModel(os.environ.get('WHISPER_MODEL', 'small.en'), device='cpu', compute_type='int8')
    rows, seen = [], set()
    for fn in sorted(os.listdir(media)):
        if not fn.upper().endswith('.MP4'): continue
        p = os.path.join(media, fn); name = fn.rsplit('.', 1)[0]
        if os.path.getsize(p) < 100000:  # quota/error page, not media
            continue
        seen.add(name)
        fmt, v, a = probe(p); x = sony_xml(p)
        num, den = map(int, v.get('r_frame_rate', '0/1').split('/'))
        dur = float(fmt['duration'])
        audio, peak, rms = audio_stats(p)
        words = []
        if audio.size:
            segs, _ = model.transcribe(audio, vad_filter=True, word_timestamps=True)
            for s in segs:
                for w in (s.words or []):
                    words.append(dict(start=round(w.start, 3), end=round(w.end, 3), word=w.word,
                                      frame_in=int(w.start*num/den), prob=round(w.probability, 2)))
        json.dump(dict(clip=name, fps=f'{num}/{den}', words=words), open(f'{out}/transcripts/{name}.json', 'w'), indent=1)
        text = ''.join(w['word'] for w in words).strip()
        rows.append(dict(clip=name, status='present', width=v.get('width'), height=v.get('height'),
            codec=v.get('codec_name'), pix_fmt=v.get('pix_fmt'), fps=f'{num}/{den}', fps_float=round(num/den, 4),
            duration_s=round(dur, 3), frames=round(dur*num/den), audio_codec=a.get('codec_name', ''),
            audio_ch=a.get('channels', ''), audio_sr=a.get('sample_rate', ''),
            peak_dbfs=None if peak is None else round(peak, 1), rms_dbfs=None if rms is None else round(rms, 1),
            has_speech=bool(words), transcript=text[:400], **x))
        print(name, rows[-1]['fps'], rows[-1]['duration_s'], x['start_tc'], x['gamma'], '| speech:', text[:80])
    for e in expected:
        if e not in seen: rows.append(dict(clip=e, status='MISSING (not downloaded / not on disk)'))
    keys = []
    for r in rows:
        for k in r:
            if k not in keys: keys.append(k)
    with open(f'{out}/media_inventory.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(rows)

if __name__ == '__main__':
    main()
