"""مولّد تلقائياً — مكتبة keeper_mlkem لـ APL.

مكتبة mlkem للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mlkem، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KEEPER_MLKEM_FUNCS = {
    "ملكيم_فاستماث_أضف_بولي": "mlkem.fastmath.add_poly",
    "ملكيم_فاستماث_أضف_ماتريكس": "mlkem.fastmath.add_matrix",
    "ملكيم_فاستماث_بيت_ديكود_بولي": "mlkem.fastmath.byte_decode_poly",
    "ملكيم_فاستماث_بيت_ديكود_ماتريكس": "mlkem.fastmath.byte_decode_matrix",
    "ملكيم_فاستماث_بيت_ينكود_بولي": "mlkem.fastmath.byte_encode_poly",
    "ملكيم_فاستماث_بيت_ينكود_ماتريكس": "mlkem.fastmath.byte_encode_matrix",
    "ملكيم_فاستماث_ديكومبريس_بولي": "mlkem.fastmath.decompress_poly",
    "ملكيم_فاستماث_ديكومبريس_ماتريكس": "mlkem.fastmath.decompress_matrix",
    "ملكيم_فاستماث_سوب_بولي": "mlkem.fastmath.sub_poly",
    "ملكيم_فاستماث_طبّق_نت_ماتريكس": "mlkem.fastmath.map_ntt_matrix",
    "ملكيم_فاستماث_طبّق_نت_ينف_ماتريكس": "mlkem.fastmath.map_ntt_inv_matrix",
    "ملكيم_فاستماث_عينة_بولي_كبد": "mlkem.fastmath.sample_poly_cbd",
    "ملكيم_فاستماث_عينة_نت": "mlkem.fastmath.sample_ntt",
    "ملكيم_فاستماث_كومبريس_بولي": "mlkem.fastmath.compress_poly",
    "ملكيم_فاستماث_كومبريس_ماتريكس": "mlkem.fastmath.compress_matrix",
    "ملكيم_فاستماث_مول_ماتريكس": "mlkem.fastmath.mul_matrix",
    "ملكيم_فاستماث_نت_ينف": "mlkem.fastmath.ntt_inv",
    "ملكيم_ملكيم_كور_MLKEM_باراميتير_ضبط": "mlkem.mlkem_core.MLKEMParameterSet",
    "ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون": "mlkem.mlkem_core.MLKEMImplementation",
    "ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون_ديكريبت": "mlkem.mlkem_core.MLKEMImplementation.decrypt",
    "ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون_مفتاح_جين": "mlkem.mlkem_core.MLKEMImplementation.key_gen",
    "ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون_ينكريبت": "mlkem.mlkem_core.MLKEMImplementation.encrypt",
    "ملكيم_ملكيم_كور_ML_KEM": "mlkem.mlkem_core.ML_KEM",
    "ملكيم_ملكيم_كور_ML_KEM_ديكابس": "mlkem.mlkem_core.ML_KEM.decaps",
    "ملكيم_ملكيم_كور_ML_KEM_مفتاح_جين": "mlkem.mlkem_core.ML_KEM.key_gen",
    "ملكيم_ملكيم_كور_ML_KEM_ينكابس": "mlkem.mlkem_core.ML_KEM.encaps",
    "ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس": "mlkem.mlkem_core.CryptographicHashFunctions",
    "ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_برف": "mlkem.mlkem_core.CryptographicHashFunctions.prf",
    "ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_هاش_ج": "mlkem.mlkem_core.CryptographicHashFunctions.hash_g",
    "ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_هاش_ج_2": "mlkem.mlkem_core.CryptographicHashFunctions.hash_j",
    "ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_هاش_ه": "mlkem.mlkem_core.CryptographicHashFunctions.hash_h",
}

KEEPER_MLKEM_CONSTS = {
}

IMPORT_MODULES = ['mlkem', 'mlkem.fastmath', 'mlkem.mlkem_core']
IMPORT_CHECK = r"(?<![\w.])(?:mlkem)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KEEPER_MLKEM_HELP = [
    "# keeper_mlkem - مكتبة mlkem للغة APL",
]

_KEEPER_MLKEM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _keeper_mlkem_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KEEPER_MLKEM_CONSTS:
        return KEEPER_MLKEM_CONSTS[word]
    if word in KEEPER_MLKEM_FUNCS:
        return KEEPER_MLKEM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KEEPER_MLKEM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KEEPER_MLKEM_TOKEN.sub(_keeper_mlkem_replace, text)
