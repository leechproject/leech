_AXES = {"left": (0, -1), "right": (0, 1), "up": (1, -1), "down": (1, 1)}


def _span(rect, axis):
    x, y, w, h = rect
    return (x, x + w) if axis == 0 else (y, y + h)


def step(rects, current, direction):
    axis, sign = _AXES[direction]
    cross = 1 - axis
    lo, hi = _span(rects[current], axis)
    clo, chi = _span(rects[current], cross)
    best = None
    for index, rect in enumerate(rects):
        if index == current:
            continue
        olo, ohi = _span(rect, axis)
        gap = olo - hi if sign > 0 else lo - ohi
        if gap < 0:
            continue
        plo, phi = _span(rect, cross)
        overlap = min(chi, phi) - max(clo, plo)
        offset = abs((plo + phi) / 2 - (clo + chi) / 2)
        score = (overlap <= 0, gap, offset)
        if best is None or score < best[0]:
            best = (score, index)
    return None if best is None else best[1]

