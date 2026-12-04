"""مولّد تلقائياً — مكتبة rbloom لـ APL.

مكتبة rbloom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rbloom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RBLOOM_FUNCS = {
    "ربلوم_بلوم": "rbloom.Bloom",
    "ربلوم_بلوم_أضف": "rbloom.Bloom.add",
    "ربلوم_بلوم_اتحاد": "rbloom.Bloom.union",
    "ربلوم_بلوم_امسح": "rbloom.Bloom.clear",
    "ربلوم_بلوم_انسخ": "rbloom.Bloom.copy",
    "ربلوم_بلوم_تقاطع": "rbloom.Bloom.intersection",
    "ربلوم_بلوم_تقاطع_حدّث": "rbloom.Bloom.intersection_update",
    "ربلوم_بلوم_جزئية": "rbloom.Bloom.issubset",
    "ربلوم_بلوم_حدّث": "rbloom.Bloom.update",
    "ربلوم_بلوم_حمّل": "rbloom.Bloom.load",
    "ربلوم_بلوم_حمّل_بايتات": "rbloom.Bloom.load_bytes",
    "ربلوم_بلوم_ساف": "rbloom.Bloom.save",
    "ربلوم_بلوم_ساف_بايتات": "rbloom.Bloom.save_bytes",
    "ربلوم_بلوم_شاملة": "rbloom.Bloom.issuperset",
}

RBLOOM_CONSTS = {
}

IMPORT_MODULES = ['rbloom']
IMPORT_CHECK = r"(?<![\w.])(?:rbloom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RBLOOM_HELP = [
    "# rbloom - مكتبة rbloom للغة APL",
]

_RBLOOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rbloom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RBLOOM_CONSTS:
        return RBLOOM_CONSTS[word]
    if word in RBLOOM_FUNCS:
        return RBLOOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RBLOOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RBLOOM_TOKEN.sub(_rbloom_replace, text)
