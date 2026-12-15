# مرجع User Manager على RouterOS — مُستخرج من الكود

هذا أنفع ملف في المستودع لو تعمل على شبكات MikroTik: **منطق إدارة الكروت على RouterOS 6 و 7 كما تنفّذه MKCards فعلياً**، مع قيم الضبط الحقيقية.

---

## 1. الاستراتيجيات الأربع (نسخة RouterOS → خطة تنفيذ)

التطبيق لا يستخدم منطقاً واحداً. يكتشف الإصدار ويحمّل استراتيجية:

```python
# mkcards/infra/mikrotik/usermanager_strategies/
ROUTEROS_6_48_STRATEGY    = UserManagerVersionStrategy(
    key='ros6_48', major=6, minor_floor=0,  minor_ceiling=48,
    use_root_um=False,
    provision_snapshot='um_speed_stage_20260327_0658',
    delete_snapshot='um_delete_speed_stage_20260327_073407',
    change_plan_snapshot='um_change_plan_speed_stage_20260327_081433')

ROUTEROS_6_49_STRATEGY    = ...(key='ros6_49', major=6, minor_floor=49, minor_ceiling=None, use_root_um=False)

ROUTEROS_7_STRATEGY       = ...(key='ros7',    major=7, minor_floor=0,  minor_ceiling=None, use_root_um=True)

ROUTEROS_7_20_7_STRATEGY  = ...(key='ros7_20_7', major=7, minor_floor=20, minor_ceiling=20,
                                use_root_um=True, plan_capability_key='ros7.20.7-root',
                                confirmed_operations=('cards_add','cards_activate','plans_add','plans_update'))
```

| الحقل | المعنى |
|---|---|
| `use_root_um` | هل نستخدم مسار `/tool/user-manager` الجذري (سيرفر واحد) أم المسار القديم داخل `radius` |
| `confirmed_operations` | أي العمليات التي أُكّدت اختبارياً على هذا الإصدار فقط |
| `plan_capability_key` | مفتاح تمييز للقدرات بين 7.20.7 وما قبله |

**خبرة مضمّنة:** الحقول `minor_ceiling` تعني أن الفريق اختبر كل نطاق إصدارات على حدة. إصدار 7.20.7 له استراتيجية منفصلة عن بقية 7.x — أي تغيير جذري في 7.20.

---

## 2. حجم الدفعة — القيمة الأهم في الملف

`_provision_strategy_chunk`:

```python
def _provision_strategy_chunk(total):
    count = max(1, int(total))
    if count <= 49:
        return count          # ← كلها دفعة واحدة
    if count <= 400:
        return 32             # ← 32 كرت لكل دورة
    return min(max(100, math.ceil(count / 4)), 200)   # ← 100..200
```

| عدد الكروت المطلوبة | حجم الدفعة | التفسير |
|---|---|---|
| 1 – 49 | كلها | لا حاجة لتجزئة |
| 50 – 400 | 32 لكل دورة | ضغط متوسط على الراوتر |
| > 400 | `max(100, total/4)` محدوداً بـ 200 | كلّما زاد العدد زادت الدفعة، مع سقف 200 |

**لماذا سقف 200؟** لأن RouterOS ينفّذ عبر سكربت واحد له حدّ حجم، وأكثر من ذلك يبطئ CPU الراوتر. هذا قيد حقيقي اختُبر فعلياً.

### العتبات المصاحبة

```python
add_threshold      = 0 if cycle_size <= 49 else 32
activate_threshold = 0 if cycle_size <= 49 else 1
```

| الحجم | `add_threshold` | `activate_threshold` |
|---|---|---|
| ≤ 49 | 0 | 0 (كل شيء مباشر) |
| > 49 | 32 | 1 |

**الشرح:** `add_threshold=32` يعني «إن كان العدد أكبر من 32 فعلاً، استخدم مسار السكربت بدل الأوامر المباشرة». و`activate_threshold=1` يعني «أي عملية تفعيل > 1 يجب أن تمرّ بالسكربت».

> **درس عملي:** الأوامر المباشرة (API call لكل مستخدم) أسرع للعدد القليل، لكن لكل واحدة تأخير TCP. فوق 32 يبدأ السكربت المرفوع إلى الراوتر يكون أسرع — وهذا **بالضبط** الحكم الذي تحتاج مرجعاً له، وهو هنا.

---

## 3. مسارات RouterOS API المستخدمة

من تعليمات الكود (كل مسار مؤكَّد من الـdecompile):

