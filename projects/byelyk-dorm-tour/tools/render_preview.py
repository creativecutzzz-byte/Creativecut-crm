#!/usr/bin/env python3
"""Render a review MP4 straight from edit_plan.csv with ffmpeg (no After Effects needed).

usage: python3 tools/render_preview.py MEDIA_DIR OUT.mp4 [--plan edit_plan.csv] [--music track.wav] [--half]

 - V1 shots: frame-exact trims, S-Log3->709 LUT + look LUT, scaled to 1920x1080 @ 24000/1001
 - PENDING rows: dark slate with the shot's intended content, so the timing still plays
 - Title: same recipe as the AE build (enter F at 0%/+12px, settle F+8, fade last 6 frames)
 - Audio: room-tone rows with their level keyframes; music bed ducked if --music is given
"""
import csv, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = '24000/1001'; FPSf = 24000 / 1001
LUT1 = os.path.join(ROOT, 'luts', 'SLog3SGamut3Cine_to_Rec709_33.cube')
LUT2 = os.path.join(ROOT, 'luts', 'BYELYK_Look_33.cube')
FONT = os.path.join(ROOT, 'fonts', 'CormorantGaramond-Medium.ttf')

def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-2000:])

def esc(s):
    return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", "’").replace('%', '\\%').replace(',', '\\,')

def main():
    media, out = sys.argv[1], sys.argv[2]
    plan = list(csv.DictReader(open(arg('--plan', os.path.join(ROOT, 'edit_plan.csv')))))
    W, H = (960, 540) if '--half' in sys.argv else (1920, 1080)
    total = max(int(r['comp_out']) for r in plan if r['comp_out'])
    tmp = tempfile.mkdtemp(prefix='byelyk_prev_')
    segs = []
    for r in [r for r in plan if r['track'] == 'V1']:
        cin, cout = int(r['comp_in']), int(r['comp_out']); n = cout - cin
        seg = os.path.join(tmp, f"{r['id']}.mkv"); src = os.path.join(media, r['source_file'])
        if r['status'] == 'VERIFIED' and os.path.exists(src) and r['source_in_frame']:
            sin = int(r['source_in_frame'])
            vf = (f"trim=start_frame={sin}:end_frame={sin + n},setpts=PTS-STARTPTS,"
                  f"scale={W}:{H}:flags=lanczos,format=rgb48le,lut3d='{LUT1}',lut3d='{LUT2}',format=yuv420p")
            run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-frames:v', str(n), '-r', FPS,
                 '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', seg])
        else:
            lines = [r['id'] + '  ' + r['layer_name'], 'PENDING FOOTAGE - ' + r['source_file'], r['cue'][:90]]
            dt = ','.join(f"drawtext=fontfile='{FONT}':text='{esc(t)}':fontcolor=white@0.85:fontsize={int(H * s)}:"
                          f"x=(w-text_w)/2:y=h*{y}" for t, s, y in zip(lines, (0.045, 0.03, 0.026), (0.40, 0.50, 0.57)))
            run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x1a0f0f:s={W}x{H}:r={FPS}',
                 '-vf', dt + ',format=yuv420p', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '18', seg])
        segs.append(seg)
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    picture = os.path.join(tmp, 'picture.mkv')
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', picture])

    # ---- title overlay (frame-number expressions, same recipe as the AE keyframes)
    vf = []
    for r in [r for r in plan if r['type'] == 'text']:
        F, E = int(r['comp_in']), int(r['comp_out'])
        p = f"clip((n-{F})/8,0,1)"                                  # 0..1 over 8 frames
        ease = f"(1-pow(1-{p},3))"                                  # ease-out
        alpha = f"if(lt(n,{F}),0,if(lt(n,{E - 6}),{ease},clip(({E}-n)/6,0,1)))"
        y = f"(h*0.5-text_h)+{12 * H / 1080}*(1-{ease})"
        vf.append(f"drawtext=fontfile='{FONT}':text='DORM TOUR':fontsize={int(118 * H / 1080)}:"
                  f"fontcolor=0xF5F2EB:alpha='{alpha}':x=(w-text_w)/2:y='{y}':"
                  f"shadowcolor=black@0.35:shadowx=0:shadowy=0:enable='between(n,{F},{E - 1})'")
        vf.append(f"drawtext=fontfile='{FONT}':text='U N I V E R S I T Y   O F   H O U S T O N':fontsize={int(30 * H / 1080)}:"
                  f"fontcolor=0xF5F2EB:alpha='{alpha}':x=(w-text_w)/2:y='h*0.5+{40 * H / 1080}+{12 * H / 1080}*(1-{ease})':"
                  f"enable='between(n,{F},{E - 1})'")
    # ---- audio: room-tone rows (+ music)
    inputs, filt, labels = [], [], []
    for r in [r for r in plan if r['type'] == 'audio' and r['status'] == 'VERIFIED']:
        src = os.path.join(media, r['source_file'])
        if not os.path.exists(src): continue
        cin, cout, sin = int(r['comp_in']), int(r['comp_out']), int(r['source_in_frame'])
        k = inputs.count('-i'); inputs += ['-i', src]
        lvl = float(r['level_db'] or 0)
        filt.append(f"[{k}:a]atrim=start={sin / FPSf}:end={(sin + cout - cin) / FPSf},asetpts=PTS-STARTPTS,"
                    f"volume={lvl}dB,afade=t=in:d={4 / FPSf},afade=t=out:st={(cout - cin - 4) / FPSf}:d={4 / FPSf},"
                    f"adelay={int(cin / FPSf * 1000)}:all=1[a{k}]"); labels.append(f'[a{k}]')
    music = arg('--music')
    if music:
        k = inputs.count('-i'); inputs += ['-i', music]
        mrow = next(r for r in plan if r['track'].startswith('A3'))
        cin = int(mrow['comp_in'])
        filt.append(f"[{k}:a]volume={float(mrow['level_db'] or -18)}dB,afade=t=in:d={8 / FPSf},"
                    f"adelay={int(cin / FPSf * 1000)}:all=1[a{k}]"); labels.append(f'[a{k}]')
    k = inputs.count('-i'); inputs += ['-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=stereo']
    labels.append(f'[{k}:a]')
    filt.append(''.join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{total / FPSf},"
                f"afade=t=out:st={(total - 6) / FPSf}:d={6 / FPSf}[aout]")
    vchain = f"[{inputs.count('-i')}:v]" + (','.join(vf) if vf else 'null') + '[vout]'
    cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + ['-i', picture, '-filter_complex', ';'.join(filt + [vchain]),
           '-map', '[vout]', '-map', '[aout]', '-r', FPS, '-frames:v', str(total), '-c:v', 'libx264', '-crf', '18',
           '-preset', 'medium', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709',
           '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out]
    run(cmd)
    print('wrote', out, f'({total} frames @ {FPS})')

if __name__ == '__main__':
    main()
