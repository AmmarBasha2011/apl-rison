"""مولّد تلقائياً — مكتبة rison لـ APL.

مكتبة rison للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rison، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RISON_FUNCS = {
    "ريسون_ديكودير_بارسير": "rison.decoder.Parser",
    "ريسون_ديكودير_بارسير_استثناء": "rison.decoder.ParserException",
    "ريسون_ديكودير_بارسير_اقرأ_قيمة": "rison.decoder.Parser.read_value",
    "ريسون_ديكودير_بارسير_التالي": "rison.decoder.Parser.next",
    "ريسون_ديكودير_بارسير_بارس": "rison.decoder.Parser.parse",
    "ريسون_ديكودير_بارسير_بارس_اري": "rison.decoder.Parser.parse_array",
    "ريسون_ديكودير_بارسير_بارس_افتح_بارين": "rison.decoder.Parser.parse_open_paren",
    "ريسون_ديكودير_بارسير_بارس_بانج": "rison.decoder.Parser.parse_bang",
    "ريسون_ديكودير_بارسير_بارس_رقم": "rison.decoder.Parser.parse_number",
    "ريسون_ديكودير_بارسير_بارس_سينجل_كوت": "rison.decoder.Parser.parse_single_quote",
    "ريسون_ديكودير_لودس": "rison.decoder.loads",
    "ريسون_ليكسيرس_A_ريسون_ليكسير": "rison.lexers.ARisonLexer",
    "ريسون_ليكسيرس_O_ريسون_ليكسير": "rison.lexers.ORisonLexer",
    "ريسون_ليكسيرس_ريسون_ليكسير": "rison.lexers.RisonLexer",
    "ريسون_وتيلس_كوت": "rison.utils.quote",
    "ريسون_ينكودير_دومبس": "rison.encoder.dumps",
    "ريسون_ينكودير_ينكود_اري": "rison.encoder.encode_array",
    "ريسون_ينكودير_ينكود_وبجيكت": "rison.encoder.encode_object",
    "ريسون_ينكودير_ينكود_وري": "rison.encoder.encode_uri",
    "ريسون_ينكودير_ينكودير": "rison.encoder.Encoder",
    "ريسون_ينكودير_ينكودير_رقم": "rison.encoder.Encoder.number",
    "ريسون_ينكودير_ينكودير_قائمة": "rison.encoder.Encoder.list",
    "ريسون_ينكودير_ينكودير_قاموس": "rison.encoder.Encoder.dict",
    "ريسون_ينكودير_ينكودير_لاشيء": "rison.encoder.Encoder.none",
    "ريسون_ينكودير_ينكودير_منطقي": "rison.encoder.Encoder.bool",
    "ريسون_ينكودير_ينكودير_نص": "rison.encoder.Encoder.string",
    "ريسون_ينكودير_ينكودير_ينكود": "rison.encoder.Encoder.encode",
    "ريسون_ينكودير_ينكودير_ينكودير": "rison.encoder.Encoder.encoder",
}

RISON_CONSTS = {
    "ريسون_ديكودير_وهيتيسباك": "rison.decoder.WHITESPACE",
    "ريسون_كونستانتس_IDRX": "rison.constants.IDRX",
    "ريسون_كونستانتس_NOT_يدتشار": "rison.constants.NOT_IDCHAR",
    "ريسون_كونستانتس_NOT_يدستارت": "rison.constants.NOT_IDSTART",
    "ريسون_كونستانتس_وهيتيسباك": "rison.constants.WHITESPACE",
    "ريسون_كونستانتس_يدتشار_بونكتواتيون": "rison.constants.IDCHAR_PUNCTUATION",
}

IMPORT_MODULES = ['rison', 'rison.constants', 'rison.decoder', 'rison.encoder', 'rison.lexers', 'rison.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rison)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RISON_HELP = [
    "# rison - مكتبة rison للغة APL",
]

_RISON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rison_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RISON_CONSTS:
        return RISON_CONSTS[word]
    if word in RISON_FUNCS:
        return RISON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RISON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RISON_TOKEN.sub(_rison_replace, text)
