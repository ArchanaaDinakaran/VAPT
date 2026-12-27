"""Compact question-bank helpers. Each module file appends to BANK via these helpers.
d = difficulty 1 (easy) 2 (medium) 3 (hard)
"""
BANK = []
_ctx = {"module": None, "topic": None}

def mod(m):
    _ctx["module"] = m

def topic(t):
    _ctx["topic"] = t

def _add(d, typ, q, exp, tags=None, **kw):
    item = {"module": _ctx["module"], "topic": _ctx["topic"], "d": d, "type": typ, "q": q.strip(), "exp": exp.strip()}
    if tags:
        item["tags"] = tags
    item.update(kw)
    BANK.append(item)

def M(d, q, opts, a, exp, tags=None):
    """single-answer multiple choice; a = index of correct option"""
    _add(d, "mcq", q, exp, tags, opts=opts, a=a)

def MS(d, q, opts, a, exp, tags=None):
    """multi-select; a = list of correct indexes"""
    _add(d, "multi", q, exp, tags, opts=opts, a=sorted(a))

def TF(d, q, truth, exp, tags=None):
    _add(d, "mcq", q, exp, tags, opts=["True", "False"], a=0 if truth else 1, tf=True)

def O(d, q, items, exp, tags=None):
    """ordering; items given in CORRECT order, app shuffles"""
    _add(d, "order", q, exp, tags, items=items)

def X(d, q, pairs, exp, tags=None):
    """matching; pairs = [(left, right), ...]"""
    _add(d, "match", q, exp, tags, pairs=[list(p) for p in pairs])

def T(d, q, answers, exp, hint="", tags=None):
    """terminal / type-the-answer; answers = accepted strings (compared normalised)"""
    _add(d, "term", q, exp, tags, answers=answers, hint=hint)

def OUT(d, q, block, opts, a, exp, tags=None):
    """read tool output then answer"""
    _add(d, "output", q, exp, tags, block=block.strip("\n"), opts=opts, a=a)

def S(d, q, lines, a, exp, lang="php", tags=None):
    """spot the vulnerable line(s); lines = list of code lines, a = list of 0-based vulnerable indexes"""
    _add(d, "spot", q, exp, tags, lines=lines, a=sorted(a), lang=lang)
