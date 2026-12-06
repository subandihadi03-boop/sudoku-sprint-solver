"""Self-check of main.py's tables and solver: python test.py"""
import main as M

assert [list(p) for p in M.PEERS] == [sorted(set(M.UNITS[a] + M.UNITS[b] + M.UNITS[c]) - {i})
                                      for i, (a, b, c) in enumerate(M.CU)]
assert all(k in M.CU[i] for k, u in enumerate(M.UNITS) for i in u)
g = "000000010400000000020000000000050407008000300001090000300400200050100000000806000"
assert M.solve(g) == "693784512487512936125963874932651487568247391741398625319475268856129743274836159"
print('ok')
