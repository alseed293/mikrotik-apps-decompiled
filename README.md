# تطبيقات ميكروتك — MikroTik Apps

هذا المستودع يوثّق ويعيد بناء طبقات (de-layer / un-pack) تطبيقين لـ Android تعملان مع أجهزة RouterOS:

| التطبيق | الحزمة | النوع | الحجم |
|---|---|---|---|
| **MKCards** | `mkcards` 2.0.1 (vc 26101302) | Flutter + **Python 3.12** (serious_python) + Flet | 41 MB |
| **Omar MikroTik** | `omar_mikrotik` 2.17.16 (499) | Flutter/Dart (AOT) | 35 MB |

> ⚠️ **إخلاء مسؤولية:** هذا المستودع للأغراض التعليمية والتوثيقية فقط، لإظهار كيف تُبنى تطبيقات RouterOS وكيف تُحمى الطبقات. الكود الأصلي ملك أصحابه (ALQURSAN / MKCards و Omar MikroTik). لا توزّع نسخاً معادّة البناء للاستخدام التجاري، ولا تحاول تجاوز آليات الترخيص أو التحقق الأمني — فهي موجودة لحماية المستخدمين.

---

## 1. ما الذي فُكّ بالضبط؟

### MKCards — البنية الداخلية

```
assets/flutter_assets/
├── app/app.zip          ← حزمة Python كاملة (4.7 MB مضغوطة، 316 ملفاً)
│   ├── main.pyc         ← pyc عادي (Python 3.12)
│   ├── mkcards/.security_bridge/runtime_profile.json
│   └── x/*.bin (307)    ← وحدات Python مُشوَّشة بصيغة MKCARDS-APP-MOD-V3
├── app.zip.sig/.hash    ← توقيع التحقق من سلامة الحزمة
└── assets/mkcards_icon.png
lib/arm64-v8a/
├── libapp.so            ← Dart AOT (الواجهة الأصلية)
├── libpython3.12.so     ← مفسّر Python
├── libpythonsitepackages.so ← مكتبات Python
└── libflutter.so
```

### صيغة `MKCARDS-APP-MOD-V3`

كل ملف `x/<hash>.bin` عبارة عن code object مفكوك بـ `marshal` لكن بترويسة خاصة:

```
offset  0 : "MKCARDS-APP-MOD-V3\0"                    (18 بايت)
offset 18 : magic 0xcb0d0d0a  flags  mtime  size      (16 بايت)
offset 34 : e3 0x8000000 ...                          ← بداية TYPE_CODE
```

وباقي الملف هو `marshal.dumps(code_object)` **حرفياً بدون تشفير** — أي أن التعتيم في:

1. **أسماء الملفات** (`x/<md5>.bin` بدل `mkcards/ui_flet/controller.py`)
2. **أسماء الوحدات المرجعية** (`<obf:hash>` في `co_filename` بدل المسار الحقيقي)
3. **إخفاء الشجرة** داخل `app.zip` بامتداد `.bin`

> **ملاحظة مهمة:** التشفير الأمني الحقيقي في التطبيق موجود في طبقة `security_bridge` (توقيع الحزمة، TLS pins، Play Integrity، protected_payload) — وليس في صيغة الملفات. الصيغة هنا مجرّد تغليف.

---

## 2. ابدأ من هنا

| الملف | لماذا تقرأه |
|---|---|
| 🎯 **[explorer.html](explorer.html)** | **مستكشف تفاعلي للكود** — تصفح كل الوحدات مع تلوين ولّبحث فوري. نزّل الملفين `explorer.html` + `explorer.data.js` في نفس المجلد وافتحه |
| 🔧 **[ROUTEROS.md](ROUTEROS.md)** | **مرجع User Manager على RouterOS 6/7**: أحجام الدفعات الحقيقية، عتبات الحذف، خط أنابيب صيانة Hotspot خطوة بخطوة |
| 🔐 **[SECURITY.md](SECURITY.md)** | **تحليل البنية الأمنية**: منظومة الثقة، تشفير الأعمدة، عزل التصريح بين الخيوط — ومكامن الخطر الحقيقية |
| 📐 [METHODOLOGY.md](METHODOLOGY.md) | كيف فُكّت الطبقات بالـhex والكود القابل للتكرار |
| 🌳 [PROJECT_TREE.md](PROJECT_TREE.md) | شجرة المشروع كاملة |

### مستكشف الكود (explorer.html)

