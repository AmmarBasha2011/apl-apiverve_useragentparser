"""مولّد تلقائياً — مكتبة apiverve_useragentparser لـ APL.

مكتبة apiverve_useragentparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_useragentparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_USERAGENTPARSER_FUNCS = {
    "ابيفيرف_وسيراجينتبارسير_ابي_كلينت_فاليداتيون_خطأ": "apiverve_useragentparser.apiClient.ValidationError",
    "ابيفيرف_وسيراجينتبارسير_ابي_كلينت_وسيراجينتبارسير_API_كلينت": "apiverve_useragentparser.apiClient.UseragentparserAPIClient",
    "ابيفيرف_وسيراجينتبارسير_ابي_كلينت_وسيراجينتبارسير_API_كلينت_أغلق": "apiverve_useragentparser.apiClient.UseragentparserAPIClient.close",
    "ابيفيرف_وسيراجينتبارسير_ابي_كلينت_وسيراجينتبارسير_API_كلينت_خطأ": "apiverve_useragentparser.apiClient.UseragentparserAPIClientError",
    "ابيفيرف_وسيراجينتبارسير_ابي_كلينت_وسيراجينتبارسير_API_كلينت_يكسيكوت": "apiverve_useragentparser.apiClient.UseragentparserAPIClient.execute",
    "ابيفيرف_وسيراجينتبارسير_يكسيبتيونس_وسيراجينتبارسير_وسير_اجينت_بارسير_API_خطأ": "apiverve_useragentparser.exceptions.UseragentparserUserAgentParserAPIError",
}

APIVERVE_USERAGENTPARSER_CONSTS = {
}

IMPORT_MODULES = ['apiverve_useragentparser', 'apiverve_useragentparser.apiClient', 'apiverve_useragentparser.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_useragentparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_USERAGENTPARSER_HELP = [
    "# apiverve_useragentparser - مكتبة apiverve_useragentparser للغة APL",
]

_APIVERVE_USERAGENTPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_useragentparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_USERAGENTPARSER_CONSTS:
        return APIVERVE_USERAGENTPARSER_CONSTS[word]
    if word in APIVERVE_USERAGENTPARSER_FUNCS:
        return APIVERVE_USERAGENTPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_USERAGENTPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_USERAGENTPARSER_TOKEN.sub(_apiverve_useragentparser_replace, text)
