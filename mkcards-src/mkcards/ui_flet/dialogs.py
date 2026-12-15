# Source Generated with Decompyle++
# File: dialogs.pyc (Python 3.12)

'''
حوارات الإدخال (Dialogs) في واجهة Flet.

تشمل:
- إضافة راوتر جديد.
- إضافة باقة جديدة.
- إنشاء دفعة vouchers.

الملف أصبح facade توافقية فقط.
التنفيذ الفعلي لكل Dialog نُقل إلى وحدات مستقلة لتقليل التضخم وتحسين قابلية التوسع.
'''
from __future__ import annotations
from mkcards.ui_flet.dialogs_create_batch import open_create_batch_dialog
from mkcards.ui_flet.dialogs_plan import open_plan_dialog
from mkcards.ui_flet.dialogs_router import open_router_dialog
