QS, FC = [], []
def q(sec, text, ans, wrong, why=""): QS.append([sec, text, ans, list(wrong), why])
def m(sec, text, rows, why=""): QS.append([sec, text, " | ".join(r[1] for r in rows), [], why, False, [list(r) for r in rows]])
def f(sec, front, back): FC.append([sec, front, back, [], ""])
def fm(sec, front, rows): FC.append([sec, front, " | ".join(r[1] for r in rows), [], "", False, [list(r) for r in rows]])
