"""مولّد تلقائياً — مكتبة setmycfdns لـ APL.

مكتبة cfdns للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cfdns، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETMYCFDNS_FUNCS = {
    "كفدنس_كف_دنس_AAA_اريك": "cfdns.cf_dns.AAAArec",
    "كفدنس_كف_دنس_CNAM_يريك": "cfdns.cf_dns.CNAMErec",
    "كفدنس_كف_دنس_C_فريك": "cfdns.cf_dns.CFrec",
    "كفدنس_كف_دنس_C_فريك_أضف": "cfdns.cf_dns.CFrec.add",
    "كفدنس_كف_دنس_C_فريك_جلب": "cfdns.cf_dns.CFrec.get",
    "كفدنس_كف_دنس_C_فريك_حدّث": "cfdns.cf_dns.CFrec.update",
    "كفدنس_كف_دنس_C_فريك_ريم": "cfdns.cf_dns.CFrec.rem",
    "كفدنس_كف_دنس_C_فزون": "cfdns.cf_dns.CFzone",
    "كفدنس_كف_دنس_C_فزون_إنشاء": "cfdns.cf_dns.CFzone.create",
    "كفدنس_كف_دنس_C_فزون_احذف": "cfdns.cf_dns.CFzone.delete",
    "كفدنس_كف_دنس_C_فزون_جلب": "cfdns.cf_dns.CFzone.get",
    "كفدنس_كف_دنس_C_فزون_جلب_زونيد": "cfdns.cf_dns.CFzone.get_zoneid",
    "كفدنس_كف_دنس_C_فزون_جلب_كل_زونيس": "cfdns.cf_dns.CFzone.get_all_zones",
    "كفدنس_كف_دنس_C_فزون_ضبط": "cfdns.cf_dns.CFzone.set",
    "كفدنس_كف_دنس_TX_تريك": "cfdns.cf_dns.TXTrec",
    "كفدنس_كف_دنس_اريك": "cfdns.cf_dns.Arec",
    "كفدنس_كف_دنس_زون_ينتري": "cfdns.cf_dns.Zone_entry",
}

SETMYCFDNS_CONSTS = {
    "كفدنس_ديبوجكف": "cfdns.DEBUGCF",
    "كفدنس_كف_دنس_ديبوجكف": "cfdns.cf_dns.DEBUGCF",
}

IMPORT_MODULES = ['cfdns', 'cfdns.cf_dns']
IMPORT_CHECK = r"(?<![\w.])(?:cfdns)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETMYCFDNS_HELP = [
    "# setmycfdns - مكتبة cfdns للغة APL",
]

_SETMYCFDNS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setmycfdns_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETMYCFDNS_CONSTS:
        return SETMYCFDNS_CONSTS[word]
    if word in SETMYCFDNS_FUNCS:
        return SETMYCFDNS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETMYCFDNS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETMYCFDNS_TOKEN.sub(_setmycfdns_replace, text)
