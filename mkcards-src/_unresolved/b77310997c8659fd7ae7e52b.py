# Source Generated with Decompyle++
# File: b77310997c8659fd7ae7e52b.pyc (Python 3.12)

'''
حالة الواجهة (AppState).

تحتوي على جميع القيم التي تحتاجها الواجهة:
- شاشة الدخول (IP/Domain/Username/Password...)
- التنقل والثيم واللغة
- العناصر المحددة (راوتر/باقة/دفعة)

فكرة هذا الملف في تكوين الواجهات:
- اعتبر `AppState` "مصدر الحقيقة" للواجهة: كل شاشة تقرأ منه لتعرض القيم الحالية.
- عند تغيير أي قيمة (لغة/ثيم/تنقل/اختيارات)، يقوم الـ Controller بتعديل `ctrl.state`
  ثم ينادي `ctrl.rebuild()` لإعادة بناء الشجرة المرئية في Flet.
- جزء من هذه الحالة يُحفظ في `settings.json` حتى تبقى تفضيلات المستخدم بعد إعادة التشغيل
  (انظر: `AppController.save_settings()` و `AppController.persist_login_settings()`).
'''
from __future__ import annotations
from dataclasses import dataclass, field
from mkcards.ui_flet.i18n import STRINGS
from mkcards.ui_flet.settings_store import default_lang

def _parse_ip(ip_raw = None):
    '''تحويل قيمة IP من الإعدادات إلى قائمة من 4 أجزاء نصية.'''
    pass
# WARNING: Decompyle incomplete

AppState = <NODE:12>()
