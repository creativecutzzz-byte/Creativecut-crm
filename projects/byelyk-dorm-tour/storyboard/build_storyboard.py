#!/usr/bin/env python3
"""Builds storyboard/index.html (self-contained, frames inlined) from the panel list below."""
import base64, html, os, sys
SB = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')
FPS = 24000 / 1001
def img(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(SB, n + '.jpg'), 'rb').read()).decode()
def tc(f): s = f / FPS; return f"{int(s // 60):02d}:{int(s % 60):02d}"

# (frame_in, frame_out, name, lane colour key, frames, shot, audio, text-on-screen, why, status)
P = [
 (0, 72, 'Cold open', 'kyle', ['kyle_close'], 'C8259 · Kyle mid-moment in his room, his most candid line or reaction',
  'Kyle’s real voice + room sound. No music yet.', 'None', 'Your promise to Kyle: open on the most candid moment. His voice leads.', 'Line to be picked once C8259 is transcribed'),
 (72, 120, 'Match-cut run', 'beat', ['m1', 'm2', 'm3', 'm4'], 'Four cuts, one per beat: scooter C7754 → shelving C7753 → desk C7752 → KAWS C7753. Each move continues the last one’s direction.',
  'Song hits on cut 1. Kyle’s last word rings out under it.', 'None', 'The match-cut opener you asked for: a fast taste of the room before the reveal.', 'Frames verified (graded)'),
 (120, 240, 'Reveal', 'kyle', ['kyle_wide'], 'C8259 · wide of the room with Kyle in it, held long enough for the space to read',
  'Song on the downbeat, full level for one bar.', 'DORM TOUR · University of Houston. Lands on the downbeat, roto’d behind Kyle.', 'The payoff of the hook. One title, nothing else.', 'Roto pass on Kyle in AE'),
 (240, 336, 'Desk, in his words', 'kyle', ['kyle_desk'], 'C8259 · Kyle starts on the desk → cut on the noun to the monitor (C7748)',
  'Music ducks under Kyle. His line carries over the cut.', 'None', 'Show exactly what he names, the moment he names it.', 'C7748 not yet viewed · stand-in crop from C8259'),
 (336, 456, 'Desk arc', 'broll', ['desk_a'], 'C7752 f0–60 · gimbal arc across scooter, shelving, desk and laptop',
  'Kyle keeps talking over it. Room tone fills the gaps.', 'None', 'Gives the layout in one move instead of five cuts.', 'Frames verified (graded)'),
 (456, 528, 'Chair', 'broll', ['kyle_chair'], 'C7757 · chair and shelving coverage, only if lamp state matches C8259',
  'Dialogue tail.', 'None', 'Texture shot that closes the desk beat.', 'C7757 not yet viewed · stand-in crop'),
 (528, 648, 'Breathe', 'broll', ['kaws_a', 'kaws_b'], 'C7753 f144–192 · slow push-in onto the pink KAWS figure',
  'No talking. Music comes back up.', 'None', 'Your other promise: let the quiet shots breathe under music.', 'Frames verified (graded)'),
 (648, 864, 'Payoff', 'kyle', ['kyle_mid'], 'C8259 · back to Kyle for a reaction or line that leads into the next part of the tour',
  'Song resolves on his last word. Cut to black on the beat.', 'None', 'Ends on a complete beat, so it plays like the opening of a longer vlog.', 'Line to be picked once C8259 is transcribed'),
]
TOTAL = 864
music = [(0, 72, 0, 'off'), (72, 240, 100, 'full'), (240, 528, 35, 'ducked'), (528, 648, 85, 'up'), (648, 864, 45, 'under')]

lanes = ''.join(f'<div class="seg {k}" style="left:{a/TOTAL*100:.3f}%;width:{(b-a)/TOTAL*100:.3f}%"><span>{html.escape(n)}</span></div>' for a, b, n, k, *_ in P)
dlg = ''.join(f'<div class="seg dlg" style="left:{a/TOTAL*100:.3f}%;width:{(b-a)/TOTAL*100:.3f}%"></div>' for a, b, n, k, *_ in P if k == 'kyle' or n in ('Desk arc', 'Chair'))
mus = ''.join(f'<div class="lvl" style="left:{a/TOTAL*100:.3f}%;width:{(b-a)/TOTAL*100:.3f}%;--h:{h}%" title="{t}"><span>{t}</span></div>' for a, b, h, t in music)
beats = ''.join(f'<i style="left:{f/TOTAL*100:.3f}%"></i>' for f in range(72, 241, 12))
ticks = ''.join(f'<b style="left:{s*FPS/TOTAL*100:.3f}%">{s}s</b>' for s in range(0, 37, 6))

cards = []
for i, (a, b, n, k, fr, shot, aud, txt, why, st) in enumerate(P, 1):
    pics = ''.join(f'<img src="{img(f)}" alt="{html.escape(n)} frame">' for f in fr)
    title = '<div class="ttl"><em>DORM TOUR</em><small>University of Houston</small></div>' if n == 'Reveal' else ''
    standin = ' standin' if 'stand-in' in st else ''
    cards.append(f'''<article class="card {k}"><div class="frames n{len(fr)}{standin}">{pics}{title}</div>
<div class="meta"><div class="hd"><span class="no">{i}</span><h3>{html.escape(n)}</h3><span class="tc">{tc(a)}–{tc(b)}</span></div>
<dl><dt>Picture</dt><dd>{html.escape(shot)}</dd><dt>Sound</dt><dd>{html.escape(aud)}</dd><dt>On screen</dt><dd>{html.escape(txt)}</dd><dt>Why</dt><dd>{html.escape(why)}</dd></dl>
<p class="st">{html.escape(st)}</p></div></article>''')

page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read()
page = page.replace('{{LANES}}', lanes).replace('{{DLG}}', dlg).replace('{{MUS}}', mus).replace('{{BEATS}}', beats)\
           .replace('{{TICKS}}', ticks).replace('{{CARDS}}', '\n'.join(cards))
open(OUT, 'w').write(page)
print('wrote', OUT, os.path.getsize(OUT) // 1024, 'KB')
