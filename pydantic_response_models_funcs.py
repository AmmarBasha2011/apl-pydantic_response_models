"""مولّد تلقائياً — مكتبة pydantic_response_models لـ APL.

مكتبة pydantic_response_models للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_response_models، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_RESPONSE_MODELS_FUNCS = {
    "بيدانتيك_ريسبونس_موديلس_ريسبونسيس_باجيناتيد_ريسبونس": "pydantic_response_models.responses.PaginatedResponse",
    "بيدانتيك_ريسبونس_موديلس_ريسبونسيس_خطأ_ديتيل": "pydantic_response_models.responses.ErrorDetail",
    "بيدانتيك_ريسبونس_موديلس_ريسبونسيس_خطأ_ريسبونس": "pydantic_response_models.responses.ErrorResponse",
    "بيدانتيك_ريسبونس_موديلس_ريسبونسيس_سوكسيس_ريسبونس": "pydantic_response_models.responses.SuccessResponse",
    "بيدانتيك_ريسبونس_موديلس_ريسبونسيس_ميساج_ريسبونس": "pydantic_response_models.responses.MessageResponse",
    "بيدانتيك_ريسبونس_موديلس_فيلدس_توكين_فيلد": "pydantic_response_models.fields.token_field",
    "بيدانتيك_ريسبونس_موديلس_فيلدس_يميل_فيلد": "pydantic_response_models.fields.email_field",
}

PYDANTIC_RESPONSE_MODELS_CONSTS = {
}

IMPORT_MODULES = ['pydantic_response_models', 'pydantic_response_models.fields', 'pydantic_response_models.responses']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_response_models)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_RESPONSE_MODELS_HELP = [
    "# pydantic_response_models - مكتبة pydantic_response_models للغة APL",
]

_PYDANTIC_RESPONSE_MODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_response_models_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_RESPONSE_MODELS_CONSTS:
        return PYDANTIC_RESPONSE_MODELS_CONSTS[word]
    if word in PYDANTIC_RESPONSE_MODELS_FUNCS:
        return PYDANTIC_RESPONSE_MODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_RESPONSE_MODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_RESPONSE_MODELS_TOKEN.sub(_pydantic_response_models_replace, text)
