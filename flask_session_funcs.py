"""مولّد تلقائياً — مكتبة flask_session لـ APL.

مكتبة flask_session للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_session، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_SESSION_FUNCS = {
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون": "flask_session.base.ServerSideSession",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_امسح": "flask_session.base.ServerSideSession.clear",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_جلب": "flask_session.base.ServerSideSession.get",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ضبط_افتراضي": "flask_session.base.ServerSideSession.setdefault",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك": "flask_session.base.ServerSideSessionInterface",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_افتح_سيسيون": "flask_session.base.ServerSideSessionInterface.open_session",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_ريجينيرات": "flask_session.base.ServerSideSessionInterface.regenerate",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_ساف_سيسيون": "flask_session.base.ServerSideSessionInterface.save_session",
    "فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_شاولد_ضبط_ستوراج": "flask_session.base.ServerSideSessionInterface.should_set_storage",
    "فلاسك_سيسيون_أساس_سيرياليزير": "flask_session.base.Serializer",
    "فلاسك_سيسيون_أساس_سيرياليزير_ديكود": "flask_session.base.Serializer.decode",
    "فلاسك_سيسيون_أساس_سيرياليزير_ينكود": "flask_session.base.Serializer.encode",
    "فلاسك_سيسيون_أساس_مسج_سبيك_سيرياليزير": "flask_session.base.MsgSpecSerializer",
    "فلاسك_سيسيون_أساس_مسج_سبيك_سيرياليزير_ديكود": "flask_session.base.MsgSpecSerializer.decode",
    "فلاسك_سيسيون_أساس_مسج_سبيك_سيرياليزير_ينكود": "flask_session.base.MsgSpecSerializer.encode",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس": "flask_session.defaults.Defaults",
    "فلاسك_سيسيون_ريديس_ريديس_ريديس_سيسيون": "flask_session.redis.redis.RedisSession",
    "فلاسك_سيسيون_ريديس_ريديس_ريديس_سيسيون_ينتيرفاك": "flask_session.redis.redis.RedisSessionInterface",
    "فلاسك_سيسيون_سقلالتشيمي_سقلالتشيمي_إنشاء_سيسيون_موديل": "flask_session.sqlalchemy.sqlalchemy.create_session_model",
    "فلاسك_سيسيون_سقلالتشيمي_سقلالتشيمي_سقل_التشيمي_سيسيون": "flask_session.sqlalchemy.sqlalchemy.SqlAlchemySession",
    "فلاسك_سيسيون_سقلالتشيمي_سقلالتشيمي_سقل_التشيمي_سيسيون_ينتيرفاك": "flask_session.sqlalchemy.sqlalchemy.SqlAlchemySessionInterface",
    "فلاسك_سيسيون_سيسيون": "flask_session.Session",
    "فلاسك_سيسيون_سيسيون_ينيت_اب": "flask_session.Session.init_app",
    "فلاسك_سيسيون_فيليسيستيم_فيليسيستيم_ملف_سيستيم_سيسيون": "flask_session.filesystem.filesystem.FileSystemSession",
    "فلاسك_سيسيون_فيليسيستيم_فيليسيستيم_ملف_سيستيم_سيسيون_ينتيرفاك": "flask_session.filesystem.filesystem.FileSystemSessionInterface",
    "فلاسك_سيسيون_كاتشيليب_كاتشيليب_ذاكرة_مؤقتة_ليب_سيسيون": "flask_session.cachelib.cachelib.CacheLibSession",
    "فلاسك_سيسيون_كاتشيليب_كاتشيليب_ذاكرة_مؤقتة_ليب_سيسيون_ينتيرفاك": "flask_session.cachelib.cachelib.CacheLibSessionInterface",
    "فلاسك_سيسيون_مونجودب_مونجودب_مونجو_DB_سيسيون": "flask_session.mongodb.mongodb.MongoDBSession",
    "فلاسك_سيسيون_مونجودب_مونجودب_مونجو_DB_سيسيون_ينتيرفاك": "flask_session.mongodb.mongodb.MongoDBSessionInterface",
    "فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول": "flask_session.memcached.memcached.MemcacheClientProtocol",
    "فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول_احذف": "flask_session.memcached.memcached.MemcacheClientProtocol.delete",
    "فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول_جلب": "flask_session.memcached.memcached.MemcacheClientProtocol.get",
    "فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول_ضبط": "flask_session.memcached.memcached.MemcacheClientProtocol.set",
    "فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتشيد_سيسيون": "flask_session.memcached.memcached.MemcachedSession",
    "فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتشيد_سيسيون_ينتيرفاك": "flask_session.memcached.memcached.MemcachedSessionInterface",
}

FLASK_SESSION_CONSTS = {
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_FILE_DIR": "flask_session.defaults.Defaults.SESSION_FILE_DIR",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_FILE_MODE": "flask_session.defaults.Defaults.SESSION_FILE_MODE",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_FILE_ثريشولد": "flask_session.defaults.Defaults.SESSION_FILE_THRESHOLD",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_ID_طول": "flask_session.defaults.Defaults.SESSION_ID_LENGTH",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_KEY_بريفيكس": "flask_session.defaults.Defaults.SESSION_KEY_PREFIX",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_TYPE": "flask_session.defaults.Defaults.SESSION_TYPE",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_USE_سيجنير": "flask_session.defaults.Defaults.SESSION_USE_SIGNER",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_بيرمانينت": "flask_session.defaults.Defaults.SESSION_PERMANENT",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_دينامودب_TABLE": "flask_session.defaults.Defaults.SESSION_DYNAMODB_TABLE",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_سقلالتشيمي_TABLE": "flask_session.defaults.Defaults.SESSION_SQLALCHEMY_TABLE",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_سيرياليزاتيون_فورمات": "flask_session.defaults.Defaults.SESSION_SERIALIZATION_FORMAT",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_مونجودب_DB": "flask_session.defaults.Defaults.SESSION_MONGODB_DB",
    "فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_مونجودب_كوليكت": "flask_session.defaults.Defaults.SESSION_MONGODB_COLLECT",
}

IMPORT_MODULES = ['flask_session', 'flask_session.base', 'flask_session.cachelib.cachelib', 'flask_session.defaults', 'flask_session.filesystem.filesystem', 'flask_session.memcached.memcached', 'flask_session.mongodb.mongodb', 'flask_session.redis.redis', 'flask_session.sqlalchemy.sqlalchemy']
IMPORT_CHECK = r"(?<![\w.])(?:flask_session)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_SESSION_HELP = [
    "# flask_session - مكتبة flask_session للغة APL",
]

_FLASK_SESSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_session_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_SESSION_CONSTS:
        return FLASK_SESSION_CONSTS[word]
    if word in FLASK_SESSION_FUNCS:
        return FLASK_SESSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_SESSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_SESSION_TOKEN.sub(_flask_session_replace, text)
