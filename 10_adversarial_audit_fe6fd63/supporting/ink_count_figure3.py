"""Auditor's own cross-check on the native image of Figure 3 (2127 x 975 RGB, extracted losslessly
from the PDF by the figure reader): how many bars reach each row near -1R? Coverage of a pixel by
the bar colour (0,114,189) over white is 1 - R/255. Sum over a row / bar width (0.883 px) = bars."""
import sys
W, H = 2127, 975
d = open(sys.argv[1], 'rb').read(); assert len(d) == W * H * 3
def row(y):
    cov = cols = half = 0.0
    for x in range(146, 2120):                       # inside the frame
        r, g, b = d[(y * W + x) * 3:(y * W + x) * 3 + 3]
        if b > r + 40 and g < 250:                    # bluish pixel: bar ink (skips grey grid, red line)
            c = 1 - r / 255.0; cov += c; cols += 1; half += c >= 0.5
    return cov, int(cols), int(half)
print("row   R      bars=ink/0.883  coloured_cols  half_covered_cols")
for y in (742, 748, 760, 764, 766, 768, 770, 771, 772, 773, 774, 776, 780):
    cov, cols, half = row(y)
    print("%3d  %+.3f  %7.0f         %5d          %5d" % (y, -(y + 0.5 - 712.25) / 59.5, cov / 0.883, cols, half))