### User Manager
```
/tool/user-manager                          ← Root UM (RouterOS 7)
/tool/user-manager/customer                 ← بيانات العميل
/profile/limitation                         ← البروفايلات وحدودها
/profile/profile-limitation                  ← ربط البروفايل بالحد
```

### Hotspot
```
/ip/hotspot                                 ← سيرفرات الهوتسبوت
/ip/hotspot/user                            ← كروت الهوتسبوت
/ip/hotspot/user/profile                    ← بروفايلات الكروت
/ip/hotspot/profile                         ← إعدادات السيرفر
/ip/hotspot/host                            ← الأجهزة المتصلة
```

### الشبكة والمراقبة
```
/ip/address                                 ← عناوين إنترفيس
/ip/arp                                     ← جدول ARP
/ip/neighbor                                ← Neighbor Discovery
/ip/dhcp-server/lease                       ← إيجارات DHCP
/ip/firewall/connection                     ←connections المفتوحة
/ip/firewall/raw                            ← firewall raw
/interface/vlan                             ← VLANs
/interface/l2tp-client                      ← L2TP
/tool/netwatch                              ← مراقبة الأجهزة
```

### الخدمات والرADIUS
```
/ip/service                                 ← فتح/إغلاق خدمات API/Winbox/FTP (لوحة المفاتيح)
/radius/incoming                            ← RadSec / RADIUS
/time/download                              ← نسخ الملفات (استخدام FTP داخلي)
```

---

## 4. كيف يُنفّذ التطبيق عمليات كثيرة بسرعة — نمط السكربت المؤقّت

من `routeros_api.py`:

```python
_SCRIPT_RUNNER_WAITING = 'mkcards_waiting'
_SCRIPT_RUNNER_RUNNING = 'mkcards_running'
_SCRIPT_RUNNER_OK      = 'mkcards_ok'
_SCRIPT_RUNNER_ERROR   = 'mkcards_error'

def run_routeros_script_by_id(scripts, *, script_id):
    scripts.call('run', {'.id': script_id})
```

**النمط:**

1. رفع سكربت إلى `/system/script` باسم مؤقّت.
2. `run` على الـ `.id` العائد من الـ `add`.
3. تتبّع الحالة عبر متغيرات `mkcards_*` في بيئة الراوتر.
4. حذف السكربت عند النجاح أو الفشل.

**لماذا هذا أسرع:** أمر واحد مقابل N أمر. TCP round-trip واحد لكل سكربت بدل واحد لكل مستخدم.

**المقابل:** إن انقطع الاتصال بعد `run` فلا تعرف النتيجة — لهذا توجد آلة حالات (`waiting`/`running`/`ok`/`error`) لا مجرّد `try/except`.

---

## 5. الحذف — قواعد الحفاظ على الراوتر

من `tune_delete_env_overrides`:

**RouterOS 6.49+**
```python
small_direct_max = env('MKCARDS_UM_V6_DELETE_SMALL_DIRECT_MAX', 49)
large_script_chunk = env('MKCARDS_UM_V6_DELETE_LARGE_SCRIPT_CHUNK_SIZE', 64)
```

**RouterOS 7.x**
```python
_cap_current(tuned, 'MKCARDS_UM_V7_DELETE_DIRECT_BATCH_THRESHOLD', 12, floor=4)
_cap_current(tuned, 'MKCARDS_UM_V7_DELETE_DIRECT_BATCH_SIZE', 8, floor=4)
```

**RouterOS 6.48** — عند حذف 200+:
```python
threshold_cap = 6
batch_size_cap = 8
```

| الإصدار | العتبة | حجم الحذف |
|---|---|---|
| 6.48 (كبير) | 6 | 8 |
| 6.49+ | 49 مباشر / 64 سكربت | — |
| 7.x | 12 | 8 |

> ⚠️ **6.48 هو الأثقل**، ولذلك عتبته 6 فقط — الحذف عليه مكلف. إذا كان راوترك 6.48 تعامل معه بحذر.

---

## 6. عملية حذف الكروت المنتهية — خط أنابيب كامل

استخرجناها من `hotspot_maintenance.py` والرسائل العربية في i18n. عملها خطوات إجبارية (كل خطوة تتطلب تأكيداً بشرياً):

