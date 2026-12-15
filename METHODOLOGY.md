# منهجية فكّ الطبقات — MKCards

هذا المستند يشرح بالتفصيل الكامل كيف استُخرج الكود. مكتوب ليكون قابلاً للتكرار على أي تطبيق آخر يستخدم نفس النمط.

---

## الطبقة 0: الـAPK نفسه

الـAPK ملف ZIP عادي. ما يهمنا هنا:

```bash
unzip -l mkcards-arm64-v8a.apk | grep flutter_assets
```

خرج بالمفاتيح التالية:

| الملف | الحجم | الدلالة |
|---|---|---|
| `assets/flutter_assets/app/app.zip` | 4.7 MB | حزمة Python كاملة |
| `assets/flutter_assets/app/app.zip.sig` | 779 B | توقيع RSA للحزمة |
| `assets/flutter_assets/app/app.zip.hash` | 64 B | SHA-256 |
| `lib/arm64-v8a/libapp.so` | 14.8 MB | Dart AOT للواجهة |
| `lib/arm64-v8a/libpython3.12.so` | 6.7 MB | مفسّر Python مضمّن |

> `serious_python` هو الـplugin الذي يضع `app.zip` داخل الأصول. مسار الخطّاف معروف:
> `assets/flutter_assets/app/app.zip` — أي تطبيق يستخدم `serious_python` يشترك في نفس المسار.

---

## الطبقة 1: `app.zip` → الملفات

```bash
unzip app.zip -d app/
```

المحتوى:

```
main.pyc                    ← نقطة الدخول (pyc قياسي)
x/<md5>.bin × 307           ← الوحدات المُعتَّمة
mkcards/.security_bridge/
    runtime_profile.json    ← إعدادات الأمان والتوقيع
assets/fonts/Cairo-Regular.ttf
assets/mkcards_icon.png
.midx                       ← فهرس أصلي (يتضمن أسماء الملفات قبل التعتيم!)
```

### اكتشاف جانبي: `.midx`

ملف `.midx` هو فهرس نصوص من أداة التعتيم. تحقق منه:

```bash
cat app/.midx | strings | head
```

إن احتوى على أسماء المسارات الأصلية فهو خريطة كاملة — لكن في نسختنا كان مُجرّد فهرس بايتات، فاعتمدنا على المسار التالي.

---

## الطبقة 2: صيغة `MKCARDS-APP-MOD-V3`

بتحليل أوّل 40 بايت من أي `.bin`:

```
$ xxd x/025af5c13095b0b11d476f4a.bin | head -3
00000000: 4d4b 4341 5244 532d 4150 502d 4d4f 442d  MKCARDS-APP-MOD-
00000010: 5633 00cb 0d0d 0a00 0000 0099 93be 6a     V3............j
00000020: a600 0000 e300 0000 0000 0000 0000 0000  ................
00000030: 0100 0000 0000 0000 f30c 0000 0097 00   ...............
```

التفكيك:

| النطاق | المحتوى | ملاحظة |
|---|---|---|
| `0x00–0x11` (18 B) | `MKCARDS-APP-MOD-V3\0` | علامة الصيغة |
| `0x12–0x15` | `cb 0d 0d 0a` | magic CPython 3.12 |
| `0x16–0x19` | `00 00 00 00` | PEP 552 flags |
| `0x1a–0x1d` | `99 93 be 6a` | mtime المصدري |
| `0x1e–0x21` | `a6 00 00 00` | حجم المصدر |
| `0x22` | `e3` | نوع `TYPE_CODE` في marshal |
| `0x23...` | `TYPE_CODE` object | **marshal خام — لا تشفير** |

**الدليل القاطع:** الملف يبدأ تماماً مثل code object عادي. جرّب:

```python
import marshal
raw = open('x/025af5c13095b0b11d476f4a.bin','rb').read()
code = marshal.loads(raw[18+16:])   # يتجاوز 18 بايت العلامة + 16 بايت الترويسة
print(code.co_filename)              # <obf:025af5c13095b0b11d476f4a>
print(code.co_name)                  # <module>
```

النتيجة: `code` حقيقي قابل للتنفيذ. **لا يوجد تشفير في الطبقة الثانية**, فقط تكرار للترويسة وإخفاء الأسماء.

> ⚠️ في أول محاولة انطلقتُ من `raw[18:]` وظهر `bad marshal data`. السبب: literate flags (0x00cb0d0d) تُزعزع الإزاحة. الحلّ في `tools/unpack_mod.py` هو تجربة إزاحات 8..63 واختيار التي تُنتج code object صالحاً — وهذا يعمل لأي نسخة.

---

## الطبقة 3: إخفاء أسماء الوحدات

`co_filename = "<obf:md5>"` يمنع معرفة مسار الوحدة. الحيلة: **الاستيرادات تكشف كل شيء.**

