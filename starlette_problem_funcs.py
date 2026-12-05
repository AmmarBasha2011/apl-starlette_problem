"""مولّد تلقائياً — مكتبة starlette_problem لـ APL.

مكتبة starlette_problem للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية starlette_problem، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STARLETTE_PROBLEM_FUNCS = {
    "ستارليت_بروبليم_ستشيماس_افتح_API_جسون_ريسبونس": "starlette_problem.schemas.OpenAPIJsonResponse",
    "ستارليت_بروبليم_ستشيماس_افتح_API_جسون_ريسبونس_ريندير": "starlette_problem.schemas.OpenAPIJsonResponse.render",
    "ستارليت_بروبليم_ستشيماس_ستشيما_جينيراتور": "starlette_problem.schemas.SchemaGenerator",
    "ستارليت_بروبليم_ستشيماس_ستشيما_جينيراتور_افتح_API_جسون_ريسبونس": "starlette_problem.schemas.SchemaGenerator.OpenAPIJsonResponse",
    "ستارليت_بروبليم_ستشيماس_ستشيما_جينيراتور_جلب_ستشيما": "starlette_problem.schemas.SchemaGenerator.get_schema",
    "ستارليت_بروبليم_كورس_كورس_كونفيجوراتيون": "starlette_problem.cors.CorsConfiguration",
    "ستارليت_بروبليم_هاندلير_أضف_استثناء_هاندلير": "starlette_problem.handler.add_exception_handler",
    "ستارليت_بروبليم_هاندلير_استثناء_هاندلير": "starlette_problem.handler.ExceptionHandler",
    "ستارليت_بروبليم_هاندلير_ستريب_يكستراس_بوست_هوك": "starlette_problem.handler.StripExtrasPostHook",
    "ستارليت_بروبليم_هاندلير_كورس_بوست_هوك": "starlette_problem.handler.CorsPostHook",
    "ستارليت_بروبليم_هاندلير_هتب_استثناء_هاندلير": "starlette_problem.handler.http_exception_handler_",
    "ستارليت_بروبليم_وتيل_كونفيرت_ستاتوس_كود": "starlette_problem.util.convert_status_code",
}

STARLETTE_PROBLEM_CONSTS = {
}

IMPORT_MODULES = ['starlette_problem', 'starlette_problem.cors', 'starlette_problem.handler', 'starlette_problem.schemas', 'starlette_problem.util']
IMPORT_CHECK = r"(?<![\w.])(?:starlette_problem)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STARLETTE_PROBLEM_HELP = [
    "# starlette_problem - مكتبة starlette_problem للغة APL",
]

_STARLETTE_PROBLEM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _starlette_problem_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STARLETTE_PROBLEM_CONSTS:
        return STARLETTE_PROBLEM_CONSTS[word]
    if word in STARLETTE_PROBLEM_FUNCS:
        return STARLETTE_PROBLEM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STARLETTE_PROBLEM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STARLETTE_PROBLEM_TOKEN.sub(_starlette_problem_replace, text)