```
1.  تعطيل الهوتسبوت مؤقتاً (مع استثناء هوتسبوت LAN)
2.  النسخ الاحتياطي لقاعدة User Manager (.umb)
3.  حذف كروت الهوتسبوت المنتهية
4.  تنظيف سجلات UM
5.  إعادة بناء قاعدة UM
6.  إعادة بناء سجلات UM
7.  تفعيل الهوتسبوت
8.  انتظار ~20 ثانية
9.  إعادة تشغيل الراوتر
```

**لماذا إعادة البناء ضرورية؟** لأن User Manager على RouterOS يحتفظ بملف `sqldb`؛ الحذف المباشر يترك بيانات يتيمة تسرّع التدهور. إعادة البناء هي الحلّ الذي يوفّر «ربة» قاعدة نظيفة.

**أفكار مضمّنة في الكود (من النصوص):**
- «لا يمكن حذف كروت بلا معرف موثوق من الراوتر» — أي أن التطبيق يرفض الحذف إن لم يكن له علامة تحقق.
- «إذا امتلأت مساحة الراوتر أوقف RouterOS خدمة User Manager؛ لذلك أُوقف الانتظار فوراً»
- «سيتم تعطيل الهوتسبوت، وقد يتوقف الإنترنت مؤقتاً — لا تنفّذ في وقت الذروة»

هذه ليست مراحل تقنية فقط، بل **معرفة تشغيلية موثّقة** لا تجدها في وثائق MikroTik.

---

## 7. حراس الأداء (من الكود)

| المكوّن | ما يفعله |
|---|---|
| `usermanager_capabilities.py` | يقرأ قدرات الراوتر ويختار بحذر |
| `usermanager_compat.py` | توافق الفروق بين الإصدارات |
| `usermanager_incremental.py` | جلب الفروق لا كل شيء |
| `temporary_ftp_firewall.py` | يفتح FTP مؤقتاً لنسخ الملفات ثم يغلقه |

**نمط نافع:** `usermanager_incremental` يجلب المستخدمين بمقارنة `remote_id` بدل `print` كل القاعدة — يعمل بفهارس.

---

## 8. أخطاء شائعة يتخطّاها التطبيق (من الرسائل)

| الرسالة | معناها |
|---|---|
| «عمليات اليوزرمنجر موقوفة حتى تكتمل مزامنة المستخدمين بنجاح» | لا تضيف كروت قبل مزامنة كاملة — وإلا تكرر |
| «يجب أن تكون الباقة الجديدة بنفس نوع المصادقة للباقة الحالية» | لا تنقل كروت PPPoE إلى Hotspot |
| «ملف قاعدة بيانات اليوزرمنجر (sqldb) غير موجود» | RouterOS 6 يحتاج `sqldb` محلياً لقراءة التاريخ |
| «لم تعد قاعدة User Manager جاهزة بعد إعادة البناء» | تحتاج مهلة قبل القراءة |
| «دفعة السكربت {batch}» | السكربت لا يعرف تعداداً — يجب استعلام الحالة بعدها |

كل هذه معالَجة في الكود المستخرج. **هذا هو الجانب الأهم في المستودع**: لا يكشف كل شيء، بل يكشف **ما تعلّمه المنتج** عبر اختبارات واقعية.

---

## 9. مقارنة سريعة بين إصداري RouterOS

| | RouterOS 6 | RouterOS 7 |
|---|---|---|
| مسار UM | داخل `radius` | `/tool/user-manager` جذري |
| قراءة التاريخ من sqldb | ✅ مطلوب (ملف محلي) | ❌ غير متوفر |
| حجم دورة الإضافة | 32 | 32 (نفس السقف) |
| عتبة الحذف | 49 | 12 |
| حجم الحذف | 64 (سكربت) | 8 (مباشر) |
| إعادة البناء | ⚠️ مطلوبة بعد الحذف الجماعي | أقلّ حاجة |

---

## الملفات المتعلقة

| المسار | المحتوى |
|---|---|
| `mkcards-src/mkcards/infra/mikrotik/usermanager_strategies/` | الأربع استراتيجيات (أُعيد تسميتها يدوياً) |
| `mkcards-src/mkcards/infra/mikrotik/routeros_api.py` | إدارة الجلسة والسكربتات |
| `mkcards-src/mkcards/infra/mikrotik/user_manager_v6.py` | تنفيذ 6.x |
| `mkcards-src/mkcards/infra/mikrotik/user_manger_v7.py` | تنفيذ 7.x |
| `mkcards-src/mkcards/infra/mikrotik/hotspot_maintenance.py` | خط الأنابيب |
| `mkcards-src/mkcards/ui_flet/i18n_strings.json` | 6218 نص مع سياق التشغيل |