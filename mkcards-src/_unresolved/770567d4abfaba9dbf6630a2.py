# Source Generated with Decompyle++
# File: 770567d4abfaba9dbf6630a2.pyc (Python 3.12)

'''ثوابت التنقل المشتركة لواجهة Flet.

فصل هذه الثوابت عن `controller.py` يمنع الاستيراد الدائري
عند تحميل وحدات الواجهة الجزئية أثناء إقلاع التطبيق.
'''
from __future__ import annotations
from dataclasses import dataclass
import flet as ft
NavItem = <NODE:12>()
NAV_ITEMS: 'list[NavItem]' = [
    NavItem('nav_dashboard', ft.Icons.DASHBOARD),
    NavItem('nav_usermanager_system', ft.Icons.PEOPLE),
    NavItem('nav_hotspot_system', ft.Icons.WIFI),
    NavItem('nav_actives_hotspot', ft.Icons.WIFI_TETHERING),
    NavItem('nav_card_designs', ft.Icons.PALETTE),
    NavItem('nav_accounting', ft.Icons.ACCOUNT_BALANCE_WALLET),
    NavItem('nav_expenses', ft.Icons.RECEIPT_LONG),
    NavItem('nav_profile', ft.Icons.PERSON),
    NavItem('nav_settings_maintenance', ft.Icons.SETTINGS)]
__all__ = [
    'NavItem',
    'NAV_ITEMS']
