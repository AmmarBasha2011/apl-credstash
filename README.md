# مكتبة credstash للغة APL

مكتبة credstash للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `credstash`.

## التثبيت

```
عمار مكتبة تحميل credstash
```

أو من داخل مشروعك:

```apl
استورد credstash
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `credstash`، فلازم تكون متسطبة:

```
pip install credstash
```

## الكلمات اللي بتضيفها

**53 عنصراً عربياً** (الدوال: 44، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كريدستاش_إنشاء_دب_تابل` | `credstash.createDdbTable` | دالة |
| `كريدستاش_احذف_سيكريتس` | `credstash.deleteSecrets` | دالة |
| `كريدستاش_افتح_ايس_كتر_ليجاسي` | `credstash.open_aes_ctr_legacy` | دالة |
| `كريدستاش_اكتب_إعداد` | `credstash.writeConfig` | دالة |
| `كريدستاش_باديد_صحيح` | `credstash.paddedInt` | دالة |
| `كريدستاش_برينت_ستد_ير` | `credstash.printStdErr` | دالة |
| `كريدستاش_بوت_سيكريت` | `credstash.putSecret` | دالة |
| `كريدستاش_بوت_سيكريت_اكتيون` | `credstash.putSecretAction` | دالة |
| `كريدستاش_بوت_سيكريت_اوتوفيرسيون` | `credstash.putSecretAutoversion` | دالة |
| `كريدستاش_بوت_كل_سيكريتس_اكتيون` | `credstash.putAllSecretsAction` | دالة |
| `كريدستاش_جلب_اسوميرول_كريدينتيالس` | `credstash.get_assumerole_credentials` | دالة |
| `كريدستاش_جلب_بارسير` | `credstash.get_parser` | دالة |
| `كريدستاش_جلب_ديجيست` | `credstash.get_digest` | دالة |
| `كريدستاش_جلب_سيسيون` | `credstash.get_session` | دالة |
| `كريدستاش_جلب_سيسيون_بارامس` | `credstash.get_session_params` | دالة |
| `كريدستاش_جلب_سيكريت` | `credstash.getSecret` | دالة |
| `كريدستاش_جلب_سيكريت_اكتيون` | `credstash.getSecretAction` | دالة |
| `كريدستاش_جلب_كل_اكتيون` | `credstash.getAllAction` | دالة |
| `كريدستاش_جلب_كل_سيكريتس` | `credstash.getAllSecrets` | دالة |
| `كريدستاش_جلب_كمس_ريجيون` | `credstash.getKmsRegion` | دالة |
| `كريدستاش_جلب_هيغيست_فيرسيون` | `credstash.getHighestVersion` | دالة |
| `كريدستاش_حمّل_إعداد` | `credstash.loadConfig` | دالة |
| `كريدستاش_دوتينف_فرّغ` | `credstash.dotenv_dump` | دالة |
| `كريدستاش_ريسيت_سيسيونس` | `credstash.reset_sessions` | دالة |
| `كريدستاش_سيتوب_تسجيل` | `credstash.setup_logging` | دالة |
| `كريدستاش_سيل_ايس_كتر_ليجاسي` | `credstash.seal_aes_ctr_legacy` | دالة |
| `كريدستاش_ضبط_كمس_ريجيون` | `credstash.setKmsRegion` | دالة |
| `كريدستاش_عنصر_نوت_فاوند` | `credstash.ItemNotFound` | دالة |
| `كريدستاش_فاتال` | `credstash.fatal` | دالة |
| `كريدستاش_قائمة_سيكريتس` | `credstash.listSecrets` | دالة |
| `كريدستاش_قائمة_كريدينتيال_مفاتيح` | `credstash.list_credential_keys` | دالة |
| `كريدستاش_قائمة_كريدينتيالس` | `credstash.list_credentials` | دالة |
| `كريدستاش_قيمة_ور_فيلينام` | `credstash.value_or_filename` | دالة |
| `كريدستاش_كسف_فرّغ` | `credstash.csv_dump` | دالة |
| `كريدستاش_كلين_فيل` | `credstash.clean_fail` | دالة |
| `كريدستاش_كمس_خطأ` | `credstash.KmsError` | دالة |
| `كريدستاش_مفتاح_سيرفيك` | `credstash.KeyService` | دالة |
| `كريدستاش_مفتاح_سيرفيك_جينيرات_مفتاح_بيانات` | `credstash.KeyService.generate_key_data` | دالة |
| `كريدستاش_مفتاح_سيرفيك_ديكريبت` | `credstash.KeyService.decrypt` | دالة |
| `كريدستاش_مفتاح_قيمة_إلى_ديكتيوناري` | `credstash.KeyValueToDictionary` | دالة |
| `كريدستاش_مفتاح_قيمة_زوج` | `credstash.key_value_pair` | دالة |
| `كريدستاش_مين` | `credstash.main` | دالة |
| `كريدستاش_يكسباند_ويلدكارد` | `credstash.expand_wildcard` | دالة |
| `كريدستاش_ينتيجريتي_خطأ` | `credstash.IntegrityError` | دالة |
| `كريدستاش_CLI_ينفوكاتيون_TYPE` | `credstash.CLI_INVOCATION_TYPE` | ثابت |
| `كريدستاش_LIB_ينفوكاتيون_TYPE` | `credstash.LIB_INVOCATION_TYPE` | ثابت |
| `كريدستاش_NO_YAML` | `credstash.NO_YAML` | ثابت |
| `كريدستاش_PAD_LEN` | `credstash.PAD_LEN` | ثابت |
| `كريدستاش_افتراضي_ديجيست` | `credstash.DEFAULT_DIGEST` | ثابت |
| `كريدستاش_افتراضي_ريجيون` | `credstash.DEFAULT_REGION` | ثابت |
| `كريدستاش_ثريد_POOL_MAX_SIZE` | `credstash.THREAD_POOL_MAX_SIZE` | ثابت |
| `كريدستاش_ليجاسي_NONCE` | `credstash.LEGACY_NONCE` | ثابت |
| `كريدستاش_ويلدكارد_CHAR` | `credstash.WILDCARD_CHAR` | ثابت |
