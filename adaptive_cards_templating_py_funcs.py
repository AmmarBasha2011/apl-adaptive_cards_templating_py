"""مولّد تلقائياً — مكتبة adaptive_cards_templating_py لـ APL.

مكتبة adaptive_cards_templating_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adaptive_cards_templating_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAPTIVE_CARDS_TEMPLATING_PY_FUNCS = {
    "ادابتيف_كاردس_تيمبلاتينج_بي_بريبويلت_فونكتيونس_بريبويلت_فونكتيونس": "adaptive_cards_templating_py.prebuilt_functions.PrebuiltFunctions",
    "ادابتيف_كاردس_تيمبلاتينج_بي_بريبويلت_فونكتيونس_بريبويلت_فونكتيونس_أضف_فونكتيونس_إلى_سكوب": "adaptive_cards_templating_py.prebuilt_functions.PrebuiltFunctions.add_functions_to_scope",
    "ادابتيف_كاردس_تيمبلاتينج_بي_بريبويلت_فونكتيونس_بريبويلت_فونكتيونس_سانيتيز_يكسبر": "adaptive_cards_templating_py.prebuilt_functions.PrebuiltFunctions.sanitize_expr",
    "ادابتيف_كاردس_تيمبلاتينج_بي_تيمبلات_ينجين_تيمبلات": "adaptive_cards_templating_py.template_engine.Template",
    "ادابتيف_كاردس_تيمبلاتينج_بي_تيمبلات_ينجين_تيمبلات_يكسباند": "adaptive_cards_templating_py.template_engine.Template.expand",
    "ادابتيف_كاردس_تيمبلاتينج_بي_دوت_قاموس_دوت_قاموس": "adaptive_cards_templating_py.dot_dict.DotDict",
    "ادابتيف_كاردس_تيمبلاتينج_بي_دوت_قاموس_دوت_قاموس_وراب_وبجيكت": "adaptive_cards_templating_py.dot_dict.DotDict.wrap_object",
    "ادابتيف_كاردس_تيمبلاتينج_بي_دوت_قاموس_طول_قائمة": "adaptive_cards_templating_py.dot_dict.LengthList",
}

ADAPTIVE_CARDS_TEMPLATING_PY_CONSTS = {
    "ادابتيف_كاردس_تيمبلاتينج_بي_تيمبلات_ينجين_تيمبلات_يكسبريسيون_باتيرن": "adaptive_cards_templating_py.template_engine.Template.EXPRESSION_PATTERN",
}

IMPORT_MODULES = ['adaptive_cards_templating_py', 'adaptive_cards_templating_py.dot_dict', 'adaptive_cards_templating_py.prebuilt_functions', 'adaptive_cards_templating_py.template_engine']
IMPORT_CHECK = r"(?<![\w.])(?:adaptive_cards_templating_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAPTIVE_CARDS_TEMPLATING_PY_HELP = [
    "# adaptive_cards_templating_py - مكتبة adaptive_cards_templating_py للغة APL",
]

_ADAPTIVE_CARDS_TEMPLATING_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adaptive_cards_templating_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAPTIVE_CARDS_TEMPLATING_PY_CONSTS:
        return ADAPTIVE_CARDS_TEMPLATING_PY_CONSTS[word]
    if word in ADAPTIVE_CARDS_TEMPLATING_PY_FUNCS:
        return ADAPTIVE_CARDS_TEMPLATING_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAPTIVE_CARDS_TEMPLATING_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAPTIVE_CARDS_TEMPLATING_PY_TOKEN.sub(_adaptive_cards_templating_py_replace, text)
