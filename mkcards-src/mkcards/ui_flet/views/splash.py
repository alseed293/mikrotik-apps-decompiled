# Source Generated with Decompyle++
# File: splash.pyc (Python 3.12)

'''
شاشة البداية (Splash) لواجهة Flet.

تعرض اسم البرنامج مع حركة بسيطة (Fade + Scale) ثم تنتقل تلقائياً إلى شاشة تسجيل الدخول.

لماذا نستخدم Splash؟
- يعطي المستخدم انطباعاً أن التطبيق بدأ فعلاً (خصوصاً إذا كان فتح قاعدة البيانات/الإعدادات يأخذ لحظات).
- يسمح بتطبيق أنيميشن بسيط بدون إدخال المستخدم، ثم الانتقال للـ Login عبر تغيير `ctrl.state.screen`.
'''
from __future__ import annotations
import asyncio
import logging
from contextlib import suppress
from types import SimpleNamespace
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.ui_flet.i18n import t as translate
from mkcards.ui_flet.wallet_theme import WALLET_GOLD, wallet_accent_blue
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

class _StartupSplashContext:
    '''Only the page and static presentation needed before application loading.'''
    
    def __init__(self = None, page = None):
        self.page = page
        self.state = SimpleNamespace(screen = 'splash')

    t = (lambda key = None: translate('ar', key))()
    
    def bounded_width(self = None, max_width = None, *, horizontal_margin):
        if not getattr(self.page, 'window_width', None):
            getattr(self.page, 'window_width', None)
        raw = getattr(self.page, 'width', None)
        
        try:
            if not raw:
                raw
            width = int(float(0))
            if width <= 0:
                return int(max_width)
            return None(int(max_width), max(1, width - int(horizontal_margin)))
        except (TypeError, ValueError):
            width = 0
            continue




def build_startup_splash_root(page = None, *, on_ready):
    '''Show the existing splash before loading settings, storage or controller.'''
    page.rtl = True
    return build_splash_root(_StartupSplashContext(page), on_ready = on_ready, animate = False)


def build_splash_root(ctrl = None, *, min_show_ms, on_ready, animate):
    '''بناء شاشة Splash وتشغيل الأنيميشن.

ملاحظة: لا نعتمد على `ft.UserControl` لأن بعض إصدارات Flet أزالته/غيّرته.
بدلاً من ذلك نستخدم closures مع `page.run_task` لتحديث خصائص الـ controls بعد عرضها.
'''
    pass
# WARNING: Decompyle incomplete

