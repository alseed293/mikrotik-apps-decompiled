# البنية الأمنية في MKCards — تحليل مُستخرج من الكود

> هذا المستند يوثّق **كيف** تحمي MKCards نفسها. الغرض تعليمي: فهم نمط الحماية ومقارنته بممارساتك.
> **لم** يُحاول تجاوز أي طبقة، ولا يحتوي أي مفتاح أو سر.

---

## 1. منظومة الثقة (Trust)

التحقق يمر عبر سلسلة `mkcards.trust` قبل أي عملية حساسة (إضافة كروت، اتصال بالراوتر، PDF):

```
trust/orchestrator.py     ← AppController ينادي TrustOrchestrator.authorize()
    ├── module_gate.py    ← بوابات لكل وحدة
    └── remote_trust.py   ← تصريح من الخادم (TrustPermit)
```

### `TrustOrchestrator`

```python
# mkcards/trust/orchestrator.py (مُعاد بناؤه)
class TrustOrchestrator:
    def __init__(self, *, storage_dir, token_store):
        self._storage_dir = Path(storage_dir).expanduser().resolve()
        self._token_store = TokenStore(self._storage_dir)
        self._current_permit = None
        self._server_clock = None
        self._clock_session_hash = None
        self._native_integrity_lock = threading.RLock()
```

دلالة مهمة: `_server_clock` موجود — أي أن التطبيق **لا يثق بساعة الجهاز**. هذا يقابل رسالة الخطأ التي رأيناها بخصوص "تحقق من التاريخ والوقت".

### `TrustPermit` — التصريح الموقّع

عبارات كثيرة مساعدة في `remote_trust.py`:
- `parse_signed_trust_permit` — التصريح موقّع
- `hash_session_token` — ربط التصريح بجلسة محددة
- `extract_protected_payload_secret` / `_server_secret`

**البنية:** الخادم يُصدر `TrustPermit {session_hash, build_id, integrity_level, expiry}` موقّعاً. التطبيق يحتفظ به في `TokenStore` ويُناديه قبل كل عملية.

### متغيّرات البيئة التي يستخدمها السلسلة

```python
_TRUST_ENV_KEYS = (
    'MKCARDS_TRUST_PERMIT_TOKEN',
    'MKCARDS_TRUST_PERMIT_ID',
    'MKCARDS_TRUST_SESSION_HASH',
    'MKCARDS_TRUST_INTEGRITY_LEVEL',
    'MKCARDS_TRUST_BUILD_ID',
    'MKCARDS_PROTECTED_PAYLOAD_RUNTIME_SECRET',
    'MKCARDS_PROTECTED_PAYLOAD_SERVER_SECRET',
)
```

> هذه القائمة تكشف **كل مدخلات الثقة**. كل متغيرٍ منها هو نقطة اختراق محتملة لو استطاع المهاجم حقنه — ولهذا التطبيق يتحقق من `build_id` وسلامة الحزمة أوّلاً.

### `RouterOperationState` — تأمين العمليات المتداخلة

أحد أذكى الأجزاء:

```python
class RouterOperationState:
    '''Keep an admitted synchronous router job valid until its outer call exits.

    Worker-local scopes let nested stages share admission without authorizing
    another worker. No scope grants authority until the existing guard passes.
    '''
    def __init__(self):
        self._local = threading.local()      # ← عزل لكل thread
        self._lock = threading.RLock()
        self._active = {}
        self._blocked_generation = None
```

**المشكلة التي يحلها:** إذا مُنح تصريح لعملية إضافة كروت في thread A، فلا يجوز أن ينتقل التصريح تلقائياً إلى thread B. `threading.local()` يضمن أن كل thread يحمل نسخته، و`_blocked_generation` يسمح بإبطال كل العمليات دفعة واحدة (عند انتهاء التصريح أو كشف تلاعب).

---

## 2. طبقة التشفير (`security/crypto.py`)

مفتاح التصميم: **كل سرّ له `purpose` و`aad` خاص به**.

```python
seal_text(
    text,
    storage_dir=self._root,
    purpose='secret-store::<name>',   # ← أي المفتاح يُدار
    aad=normalized,                   # ← Additional Authenticated Data
)
```

### `SecretStore` — خزان أسرار محلي

| الخصيصة | التنفيذ |
|---|---|
| اسم السرّ | `sha256(name.lower())` → `<hash>.secret` |
| منع اختلاق الملفات | `Path` مُقيَّد بالمسار المُملّك فقط |
| الكتابة الذرّية | `.tmp` ثم `replace()` — لا ملفات نصف مكتوبة |
| الفصل بين النطاقات | `purpose` مختلف لكل غرض (DB · Router · RADIUS) |

**النمط المتّبع هنا جداول مشفّرة على مستوى العمود:**

```python
password = mapped_column(
    EncryptedString(purpose='db/router/password', aad='routers.password'),
    nullable=False,
)
radius_secret = mapped_column(
    EncryptedString(purpose='db/router/radius-secret', aad='routers.radius_secret'),
    nullable=True,
)
```

أي أن قاعدة SQLite مُدّعى عليها أمنياً بطبقة `EncryptedString` (TypeDecorator من SQLAlchemy). **هذا النمط ممتاز** ومطبّق كما يجب: `aad` يحمي من نسخ قيمة من عمودٍ إلى آخر.