![مستكشف](https://img.shields.io/badge/312%20module-interactive-58a6ff)

ملفان مكتفيتان بذاتها — لا سيرفر ولا إنترنت:

```bash
# نزّل من المستودع ثم:
open explorer.html        # أو أسحبه على المتصفح
```

به: شجرة 24 حزمة · بحث نصي في المحتوى كله · تلوين Python · شارة جودة التفكيك لكل وحدة.

---

## 3. المحتوى في هذا المستودع

### `mkcards-src/` — مصدر Python لـ MKCards
307 وحدة مفكوكة بـ `pycdc` (Decompyle++) إلى مصدر Python 3.12:

```
mkcards-src/mkcards/
├── ui_flet/              ← واجهة المستخدم (Flet)
│   ├── controller.py     (375 KB — AppController الرئيسي)
│   ├── i18n.py + i18n_strings.json  (6218 نص عربي/إنجليزي)
│   └── views/            ← الشاشات (batches, plans, dashboard, hotspot…)
├── application/          ← منطق الأعمال (create_batch, provision_batch…)
├── infra/
│   ├── mikrotik/         ← RouterOS API (usermanager_v6/v7, hotspot, netwatch)
│   ├── storage/          ← SQLite + SQLAlchemy (secure_db, repositories)
│   └── rendering/        ← ReportLab (توليد PDF للكروت)
├── domain/               ← الكيانات والقيم
├── security/             ← guard_runtime, guard_service, crypto
├── trust/                ← orchestrator, module_gate, remote_trust
└── _unresolved/          ← وحدات لم يُستدل على مسارها (بالهاش)
```

### `mkcards-src/PROJECT_TREE.md` — شجرة التطبيق كاملة مع الوصف
### `omar-mikrotik/` — بنية Omar MikroTik (Flutter/Dart)
### `tools/` — أدوات فكّ الطبقات التي استخدمتها (تعمل مُجدّداً على أي APK مشابه)

---

## 4. كيف أعدتُ البناء (الخطوات التقنية)

```bash
# 1) استخراج الحزمة
unzip mkcards-arm64-v8a.apk assets/flutter_assets/app/app.zip
unzip app.zip -d app/          # → x/*.bin (307) + main.pyc

# 2) تحليل الصيغة: الترويسة 18+16 بايت، ثم marshal خام
python3 tools/unpack_mod.py    # يقرأ MKCARDS-APP-MOD-V3 ويكتب pyc قياسي

# 3) استعادة أسماء الوحدات
python3 tools/recover_names.py # docstrings + حلقة تحليل الاستيراد

# 4) التفكيك إلى مصدر
/hb/pycdc build && pycdc module.pyc > module.py
```

الأدوات مكتوبة بشكل عام، وتعمل مع أي APK يستخدم نفس النمط.

---

## 5. ملاحظات على الجودة

| المقياس | القيمة |
|---|---|
| وحدات مُستخرجة | 307 / 307 |
| كائنات code (بما فيها الدوال المتداخلة) | 9,143 |
| وحدات فُكّت إلى مصدر كامل | 306 (99.7%) |
| وحدات بمصدر جزئي (opcodes 3.12 جديدة) | 1 |
| أسطر مصدر مُستخرجة | ~1.76 MB |
| أسماء وحدات مُستعادة | 187 / 307 (61%) |
| نصوص ترجمة | 6,218 |

`pycdc` لا يدعم كل opcodes Python 3.12 (مثل `POP_JUMP_IF_NOT_NONE`)، لذلك بعض الدوال تظهر بتعليق `# WARNING: Decompyle incomplete`. في هذه الحالات يوجد `*.dis` (تفكيك تعليمات كامل) بجانب كل ملف في `bytecode/`.

---

## 6. المكتبات المستخدمة في التطبيق

**Backend:** `flet`, `routeros_api`, `sqlalchemy` (SQLite), `reportlab`, `openpyxl`/`pandas` (استيراد Excel), `cryptography`

**Android:** Flutter, serious_python, Android Keystore, Play Integrity API, firebase-messaging

**RouterOS:** User Manager v6/v7, Hotspot, Netwatch, RADIUS, FTP, WinBox port

---

## 7. الترخيص

الكود هنا ناتج هندسة عكسية لأغراض التوثيق التعليمي. المجموعة `tools/` مكتوبة من الصفر وتُرخّص تحت MIT. الكود المفكوك يخضع لترخيص صاحبه الأصلي.