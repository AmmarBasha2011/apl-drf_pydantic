"""مولّد تلقائياً — مكتبة drf_pydantic لـ APL.

مكتبة drf_pydantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية drf_pydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRF_PYDANTIC_FUNCS = {
    "درف_بيدانتيك_أساس_سيرياليزير_درف_بيدانتيك_سيرياليزير": "drf_pydantic.base_serializer.DrfPydanticSerializer",
    "درف_بيدانتيك_أساس_سيرياليزير_درف_بيدانتيك_سيرياليزير_فاليدات": "drf_pydantic.base_serializer.DrfPydanticSerializer.validate",
    "درف_بيدانتيك_أساس_موديل_أساس_موديل": "drf_pydantic.base_model.BaseModel",
    "درف_بيدانتيك_أساس_موديل_موديل_ميتاكلاس": "drf_pydantic.base_model.ModelMetaclass",
    "درف_بيدانتيك_إعداد_درف_إعداد_قاموس": "drf_pydantic.config.DrfConfigDict",
    "درف_بيدانتيك_بارس_إنشاء_سيرياليزير_فروم_موديل": "drf_pydantic.parse.create_serializer_from_model",
    "درف_بيدانتيك_وتيلس_جلب_اتحاد_ميمبيرس": "drf_pydantic.utils.get_union_members",
    "درف_بيدانتيك_وتيلس_جلب_اتر_ونير": "drf_pydantic.utils.get_attr_owner",
    "درف_بيدانتيك_وتيلس_هل_سكالار": "drf_pydantic.utils.is_scalar",
    "درف_بيدانتيك_يرورس_فيلد_كونفيرسيون_خطأ": "drf_pydantic.errors.FieldConversionError",
    "درف_بيدانتيك_يرورس_موديل_كونفيرسيون_خطأ": "drf_pydantic.errors.ModelConversionError",
}

DRF_PYDANTIC_CONSTS = {
    "درف_بيدانتيك_وتيلس_TYPE_تشيكينج": "drf_pydantic.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['drf_pydantic', 'drf_pydantic.base_model', 'drf_pydantic.base_serializer', 'drf_pydantic.config', 'drf_pydantic.errors', 'drf_pydantic.parse', 'drf_pydantic.utils']
IMPORT_CHECK = r"(?<![\w.])(?:drf_pydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRF_PYDANTIC_HELP = [
    "# drf_pydantic - مكتبة drf_pydantic للغة APL",
]

_DRF_PYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _drf_pydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRF_PYDANTIC_CONSTS:
        return DRF_PYDANTIC_CONSTS[word]
    if word in DRF_PYDANTIC_FUNCS:
        return DRF_PYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRF_PYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRF_PYDANTIC_TOKEN.sub(_drf_pydantic_replace, text)
