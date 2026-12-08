"""مولّد تلقائياً — مكتبة nzgeom لـ APL.

مكتبة nzgeom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nzgeom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NZGEOM_FUNCS = {
    "نزجيوم_ريجيونس_NZ_ريجيونس": "nzgeom.regions.NZRegions",
    "نزجيوم_ريجيونس_NZ_ريجيونس_جلب_ريجيون_بوليجون": "nzgeom.regions.NZRegions.get_region_polygon",
    "نزجيوم_ريجيونس_NZ_ريجيونس_جلب_ريجيون_جيوداتافرام": "nzgeom.regions.NZRegions.get_region_geodataframe",
    "نزجيوم_ريجيونس_NZ_ريجيونس_قائمة_ريجيونس": "nzgeom.regions.NZRegions.list_regions",
    "نزجيوم_كوستلينيس_جلب_NZ_كوستلينيس": "nzgeom.coastlines.get_NZ_coastlines",
}

NZGEOM_CONSTS = {
    "نزجيوم_كوستلينيس_لاتلون": "nzgeom.coastlines.LATLON",
}

IMPORT_MODULES = ['nzgeom', 'nzgeom.coastlines', 'nzgeom.regions']
IMPORT_CHECK = r"(?<![\w.])(?:nzgeom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NZGEOM_HELP = [
    "# nzgeom - مكتبة nzgeom للغة APL",
]

_NZGEOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nzgeom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NZGEOM_CONSTS:
        return NZGEOM_CONSTS[word]
    if word in NZGEOM_FUNCS:
        return NZGEOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NZGEOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NZGEOM_TOKEN.sub(_nzgeom_replace, text)
