"""مولّد تلقائياً — مكتبة plantuml لـ APL.

مكتبة plantuml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plantuml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLANTUML_FUNCS = {
    "بلانتومل_بلانت_UML": "plantuml.PlantUML",
    "بلانتومل_بلانت_UML_بروسيسيس": "plantuml.PlantUML.processes",
    "بلانتومل_بلانت_UML_بروسيسيس_ملف": "plantuml.PlantUML.processes_file",
    "بلانتومل_بلانت_UML_جلب_ورل": "plantuml.PlantUML.get_url",
    "بلانتومل_بلانت_UML_خطأ": "plantuml.PlantUMLError",
    "بلانتومل_بلانت_UML_كونيكتيون_خطأ": "plantuml.PlantUMLConnectionError",
    "بلانتومل_بلانت_وملهتب_خطأ": "plantuml.PlantUMLHTTPError",
    "بلانتومل_ديفلات_اند_ينكود": "plantuml.deflate_and_encode",
    "بلانتومل_مين": "plantuml.main",
}

PLANTUML_CONSTS = {
}

IMPORT_MODULES = ['plantuml']
IMPORT_CHECK = r"(?<![\w.])(?:plantuml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLANTUML_HELP = [
    "# plantuml - مكتبة plantuml للغة APL",
]

_PLANTUML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plantuml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLANTUML_CONSTS:
        return PLANTUML_CONSTS[word]
    if word in PLANTUML_FUNCS:
        return PLANTUML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLANTUML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLANTUML_TOKEN.sub(_plantuml_replace, text)
