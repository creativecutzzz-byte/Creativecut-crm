#!/usr/bin/env python3
"""Generate a 33^3 .cube LUT: Sony S-Log3 / S-Gamut3.Cine  ->  Rec.709 (display, gamma 2.4).

Input assumption: the host app has already expanded legal-range (64-940) YUV to 0-1 RGB
(After Effects and ffmpeg both do this for XAVC). We map back to 10-bit code values before
applying Sony's published S-Log3 curve.

Tone map: gentle filmic shoulder so practicals (desk lamp, candle) roll off instead of clipping,
and 18% grey lands near 41% display, which keeps skin and wall tone true to the room.
"""
import sys, numpy as np

N = 33
EXPOSURE = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0   # stops-free linear gain

def slog3_to_lin(x):
    code = x * 876.0 + 64.0            # back to 10-bit code value
    t = code / 1023.0
    hi = (10.0 ** ((t * 1023.0 - 420.0) / 261.5)) * (0.18 + 0.01) - 0.01
    lo = (t * 1023.0 - 95.0) * 0.01125000 / (171.2102946929 - 95.0)
    return np.where(t >= 171.2102946929 / 1023.0, hi, lo)

# Sony: S-Gamut3.Cine -> ITU-R BT.709 primaries (linear)
M = np.array([[ 1.6269474097, -0.5401385389, -0.0868088708],
              [-0.1785155271,  1.4179409274, -0.2394254004],
              [ 0.0444361150, -0.1959199662,  1.2403560812]])

def tonemap(x):
    # Hable-style curve normalised so white point W maps to 1.0
    A, B, C, D, E, F, W = 0.22, 0.30, 0.10, 0.20, 0.01, 0.30, 11.2
    f = lambda v: ((v * (A * v + C * B) + D * E) / (v * (A * v + B) + D * F)) - E / F
    return f(x) / f(W)

def main(out):
    g = np.linspace(0, 1, N)
    # .cube order: R fastest
    b, gg, r = np.meshgrid(g, g, g, indexing='ij')
    rgb = np.stack([r, gg, b], -1).reshape(-1, 3)
    lin = slog3_to_lin(rgb) @ M.T
    lin = np.clip(lin * EXPOSURE * 2.0, 0, None)       # 2.0 = mid-grey placement for the curve
    disp = np.clip(tonemap(lin), 0, 1) ** (1 / 2.4)
    with open(out, 'w') as fh:
        fh.write('TITLE "BYELYK SLog3 SGamut3Cine to Rec709"\n')
        fh.write(f'LUT_3D_SIZE {N}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        for v in disp:
            fh.write(f'{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n')
    grey = slog3_to_lin(np.array([(420/1023*1023-64)/876]))  # code 420 = 18% grey
    mg = tonemap(np.array([0.18 * EXPOSURE * 2.0])) ** (1/2.4)
    print(f'wrote {out}; 18% grey -> {mg[0]:.3f} display (lin check {grey[0]:.3f})')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'SLog3SGamut3Cine_to_Rec709_33.cube')
