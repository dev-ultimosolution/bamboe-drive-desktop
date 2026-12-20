# Builds theme/colored/state-*.svg: Bamboe logo with the upstream status glyph as a corner badge.
# Usage: python3 gen_state_icons.py <dir with upstream state-*.svg> <bamboe-logogram.svg> theme/colored
# The logogram SVG must be the tight mark (viewBox around the polygons); it is inlined as vector shapes.
import re, sys, os
src_dir, logo_svg, out_dir = sys.argv[1:4]
logo = open(logo_svg).read()
lx, ly, lw, lh = [float(x) for x in re.search(r'viewBox="([^"]+)"', logo).group(1).split()]
shapes = "".join(re.findall(r"<polygon[^>]*/>", logo))
L = 13.6           # logo box (top-left square of the 16px icon)
ls = L / max(lw, lh)
logo_g = (
    f'<g transform="translate({(L - lw * ls) / 2 - lx * ls:.3f} {(L - lh * ls) / 2 - ly * ls:.3f}) scale({ls:.5f})">'
    f"{shapes}</g>"
)

D = 8.4            # badge glyph diameter
C = 11.6           # badge centre
for name in ["ok", "sync", "error", "pause", "offline", "warning"]:
    svg = open(os.path.join(src_dir, f"state-{name}.svg")).read()
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    s = D / 13.87
    tx = C - (vb[2] / 2) * s
    ty = C - (vb[3] / 2) * s
    out = (
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="16" height="16" viewBox="0 0 16 16">'
        f"{logo_g}"
        f'<circle cx="{C}" cy="{C}" r="{D/2 + 0.55:.2f}" fill="#FFF"/>'
        f'<g transform="translate({tx:.3f} {ty:.3f}) scale({s:.4f})">{inner}</g>'
        "</svg>\n"
    )
    open(os.path.join(out_dir, f"state-{name}.svg"), "w").write(out)
    print(name, len(out))