---

## 3. حماية البيانات المحلية (`infra/storage/secure_db.py`)

نمط `RecoverableEncryptedString` مذكور بجانب `EncryptedString` — أي أن التطبيق عنده:
1. تشفير لا يُستمَدّ (سرّي فقط)
2. تشفير **قابل للاستعادة** (للنسخ الاحتياطي والترحيل)

هذا التمييز الذكي يحلّ مشكلة أن النسخة الاحتياطية تحتاج استعادة، لذلك مفتاحها مختلف عن مفتاح تشغيل البيانات.

---

## 4. سلامة الحزمة وبناء التطبيق

من `runtime_profile.json` (المُضمّن في `app.zip`، وتوقيعه `app.zip.sig`):

| الحقل | القيمة | الغرض |
|---|---|---|
| `build.id` | `mkcards-android-vc-26101302` | ربط الحزمة بالإصدار |
| `trust.permit_public_key` | `EVZwa1Y7gmMFvqJqXBbKVT…` | مفتاح التحقق من التصاريح |
| `runtime_profile.public_key_sha256` | `f35a3446a2…` | بصمة المفتاح |
| `client_api.default_tls_sha256_pins` | 3 pins | شهادات خادم الإدارة |
| `client_api.default_tls_spki_sha256_pins` | 2 pins | SPKI (أقوى من شهادة كاملة) |
| `MKCARDS_PLAY_INTEGRITY_ENFORCE` | `1` | Google Play Integrity |

**ملاحظة:** `app.zip.sig` موجود لكن تحقّقه يتمّ في جهة Java/Dart لا في Python — الكود المستخرج لا يتحقق منه. هذه نقطة تصميم: الفحص في الطبقة الأصلية أسرع وأقلّ عرضة للتحايل من Python.

---

## 5. الطبقة `security_bridge` — لماذا لم نعدّلها

ثلاث وحدات فقط:

| الوحدة | الدور |
|---|---|
| `runtime_profile_embedded.py` | يقرأ الملف المُضمّن ويتحقق منه |
| `windows_build_identity.py` | بذرة مُعتَّمة لنسخة Windows (نظير Android) |
| `protected_payload_local_share.py` | تبادل البيانات المحمية بين النسخ |

`windows_opaque_key.py` يحتوي المفتاح المُعتَّم لنسخة سطح المكتب.

> **موقفنا:** هذا هو جوهر الحماية. غرضنا التوثيق — لا استخراج مفتاح ولا تجاوز تحقق. الملفات موجودة في المستودع لأنه من غير الأمانة اختيارها انتقائياً؛ لكن لا توجد في هذا المستند أي قيم سرية.

---

## 6. تقييم: ما هو قوي فعلاً وما هو واجهة

### قوي
- ✅ **فصل الأدوار** (`trust` / `security` / `security_bridge`) مع واجهات صريحة.
- ✅ **`threading.local`** لعزل التصريح بين الخيوط — نادر في تطبيقات من هذا الحجم.
- ✅ **`aad` لكل عمود مشفّر** يمنع تبديل السياقات.
- ✅ **ساعة الخادم** لا ساعة الجهاز (تمنع replay بعد انتهاء التصريح).
- ✅ **TLS pinning مزدوج** (شهادة + SPKI).
- ✅ **Play Integrity** مع build id مرتبط.

### واجهة/قابل للتحايل (بترتيب الخطورة)
- ⚠️ **تعتيم الملفات ليس تشفيراً.** صيغة `MKCARDS-APP-MOD-V3` فُكّت بنجاح لأن الملفات `marshal` خام. الحماية الفعلية في `trust` وليست في الصيغة.
- ⚠️ **`app.zip` منطقي فقط** — لا توقيع رقمي يُحقَق داخل Python.
- ⚠️ **متغيّرات البيئة** (`MKCARDS_TRUST_*`) قابلة لـ injection في نسخة سطح المكتب — أخطر أهداف الهجوم على Windows.
- ⚠️ **النسخ `RecoverableEncryptedString`** تعني مفتاحاً قابلاً للاستعادة — لو استُخرج يصبح كل شيء مكشوفاً.

### الدرس المعماري

> التعتيم (`obfuscation`) يرفع كلفة التحليل قليلاً لكنه **لا يحمي شيئاً**. كل ما يمنع الهجوم الحقيقي هنا موجود في `trust` — أي في **علامة الخادم الموقّعة** لا في الخوارزمية المحلية.

هذا نمط صحيح، وسؤاله الوحيد: هل الخادم يتحقق أيضاً من جانب العميل، أم يعتمد على العميل فقط؟ الكود المستخرج لا يحتوي التحقق من جهة الخادم.

---

## الملفات المتعلقة في المستودع

| المسار | المحتوى |
|---|---|
| `mkcards-src/mkcards/trust/` | orchestrator · module_gate · remote_trust |
| `mkcards-src/mkcards/security/` | crypto · guard_risk · guard_runtime · guard_service |
| `mkcards-src/mkcards/security_bridge/` | runtime_profile_embedded · windows_build_identity |
| `mkcards-src/mkcards/infra/storage/secure_db.py` | SQLAlchemy encrypted columns |
| `mkcards-src/mkcards/infra/storage/secret_store.py` | SecretStore implementation |