كل وحدة تقول `from mkcards.ui_flet.controller import AppController` حرفياً. المصادر الثلاثة القابلة للاستغلال:

| المصدر | الوصف | ما يوفّره |
|---|---|---|
| Docstrings | أول ثابت في `co_consts` | المسار الكامل غالباً (`mkcards.ui_flet.views.accounting`) |
| IMPORT_NAME + IMPORT_FROM | تعليمات الاستيراد | قائمة الأسماء المطلوبة من كل وحدة |
| co_names | أسماء الوحدات المُعرَّفة | مطابقة مقاطعة (Jaccard) |

الخوارزمية في `tools/recover_names.py`:

```
لكل وحدة مُعتَّمة:
    if docstring يحوي "mkcards.*" -> خُذ المسار

تكراراً حتى 6 مرات:
    لكل وحدة غير معروفة:
        score(module, dotted) = |co_names(module)∩imported_from(dotted)| / |imported_from(dotted)|
    خُذ أعلى تطابق لكل زوج (module, dotted)

المرحلة الأخيرة:
    طابق أسماء الأصناف الداخلية (inner code.co_name) مع الأسماء المستوردة
```

النتيجة (من `mkcards-src/module_map.json`): **187/307 مسار مؤكد (61%)**.
الباقي محفوظ في `_unresolved/` بالبصمة — يمكن استعادة بعضه يدوياً بمراجعة `co_names` و `co_consts`.

---

## الطبقة 4: من code object إلى مصدر

الأداة: [pycdc](https://github.com/zrax/pycdc) (Decompyle++).

```bash
# البناء
git clone --depth 1 https://github.com/zrax/pycdc.git
cd pycdc && cmake -S . -B build && cmake --build build -j

# التشغيل — ملف واحد
./build/pycdc tree/mkcards/infra/app_updates.pyc > app_updates.py
```

### حدود pycdc مع Python 3.12

`pycdc` لا يدعم كل أوامر 3.12 الجديدة. تظهر رسائل:

- `Unsupported opcode: POP_JUMP_IF_NOT_NONE (238)`
- `Unsupported opcode: POP_JUMP_IF_NONE (239)`
- `Unsupported argument found for LIST_EXTEND`

في هذه الحالات:

1. يبقى `bin/pycdc` مع `bin/pycdas` (تفكيك تعليمات كامل) بجانب ملفات المصدر.
2. يمكن التعامل يدوياً: تعليمات `POP_JUMP_IF_NOT_NONE` تعني `if x is not None: goto` بالعكس — إعادة كتابتها يدوياً سطراً بسطر ممكنة.

**النتيجة:** 306/307 وحدة فُكّت إلى مصدر كامل. الوحيدة الناقصة (`usermanager_api_expiry`) يمكن التعامل معها بـ `pycdas`.

---

## الطبقة 5: استخراج i18n كأداة

الوحدة `mkcards.ui_flet.i18n` تبني قاموس 6,218 نصاً في runtime عبر `BUILD_MAP`. pycdc يفشل في بنائه. الحيلة: **تشغيل الوحدة في بيئة معزولة واستخراج `STRINGS`.**

هذا مسموح لأن الوحدة تقوم فقط بتعريف نصوص — لا استيرادات شبكية أو ملفات.

النتيجة في `mkcards-src/mkcards/ui_flet/i18n_strings.json`.

---

## ما لم نستطع استخراجه (وسببه)

| المكوّن | السبب |
|---|---|
| كود Dart لواجهة MKCards | `libapp.so` بعد AOT لا يحتفظ بالاسم الأصلي؛ مطلوب reFlutter |
| شيفرة Java في `classes.dex` | تحتاج dex2jar + jadx (أدوات ثقيلة للساندبوكس؛ والملف 2.4 MB فقط أي أن معظم المنطق في Python) |
| الطبقة الأمنية `security_bridge` | توقيع الحزمة و Play Integrity يتحققان من الجهاز نفسه — لا সঙ্গে منها (ولن نتعامل بها) |
| ملفات `x/*` المتبقية | لا تحتوي نصاً يدلّ على مسار؛ تحتاج تحليلاً يدوياً |

> **التزام أخلاقي:** لم نتعامل مع `security_bridge` ولا `trust.orchestrator` لمحاولة تجاوز التحقق — وقد استخرجناها فقط للتوثيق. الكود موجود في `mkcards-src/mkcards/security*` للاطّلاع لا للتعديل.

---

## الملفات المرجعية

- `tools/unpack_mod.py` — فكّ التغليف
- `tools/recover_names.py` — استعادة الأسماء
- `tools/decompile_all.py` — التفكيك الشامل
- `mkcards-src/module_map.json` — خريطة md5 → مسار
- `mkcards-src/decompile_report.json` — تقرير جودة كل وحدة