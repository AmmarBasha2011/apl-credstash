"""مولّد تلقائياً — مكتبة credstash لـ APL.

مكتبة credstash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية credstash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CREDSTASH_FUNCS = {
    "كريدستاش_إنشاء_دب_تابل": "credstash.createDdbTable",
    "كريدستاش_احذف_سيكريتس": "credstash.deleteSecrets",
    "كريدستاش_افتح_ايس_كتر_ليجاسي": "credstash.open_aes_ctr_legacy",
    "كريدستاش_اكتب_إعداد": "credstash.writeConfig",
    "كريدستاش_باديد_صحيح": "credstash.paddedInt",
    "كريدستاش_برينت_ستد_ير": "credstash.printStdErr",
    "كريدستاش_بوت_سيكريت": "credstash.putSecret",
    "كريدستاش_بوت_سيكريت_اكتيون": "credstash.putSecretAction",
    "كريدستاش_بوت_سيكريت_اوتوفيرسيون": "credstash.putSecretAutoversion",
    "كريدستاش_بوت_كل_سيكريتس_اكتيون": "credstash.putAllSecretsAction",
    "كريدستاش_جلب_اسوميرول_كريدينتيالس": "credstash.get_assumerole_credentials",
    "كريدستاش_جلب_بارسير": "credstash.get_parser",
    "كريدستاش_جلب_ديجيست": "credstash.get_digest",
    "كريدستاش_جلب_سيسيون": "credstash.get_session",
    "كريدستاش_جلب_سيسيون_بارامس": "credstash.get_session_params",
    "كريدستاش_جلب_سيكريت": "credstash.getSecret",
    "كريدستاش_جلب_سيكريت_اكتيون": "credstash.getSecretAction",
    "كريدستاش_جلب_كل_اكتيون": "credstash.getAllAction",
    "كريدستاش_جلب_كل_سيكريتس": "credstash.getAllSecrets",
    "كريدستاش_جلب_كمس_ريجيون": "credstash.getKmsRegion",
    "كريدستاش_جلب_هيغيست_فيرسيون": "credstash.getHighestVersion",
    "كريدستاش_حمّل_إعداد": "credstash.loadConfig",
    "كريدستاش_دوتينف_فرّغ": "credstash.dotenv_dump",
    "كريدستاش_ريسيت_سيسيونس": "credstash.reset_sessions",
    "كريدستاش_سيتوب_تسجيل": "credstash.setup_logging",
    "كريدستاش_سيل_ايس_كتر_ليجاسي": "credstash.seal_aes_ctr_legacy",
    "كريدستاش_ضبط_كمس_ريجيون": "credstash.setKmsRegion",
    "كريدستاش_عنصر_نوت_فاوند": "credstash.ItemNotFound",
    "كريدستاش_فاتال": "credstash.fatal",
    "كريدستاش_قائمة_سيكريتس": "credstash.listSecrets",
    "كريدستاش_قائمة_كريدينتيال_مفاتيح": "credstash.list_credential_keys",
    "كريدستاش_قائمة_كريدينتيالس": "credstash.list_credentials",
    "كريدستاش_قيمة_ور_فيلينام": "credstash.value_or_filename",
    "كريدستاش_كسف_فرّغ": "credstash.csv_dump",
    "كريدستاش_كلين_فيل": "credstash.clean_fail",
    "كريدستاش_كمس_خطأ": "credstash.KmsError",
    "كريدستاش_مفتاح_سيرفيك": "credstash.KeyService",
    "كريدستاش_مفتاح_سيرفيك_جينيرات_مفتاح_بيانات": "credstash.KeyService.generate_key_data",
    "كريدستاش_مفتاح_سيرفيك_ديكريبت": "credstash.KeyService.decrypt",
    "كريدستاش_مفتاح_قيمة_إلى_ديكتيوناري": "credstash.KeyValueToDictionary",
    "كريدستاش_مفتاح_قيمة_زوج": "credstash.key_value_pair",
    "كريدستاش_مين": "credstash.main",
    "كريدستاش_يكسباند_ويلدكارد": "credstash.expand_wildcard",
    "كريدستاش_ينتيجريتي_خطأ": "credstash.IntegrityError",
}

CREDSTASH_CONSTS = {
    "كريدستاش_CLI_ينفوكاتيون_TYPE": "credstash.CLI_INVOCATION_TYPE",
    "كريدستاش_LIB_ينفوكاتيون_TYPE": "credstash.LIB_INVOCATION_TYPE",
    "كريدستاش_NO_YAML": "credstash.NO_YAML",
    "كريدستاش_PAD_LEN": "credstash.PAD_LEN",
    "كريدستاش_افتراضي_ديجيست": "credstash.DEFAULT_DIGEST",
    "كريدستاش_افتراضي_ريجيون": "credstash.DEFAULT_REGION",
    "كريدستاش_ثريد_POOL_MAX_SIZE": "credstash.THREAD_POOL_MAX_SIZE",
    "كريدستاش_ليجاسي_NONCE": "credstash.LEGACY_NONCE",
    "كريدستاش_ويلدكارد_CHAR": "credstash.WILDCARD_CHAR",
}

IMPORT_MODULES = ['credstash']
IMPORT_CHECK = r"(?<![\w.])(?:credstash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CREDSTASH_HELP = [
    "# credstash - مكتبة credstash للغة APL",
]

_CREDSTASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _credstash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CREDSTASH_CONSTS:
        return CREDSTASH_CONSTS[word]
    if word in CREDSTASH_FUNCS:
        return CREDSTASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CREDSTASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CREDSTASH_TOKEN.sub(_credstash_replace, text)
