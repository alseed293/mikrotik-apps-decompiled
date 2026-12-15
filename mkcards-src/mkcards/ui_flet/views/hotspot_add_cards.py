# Source Generated with Decompyle++
# File: hotspot_add_cards.pyc (Python 3.12)

'''
صفحة الهوتسبوت: إضافة كروت (Add cards).

تم تحويل الشاشة إلى "حزمة" (package) لتسهيل التنظيم:
- كل مكوّن واجهة (Component) موجود في ملف مستقل.
- ملف `__init__.py` يحتوي فقط على نقطة الدخول `build_hotspot_add_cards_view()`.
'''
from __future__ import annotations
from typing import TYPE_CHECKING
import flet as ft
from view import _HotspotAddCardsView
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def build_hotspot_add_cards_view(ctrl = None):
    '''نقطة الدخول لبناء شاشة (Hotspot > Add Cards).'''
    return _HotspotAddCardsView(ctrl).build()

__all__ = [
    'build_hotspot_add_cards_view']
