# مكتبة flask_session للغة APL

مكتبة flask_session للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flask_session`.

## التثبيت

```
عمار مكتبة تحميل flask_session
```

أو من داخل مشروعك:

```apl
استورد flask_session
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flask_session`، فلازم تكون متسطبة:

```
pip install Flask-Session
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 35، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون` | `flask_session.base.ServerSideSession` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_امسح` | `flask_session.base.ServerSideSession.clear` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_جلب` | `flask_session.base.ServerSideSession.get` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ضبط_افتراضي` | `flask_session.base.ServerSideSession.setdefault` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك` | `flask_session.base.ServerSideSessionInterface` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_افتح_سيسيون` | `flask_session.base.ServerSideSessionInterface.open_session` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_ريجينيرات` | `flask_session.base.ServerSideSessionInterface.regenerate` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_ساف_سيسيون` | `flask_session.base.ServerSideSessionInterface.save_session` | دالة |
| `فلاسك_سيسيون_أساس_سيرفير_سيد_سيسيون_ينتيرفاك_شاولد_ضبط_ستوراج` | `flask_session.base.ServerSideSessionInterface.should_set_storage` | دالة |
| `فلاسك_سيسيون_أساس_سيرياليزير` | `flask_session.base.Serializer` | دالة |
| `فلاسك_سيسيون_أساس_سيرياليزير_ديكود` | `flask_session.base.Serializer.decode` | دالة |
| `فلاسك_سيسيون_أساس_سيرياليزير_ينكود` | `flask_session.base.Serializer.encode` | دالة |
| `فلاسك_سيسيون_أساس_مسج_سبيك_سيرياليزير` | `flask_session.base.MsgSpecSerializer` | دالة |
| `فلاسك_سيسيون_أساس_مسج_سبيك_سيرياليزير_ديكود` | `flask_session.base.MsgSpecSerializer.decode` | دالة |
| `فلاسك_سيسيون_أساس_مسج_سبيك_سيرياليزير_ينكود` | `flask_session.base.MsgSpecSerializer.encode` | دالة |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس` | `flask_session.defaults.Defaults` | دالة |
| `فلاسك_سيسيون_ريديس_ريديس_ريديس_سيسيون` | `flask_session.redis.redis.RedisSession` | دالة |
| `فلاسك_سيسيون_ريديس_ريديس_ريديس_سيسيون_ينتيرفاك` | `flask_session.redis.redis.RedisSessionInterface` | دالة |
| `فلاسك_سيسيون_سقلالتشيمي_سقلالتشيمي_إنشاء_سيسيون_موديل` | `flask_session.sqlalchemy.sqlalchemy.create_session_model` | دالة |
| `فلاسك_سيسيون_سقلالتشيمي_سقلالتشيمي_سقل_التشيمي_سيسيون` | `flask_session.sqlalchemy.sqlalchemy.SqlAlchemySession` | دالة |
| `فلاسك_سيسيون_سقلالتشيمي_سقلالتشيمي_سقل_التشيمي_سيسيون_ينتيرفاك` | `flask_session.sqlalchemy.sqlalchemy.SqlAlchemySessionInterface` | دالة |
| `فلاسك_سيسيون_سيسيون` | `flask_session.Session` | دالة |
| `فلاسك_سيسيون_سيسيون_ينيت_اب` | `flask_session.Session.init_app` | دالة |
| `فلاسك_سيسيون_فيليسيستيم_فيليسيستيم_ملف_سيستيم_سيسيون` | `flask_session.filesystem.filesystem.FileSystemSession` | دالة |
| `فلاسك_سيسيون_فيليسيستيم_فيليسيستيم_ملف_سيستيم_سيسيون_ينتيرفاك` | `flask_session.filesystem.filesystem.FileSystemSessionInterface` | دالة |
| `فلاسك_سيسيون_كاتشيليب_كاتشيليب_ذاكرة_مؤقتة_ليب_سيسيون` | `flask_session.cachelib.cachelib.CacheLibSession` | دالة |
| `فلاسك_سيسيون_كاتشيليب_كاتشيليب_ذاكرة_مؤقتة_ليب_سيسيون_ينتيرفاك` | `flask_session.cachelib.cachelib.CacheLibSessionInterface` | دالة |
| `فلاسك_سيسيون_مونجودب_مونجودب_مونجو_DB_سيسيون` | `flask_session.mongodb.mongodb.MongoDBSession` | دالة |
| `فلاسك_سيسيون_مونجودب_مونجودب_مونجو_DB_سيسيون_ينتيرفاك` | `flask_session.mongodb.mongodb.MongoDBSessionInterface` | دالة |
| `فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول` | `flask_session.memcached.memcached.MemcacheClientProtocol` | دالة |
| `فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول_احذف` | `flask_session.memcached.memcached.MemcacheClientProtocol.delete` | دالة |
| `فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول_جلب` | `flask_session.memcached.memcached.MemcacheClientProtocol.get` | دالة |
| `فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتش_كلينت_بروتوكول_ضبط` | `flask_session.memcached.memcached.MemcacheClientProtocol.set` | دالة |
| `فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتشيد_سيسيون` | `flask_session.memcached.memcached.MemcachedSession` | دالة |
| `فلاسك_سيسيون_ميمكاتشيد_ميمكاتشيد_ميمكاتشيد_سيسيون_ينتيرفاك` | `flask_session.memcached.memcached.MemcachedSessionInterface` | دالة |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_FILE_DIR` | `flask_session.defaults.Defaults.SESSION_FILE_DIR` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_FILE_MODE` | `flask_session.defaults.Defaults.SESSION_FILE_MODE` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_FILE_ثريشولد` | `flask_session.defaults.Defaults.SESSION_FILE_THRESHOLD` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_ID_طول` | `flask_session.defaults.Defaults.SESSION_ID_LENGTH` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_KEY_بريفيكس` | `flask_session.defaults.Defaults.SESSION_KEY_PREFIX` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_TYPE` | `flask_session.defaults.Defaults.SESSION_TYPE` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_USE_سيجنير` | `flask_session.defaults.Defaults.SESSION_USE_SIGNER` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_بيرمانينت` | `flask_session.defaults.Defaults.SESSION_PERMANENT` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_دينامودب_TABLE` | `flask_session.defaults.Defaults.SESSION_DYNAMODB_TABLE` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_سقلالتشيمي_TABLE` | `flask_session.defaults.Defaults.SESSION_SQLALCHEMY_TABLE` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_سيرياليزاتيون_فورمات` | `flask_session.defaults.Defaults.SESSION_SERIALIZATION_FORMAT` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_مونجودب_DB` | `flask_session.defaults.Defaults.SESSION_MONGODB_DB` | ثابت |
| `فلاسك_سيسيون_ديفاولتس_ديفاولتس_سيسيون_مونجودب_كوليكت` | `flask_session.defaults.Defaults.SESSION_MONGODB_COLLECT` | ثابت |
