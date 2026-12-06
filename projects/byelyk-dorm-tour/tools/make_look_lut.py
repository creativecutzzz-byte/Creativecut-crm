#!/usr/bin/env python3
"""Creative look LUT applied AFTER the S-Log3->709 transform (display-referred in/out).
Gentle S-curve, warm highlights / slight green-cyan shadows, -8% saturation, protected skin hue."""
import sys, numpy as np
N = 33
g = np.linspace(0, 1, N)
b, gg, r = np.meshgrid(g, g, g, indexing='ij')
rgb = np.stack([r, gg, b], -1).reshape(-1, 3)
luma = rgb @ np.array([0.2126, 0.7152, 0.0722])
# S-curve: pivot 0.45, strength 0.18, black floor lifted 2% for a filmic toe
def s(x, p=0.45, k=0.18):
    return np.where(x < p, p * (x / p) ** (1 + k), 1 - (1 - p) * ((1 - x) / (1 - p)) ** (1 + k))
out = s(rgb)
out = 0.02 + out * 0.975
# split tone (weights by luma)
hi = np.clip((luma - 0.55) / 0.45, 0, 1)[:, None]
lo = np.clip((0.40 - luma) / 0.40, 0, 1)[:, None]
out = out + hi * np.array([0.020, 0.008, -0.018]) + lo * np.array([-0.014, 0.012, 0.004])
# saturation -8%, but keep skin-ish hues (r>g>b) at -2% only
y = (out @ np.array([0.2126, 0.7152, 0.0722]))[:, None]
skin = ((rgb[:, 0] > rgb[:, 1]) & (rgb[:, 1] > rgb[:, 2])).astype(float)[:, None]
sat = 0.92 * (1 - skin) + 0.98 * skin
out = np.clip(y + (out - y) * sat, 0, 1)
path = sys.argv[1] if len(sys.argv) > 1 else 'BYELYK_Look_33.cube'
with open(path, 'w') as fh:
    fh.write(f'TITLE "BYELYK Look"\nLUT_3D_SIZE {N}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
    fh.writelines(f'{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n' for v in out)
print('wrote', path)
