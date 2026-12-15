# Omar MikroTik — بنية التطبيق

**الحزمة:** `omar-mikrotik` · **الإصدار:** 2.17.16 (versionCode 499) · **ABI:** arm64-v8a
**حجم الـAPK:** 35.7 MB · **المطوّر:** Omar MikroTik

تطبيق Flutter/Dart لإدارة راوترات MikroTik (RouterOS) — البرودباند PPPoE، الهوتسبوت، User Manager، المبيعات، الفريق، RADIUS مركزي، وبوابة المشتركين.

---

## البنية العامة

```
APK
├── classes.dex  (6.1 MB)      ← طبقة Java/Kotlin (Flutter embedder + plugins)
├── classes2.dex (206 KB)
├── lib/arm64-v8a/
│   ├── libapp.so     (58.6 MB) ← Dart AOT: كل منطق التطبيق + الواجهة
│   ├── libflutter.so (11.3 MB) ← محرك Flutter
│   ├── libbarhopper_v3.so       ← ML Kit (قراءة الباركود)
│   ├── libimage_processing_util_jni.so
│   └── libsurface_util_jni.so
└── assets/flutter_assets/
    ├── assets/guide/app_guide_ar.json  ← دليل المستخدم الكامل (404 بند)
    ├── assets/device_icons/            ← أيقونات أجهزة (mikrotik, ubiquiti, cambium, mimosa)
    ├── assets/radius_desktop/          ← logo.png + tray.ico (نسخة سطح المكتب)
    ├── assets/font_previews/           ← معاينات الخطوط
    ├── assets/icon1/  assets/sounds/
    ├── packages/flutter_map/            ← خرائط
    ├── packages/record_web/  packages/wakelock_plus/
    └── fonts/  shaders/
```

> **ملاحظة تقنية:** Dart AOT **يحذف أسماء ملفات المصدر** من `libapp.so` (يُبقى فقط جدول نصوص ورمز). لذلك الوحيد الذي يمكن استخراجه من الواجهة هو:
> - جدول الكائنات والسلاسل النصية (`strings`)
> - أسماء القنوات الأصلية (`platform_channel`, `fcm_service`)
> - الأصول (Assets) كاملةً
>
> إعادة بناء كود Dart ممكنة جزئياً بـ [reFlutter](https://github.com/Impact-I/reFlutter) (يفكّ snapshot ويسنِپ مكاتب `isolate`) لكنها لا تُنتج مصدراً نظيفاً مثل pycdc.

---

## خريطة الميزات (من `app_guide_ar.json`)

| # | القسم | البنود |
|---|---|---|
| 1 | ابدأ من هنا | 9 |
| 2 | الحساب وتسجيل الدخول | 8 |
| 3 | الأجهزة المحفوظة | 10 |
| 4 | الشاشة الرئيسية | 14 |
| 5 | لوحة المراقبة | 13 |
| 6 | البرودباند (PPPoE) | 40 |
| 7 | صفحة تفاصيل المشترك | 9 |
| 8 | الهوتسبوت | 20 |
| 9 | يوزر منجر (User Manager) | 15 |
| 10 | المبيعات والمال | 12 |
| 11 | الفريق والصلاحيات | 11 |
| 12 | واتساب التلقائي | 8 |
| 13 | بوابة المشتركين | 25 |
| 14 | أجهزة النت والصحون | 17 |
| 15 | أدوات الشبكة | 46 |
| 16 | إعدادات متقدمة | 15 |
| 17 | صيانة الراوتر وقوالب الشبكة | 5 |
| 18 | الحساب والاشتراك | 10 |
| 19 | RADIUS المركزي (داخل التطبيق) | 12 |
| 20 | لوحة RADIUS على الويب | 69 |
| 21 | «بوابتي» — بوابتي المشترك | 15 |
| 22 | روابط الويب للمشترك والبائع | 5 |
| 23 | مسرد المصطلحات | 16 |
| | **المجموع** | **404** |

الملف الكامل: [app_guide_ar.json](app_guide_ar.json)

---

## الحزم المدمجة (من طبقة dex)

| الحزمة | الوظيفة |
|---|---|
| `com.baseflow.geolocator` | تحديد موقع المشترك |
| `com.dexterous.flutterlocalnotifications` | إشعارات محلية |
| `com.google.firebase` (messaging) | إشعارات FCM |
| `com.google.mlkit` (barhopper) | قراءة باركود/QR للكروت |
| `com.google.crypto` | تشفير |

**Dart packages:** `flutter_map`, `record`, `wakelock_plus`, `flutter_local_notifications`, `firebase_messaging`.

---

## التوثيق الوظيفي المستخرج

الملفات التي وثّقت بها هذا التطبيق مستخرجة من دليل الاستخدام الرسمي المدمج (`app_guide_ar.json`) — أي أنها **وظائف موثّقة رسمياً لا استنتاج**، وهذا إلى جانب بنية الـAPK الفعلية.