import os

# Cell -> unit indices, and the 27 units as cell lists.
R = [i // 9 for i in range(81)]
C = [i % 9 for i in range(81)]
B = [(i // 27) * 3 + (i % 9) // 3 for i in range(81)]
UNITS = [[r * 9 + c for c in range(9)] for r in range(9)] + \
        [[r * 9 + c for r in range(9)] for c in range(9)] + \
        [[i for i in range(81) if B[i] == b] for b in range(9)]
DIGIT = {1 << d: d + 1 for d in range(9)}
CELL = list(zip(range(81), R, C, B))
cand = [0] * 81  # scratch: candidate masks from the latest naked-single pass


def propagate(g, rm, cm, bm):
    """Fill forced cells (naked and hidden singles) in place.
    Returns None on contradiction, -1 when solved, else the cell to branch on."""
    while True:
        best = -1
        bestn = 10
        progress = False
        for i, r, c, b in CELL:
            if g[i]:
                continue
            m = ~(rm[r] | cm[c] | bm[b]) & 511
            if not m:
                return None
            cand[i] = m
            if m & (m - 1):
                n = m.bit_count()
                if n < bestn:
                    bestn = n
                    best = i
            else:
                g[i] = DIGIT[m]
                rm[r] |= m
                cm[c] |= m
                bm[b] |= m
                progress = True
        if best < 0:
            # Every cell was filled this pass or before; a last pass already validated them.
            if progress:
                continue
            return -1
        if progress:
            continue
        # Hidden singles: a digit with exactly one place left in a unit.
        # cand is exact until the first placement of this pass; recompute after it.
        for unit in UNITS:
            once = twice = done = 0
            for i in unit:
                if g[i]:
                    done |= 1 << (g[i] - 1)
                else:
                    m = ~(rm[R[i]] | cm[C[i]] | bm[B[i]]) & 511 if progress else cand[i]
                    cand[i] = m
                    twice |= once & m
                    once |= m
            if (once | done) != 511:
                return None
            hidden = once & ~twice
            if hidden:
                for i in unit:
                    if not g[i]:
                        m = cand[i] & hidden
                        if m:
                            if m & (m - 1):
                                return None  # two digits forced into one cell
                            g[i] = DIGIT[m]
                            rm[R[i]] |= m
                            cm[C[i]] |= m
                            bm[B[i]] |= m
                progress = True
        if not progress:
            return best


def solve(line, limit=1):
    """Return up to `limit` solutions of an 81-char grid string."""
    g = [ord(ch) - 48 for ch in line]
    rm = [0] * 9
    cm = [0] * 9
    bm = [0] * 9
    for i in range(81):
        if g[i]:
            m = 1 << (g[i] - 1)
            if rm[R[i]] & m or cm[C[i]] & m or bm[B[i]] & m:
                return []
            rm[R[i]] |= m
            cm[C[i]] |= m
            bm[B[i]] |= m
    out = []
    stack = [(g, rm, cm, bm)]
    while stack:
        g, rm, cm, bm = stack.pop()
        cell = propagate(g, rm, cm, bm)
        if cell is None:
            continue
        if cell < 0:
            out.append(''.join(map(str, g)))
            if len(out) >= limit:
                break
            continue
        r, c, b = R[cell], C[cell], B[cell]
        m = ~(rm[r] | cm[c] | bm[b]) & 511
        while m:
            bit = m & -m
            m ^= bit
            g2 = g[:]
            g2[cell] = DIGIT[bit]
            r2 = rm[:]
            c2 = cm[:]
            b2 = bm[:]
            r2[r] |= bit
            c2[c] |= bit
            b2[b] |= bit
            stack.append((g2, r2, c2, b2))
    return out


def main():
    names = os.listdir('/input')
    name = next(n for n in names if n.endswith('.in'))
    with open('/input/' + name) as f:
        lines = f.read().split()
    n = int(lines[0])
    res = [solve(s)[0] for s in lines[1:n + 1]]
    with open('/output/' + name[:-3] + '.out', 'w', newline='\n') as f:
        f.write('\n'.join(res) + '\n')


if __name__ == '__main__':
    main()
