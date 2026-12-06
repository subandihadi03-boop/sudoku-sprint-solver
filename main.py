import os

# Per-cell candidate masks (bit d = digit d+1); a placed cell holds a single bit.
UNITS = [tuple(range(r * 9, r * 9 + 9)) for r in range(9)] + [tuple(range(c, 81, 9)) for c in range(9)] + [
    tuple(s + d for d in (0, 1, 2, 9, 10, 11, 18, 19, 20)) for s in (0, 3, 6, 27, 30, 33, 54, 57, 60)]
CU = [(i // 9, 9 + i % 9, 18 + i // 27 * 3 + i % 9 // 3) for i in range(81)]  # the 3 unit indices of each cell
# PEERS[i]: the 20 other cells sharing a row, column or box with cell i, sorted. A literal, as building it costs
# more: it equals [sorted(set(UNITS[a] + UNITS[b] + UNITS[c]) - {i}) for i, (a, b, c) in enumerate(CU)] (test.py).
PEERS = b'\x01\x02\x03\x04\x05\x06\x07\x08\t\n\x0b\x12\x13\x14\x1b$-6?H\x00\x02\x03\x04\x05\x06\x07\x08\t\n\x0b\x12\x13\x14\x1c%.7@I\x00\x01\x03\x04\x05\x06\x07\x08\t\n\x0b\x12\x13\x14\x1d&/8AJ\x00\x01\x02\x04\x05\x06\x07\x08\x0c\r\x0e\x15\x16\x17\x1e\'09BK\x00\x01\x02\x03\x05\x06\x07\x08\x0c\r\x0e\x15\x16\x17\x1f(1:CL\x00\x01\x02\x03\x04\x06\x07\x08\x0c\r\x0e\x15\x16\x17 )2;DM\x00\x01\x02\x03\x04\x05\x07\x08\x0f\x10\x11\x18\x19\x1a!*3<EN\x00\x01\x02\x03\x04\x05\x06\x08\x0f\x10\x11\x18\x19\x1a"+4=FO\x00\x01\x02\x03\x04\x05\x06\x07\x0f\x10\x11\x18\x19\x1a#,5>GP\x00\x01\x02\n\x0b\x0c\r\x0e\x0f\x10\x11\x12\x13\x14\x1b$-6?H\x00\x01\x02\t\x0b\x0c\r\x0e\x0f\x10\x11\x12\x13\x14\x1c%.7@I\x00\x01\x02\t\n\x0c\r\x0e\x0f\x10\x11\x12\x13\x14\x1d&/8AJ\x03\x04\x05\t\n\x0b\r\x0e\x0f\x10\x11\x15\x16\x17\x1e\'09BK\x03\x04\x05\t\n\x0b\x0c\x0e\x0f\x10\x11\x15\x16\x17\x1f(1:CL\x03\x04\x05\t\n\x0b\x0c\r\x0f\x10\x11\x15\x16\x17 )2;DM\x06\x07\x08\t\n\x0b\x0c\r\x0e\x10\x11\x18\x19\x1a!*3<EN\x06\x07\x08\t\n\x0b\x0c\r\x0e\x0f\x11\x18\x19\x1a"+4=FO\x06\x07\x08\t\n\x0b\x0c\r\x0e\x0f\x10\x18\x19\x1a#,5>GP\x00\x01\x02\t\n\x0b\x13\x14\x15\x16\x17\x18\x19\x1a\x1b$-6?H\x00\x01\x02\t\n\x0b\x12\x14\x15\x16\x17\x18\x19\x1a\x1c%.7@I\x00\x01\x02\t\n\x0b\x12\x13\x15\x16\x17\x18\x19\x1a\x1d&/8AJ\x03\x04\x05\x0c\r\x0e\x12\x13\x14\x16\x17\x18\x19\x1a\x1e\'09BK\x03\x04\x05\x0c\r\x0e\x12\x13\x14\x15\x17\x18\x19\x1a\x1f(1:CL\x03\x04\x05\x0c\r\x0e\x12\x13\x14\x15\x16\x18\x19\x1a )2;DM\x06\x07\x08\x0f\x10\x11\x12\x13\x14\x15\x16\x17\x19\x1a!*3<EN\x06\x07\x08\x0f\x10\x11\x12\x13\x14\x15\x16\x17\x18\x1a"+4=FO\x06\x07\x08\x0f\x10\x11\x12\x13\x14\x15\x16\x17\x18\x19#,5>GP\x00\t\x12\x1c\x1d\x1e\x1f !"#$%&-./6?H\x01\n\x13\x1b\x1d\x1e\x1f !"#$%&-./7@I\x02\x0b\x14\x1b\x1c\x1e\x1f !"#$%&-./8AJ\x03\x0c\x15\x1b\x1c\x1d\x1f !"#\'()0129BK\x04\r\x16\x1b\x1c\x1d\x1e !"#\'()012:CL\x05\x0e\x17\x1b\x1c\x1d\x1e\x1f!"#\'()012;DM\x06\x0f\x18\x1b\x1c\x1d\x1e\x1f "#*+,345<EN\x07\x10\x19\x1b\x1c\x1d\x1e\x1f !#*+,345=FO\x08\x11\x1a\x1b\x1c\x1d\x1e\x1f !"*+,345>GP\x00\t\x12\x1b\x1c\x1d%&\'()*+,-./6?H\x01\n\x13\x1b\x1c\x1d$&\'()*+,-./7@I\x02\x0b\x14\x1b\x1c\x1d$%\'()*+,-./8AJ\x03\x0c\x15\x1e\x1f $%&()*+,0129BK\x04\r\x16\x1e\x1f $%&\')*+,012:CL\x05\x0e\x17\x1e\x1f $%&\'(*+,012;DM\x06\x0f\x18!"#$%&\'()+,345<EN\x07\x10\x19!"#$%&\'()*,345=FO\x08\x11\x1a!"#$%&\'()*+345>GP\x00\t\x12\x1b\x1c\x1d$%&./0123456?H\x01\n\x13\x1b\x1c\x1d$%&-/0123457@I\x02\x0b\x14\x1b\x1c\x1d$%&-.0123458AJ\x03\x0c\x15\x1e\x1f \'()-./123459BK\x04\r\x16\x1e\x1f \'()-./02345:CL\x05\x0e\x17\x1e\x1f \'()-./01345;DM\x06\x0f\x18!"#*+,-./01245<EN\x07\x10\x19!"#*+,-./01235=FO\x08\x11\x1a!"#*+,-./01234>GP\x00\t\x12\x1b$-789:;<=>?@AHIJ\x01\n\x13\x1c%.689:;<=>?@AHIJ\x02\x0b\x14\x1d&/679:;<=>?@AHIJ\x03\x0c\x15\x1e\'0678:;<=>BCDKLM\x04\r\x16\x1f(16789;<=>BCDKLM\x05\x0e\x17 )26789:<=>BCDKLM\x06\x0f\x18!*36789:;=>EFGNOP\x07\x10\x19"+46789:;<>EFGNOP\x08\x11\x1a#,56789:;<=EFGNOP\x00\t\x12\x1b$-678@ABCDEFGHIJ\x01\n\x13\x1c%.678?ABCDEFGHIJ\x02\x0b\x14\x1d&/678?@BCDEFGHIJ\x03\x0c\x15\x1e\'09:;?@ACDEFGKLM\x04\r\x16\x1f(19:;?@ABDEFGKLM\x05\x0e\x17 )29:;?@ABCEFGKLM\x06\x0f\x18!*3<=>?@ABCDFGNOP\x07\x10\x19"+4<=>?@ABCDEGNOP\x08\x11\x1a#,5<=>?@ABCDEFNOP\x00\t\x12\x1b$-678?@AIJKLMNOP\x01\n\x13\x1c%.678?@AHJKLMNOP\x02\x0b\x14\x1d&/678?@AHIKLMNOP\x03\x0c\x15\x1e\'09:;BCDHIJLMNOP\x04\r\x16\x1f(19:;BCDHIJKMNOP\x05\x0e\x17 )29:;BCDHIJKLNOP\x06\x0f\x18!*3<=>EFGHIJKLMOP\x07\x10\x19"+4<=>EFGHIJKLMNP\x08\x11\x1a#,5<=>EFGHIJKLMNO'
PEERS = [PEERS[k:k + 20] for k in range(0, 1620, 20)]
UCELLS = tuple(zip(UNITS, range(27)))
BITC = dict(zip('0123456789', (0, 1, 2, 4, 8, 16, 32, 64, 128, 256)))
POPX = [m.bit_count() if m & (m - 1) else 99 for m in range(512)]  # singles never chosen
CH = dict(zip((1, 2, 4, 8, 16, 32, 64, 128, 256), '123456789'))


def solve(line):
    """Return the solution string of an 81-char grid, or None."""
    g = list(map(BITC.__getitem__, line))
    rm = [sum(g[k:k + 9]) for k in range(0, 81, 9)]  # givens are distinct in a unit, so sum == or
    cm = [sum(g[k::9]) for k in range(9)]
    bm = [sum(g[k:k + 3]) + sum(g[k + 9:k + 12]) + sum(g[k + 18:k + 21]) for k in (0, 3, 6, 27, 30, 33, 54, 57, 60)]
    um = rm + cm + bm  # digits placed per unit
    g = [v or 511 - (um[a] | um[b] | um[c]) for v, (a, b, c) in zip(g, CU)]
    q = [i for i in range(81) if line[i] == '0' and not g[i] & (g[i] - 1)]
    solved = 81 - line.count('0')
    peers = PEERS
    ucells = UCELLS
    cu = CU
    stack = []
    pos = 0
    while True:
        ok = True
        while True:
            # Naked singles: eliminate each newly placed digit from its peers.
            while q:
                i = q.pop()
                solved += 1
                v = g[i]
                a, b, c = cu[i]
                um[a] |= v
                um[b] |= v
                um[c] |= v
                for p in peers[i]:
                    m = g[p]
                    if m & v:
                        m ^= v
                        if not m:
                            ok = False
                            break
                        g[p] = m
                        if not m & (m - 1):
                            q.append(p)
                if not ok:
                    break
            if not ok or solved == 81:
                break
            # Hidden singles: an unplaced digit with one place left in a unit.
            # Units are scanned cyclically; a find goes straight back to naked singles.
            n = 27
            while n:
                u, k = ucells[pos]
                pos += 1
                if pos == 27:
                    pos = 0
                once = twice = 0
                for i in u:
                    m = g[i]
                    twice |= once & m
                    once |= m
                if once != 511:
                    ok = False
                    break
                h = once & ~twice & ~um[k]
                if h:
                    for i in u:
                        m = g[i]
                        x = m & h
                        if x and x != m:
                            if x & (x - 1):
                                ok = False
                                break
                            g[i] = x
                            q.append(i)
                    break
                n -= 1
            if not ok or not q:
                break
        if ok:
            if solved == 81:
                return ''.join(map(CH.__getitem__, g))
            pc = list(map(POPX.__getitem__, g))
            best = pc.index(min(pc))
            m = g[best]
            while m:
                bit = m & -m
                m ^= bit
                g2 = g[:]
                g2[best] = bit
                stack.append((g2, um[:], best, solved))
        if not stack:
            return None
        g, um, i, solved = stack.pop()
        q = [i]


def main():
    name = next(n for n in os.listdir('/input') if n.endswith('.in'))
    with open('/input/' + name) as f:
        lines = f.read().split()
    out = [solve(s) for s in lines[1:int(lines[0]) + 1]]
    with open('/output/' + name[:-3] + '.out', 'w', newline='\n') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
