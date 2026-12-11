"""مولّد تلقائياً — مكتبة xclienttransaction لـ APL.

مكتبة x_client_transaction للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية x_client_transaction، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XCLIENTTRANSACTION_FUNCS = {
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون": "x_client_transaction.transaction.ClientTransaction",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_انيمات": "x_client_transaction.transaction.ClientTransaction.animate",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_جلب_2_د_اري": "x_client_transaction.transaction.ClientTransaction.get_2d_array",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_جلب_انيماتيون_مفتاح": "x_client_transaction.transaction.ClientTransaction.get_animation_key",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_جلب_فراميس": "x_client_transaction.transaction.ClientTransaction.get_frames",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_جلب_مفتاح": "x_client_transaction.transaction.ClientTransaction.get_key",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_جلب_مفتاح_بايتات": "x_client_transaction.transaction.ClientTransaction.get_key_bytes",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_جلب_ينديسيس": "x_client_transaction.transaction.ClientTransaction.get_indices",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_جينيرات_ترانساكتيون_يد": "x_client_transaction.transaction.ClientTransaction.generate_transaction_id",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_كلينت_ترانساكتيون_سولف": "x_client_transaction.transaction.ClientTransaction.solve",
    "كس_كلينت_ترانساكتيون_روتاتيون_كونفيرت_روتاتيون_إلى_ماتريكس": "x_client_transaction.rotation.convertRotationToMatrix",
    "كس_كلينت_ترانساكتيون_روتاتيون_كونفيرت_روتاتيون_إلى_ماتريكس_2": "x_client_transaction.rotation.convert_rotation_to_matrix",
    "كس_كلينت_ترانساكتيون_كوبيك_كورف_كوبيك": "x_client_transaction.cubic_curve.Cubic",
    "كس_كلينت_ترانساكتيون_كوبيك_كورف_كوبيك_جلب_قيمة": "x_client_transaction.cubic_curve.Cubic.get_value",
    "كس_كلينت_ترانساكتيون_كوبيك_كورف_كوبيك_كالكولات": "x_client_transaction.cubic_curve.Cubic.calculate",
    "كس_كلينت_ترانساكتيون_وتيلس_أساس_64_ديكود": "x_client_transaction.utils.base64_decode",
    "كس_كلينت_ترانساكتيون_وتيلس_أساس_64_ينكود": "x_client_transaction.utils.base64_encode",
    "كس_كلينت_ترانساكتيون_وتيلس_جلب_ميجراتيون_فورم": "x_client_transaction.utils.get_migration_form",
    "كس_كلينت_ترانساكتيون_وتيلس_جلب_ميجراتيون_ورل": "x_client_transaction.utils.get_migration_url",
    "كس_كلينت_ترانساكتيون_وتيلس_جلب_ونديماند_ملف_ورل": "x_client_transaction.utils.get_ondemand_file_url",
    "كس_كلينت_ترانساكتيون_وتيلس_جينيرات_هيديرس": "x_client_transaction.utils.generate_headers",
    "كس_كلينت_ترانساكتيون_وتيلس_عشري_إلى_هيكس": "x_client_transaction.utils.float_to_hex",
    "كس_كلينت_ترانساكتيون_وتيلس_فاليدات_ريسبونس": "x_client_transaction.utils.validate_response",
    "كس_كلينت_ترانساكتيون_وتيلس_ماث": "x_client_transaction.utils.Math",
    "كس_كلينت_ترانساكتيون_وتيلس_ماث_راوند": "x_client_transaction.utils.Math.round",
    "كس_كلينت_ترانساكتيون_وتيلس_هاندل_كس_ميجراتيون": "x_client_transaction.utils.handle_x_migration",
    "كس_كلينت_ترانساكتيون_وتيلس_هاندل_كس_ميجراتيون_اسينك": "x_client_transaction.utils.handle_x_migration_async",
    "كس_كلينت_ترانساكتيون_وتيلس_هل_ود": "x_client_transaction.utils.is_odd",
    "كس_كلينت_ترانساكتيون_ينتيربولات_ينتيربولات": "x_client_transaction.interpolate.interpolate",
    "كس_كلينت_ترانساكتيون_ينتيربولات_ينتيربولات_نوم": "x_client_transaction.interpolate.interpolate_num",
}

XCLIENTTRANSACTION_CONSTS = {
    "كس_كلينت_ترانساكتيون_ترانساكتيون_اديتيونال_عشوائي_رقم": "x_client_transaction.transaction.ADDITIONAL_RANDOM_NUMBER",
    "كس_كلينت_ترانساكتيون_ترانساكتيون_افتراضي_كيورد": "x_client_transaction.transaction.DEFAULT_KEYWORD",
    "كس_كلينت_ترانساكتيون_كونستانتس_ON_ديماند_FILE_URL": "x_client_transaction.constants.ON_DEMAND_FILE_URL",
    "كس_كلينت_ترانساكتيون_كونستانتس_ON_ديماند_HASH_باتيرن": "x_client_transaction.constants.ON_DEMAND_HASH_PATTERN",
    "كس_كلينت_ترانساكتيون_كونستانتس_اديتيونال_عشوائي_رقم": "x_client_transaction.constants.ADDITIONAL_RANDOM_NUMBER",
    "كس_كلينت_ترانساكتيون_كونستانتس_افتراضي_كيورد": "x_client_transaction.constants.DEFAULT_KEYWORD",
    "كس_كلينت_ترانساكتيون_وتيلس_ON_ديماند_FILE_URL": "x_client_transaction.utils.ON_DEMAND_FILE_URL",
    "كس_كلينت_ترانساكتيون_وتيلس_ON_ديماند_HASH_باتيرن": "x_client_transaction.utils.ON_DEMAND_HASH_PATTERN",
}

IMPORT_MODULES = ['x_client_transaction', 'x_client_transaction.constants', 'x_client_transaction.cubic_curve', 'x_client_transaction.interpolate', 'x_client_transaction.rotation', 'x_client_transaction.transaction', 'x_client_transaction.utils']
IMPORT_CHECK = r"(?<![\w.])(?:x_client_transaction)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XCLIENTTRANSACTION_HELP = [
    "# xclienttransaction - مكتبة x_client_transaction للغة APL",
]

_XCLIENTTRANSACTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xclienttransaction_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XCLIENTTRANSACTION_CONSTS:
        return XCLIENTTRANSACTION_CONSTS[word]
    if word in XCLIENTTRANSACTION_FUNCS:
        return XCLIENTTRANSACTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XCLIENTTRANSACTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XCLIENTTRANSACTION_TOKEN.sub(_xclienttransaction_replace, text)
