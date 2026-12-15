# Source Generated with Decompyle++
# File: settings.pyc (Python 3.12)

'''
شاشة الإعدادات (Settings).

تعرض الآن تبويبين فقط:
- `الإعدادات`: يجمع أقسام الإدارة الأساسية (الراوترات والباقات والاشتراكات)
  داخل صفحة واحدة قابلة للتمرير.
- `النسخ الاحتياطية`: يعرض آخر نسخة محفوظة مع قائمة أحدث مجلدات النسخ.
'''
from __future__ import annotations
import asyncio
import shutil
import time
from contextlib import suppress
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import WALLET_DARK_SURFACE_HIGH, wallet_accent_blue, wallet_color_tokens, wallet_empty_state, wallet_loading_state, wallet_text_style, wallet_soft_shadow
from mkcards.ui_flet.views.settings_tabs import SETTINGS_TAB_ORDER, build_settings_tab_content, normalize_settings_tab
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _resolve_dark_palette(dark_theme = None):
    tokens = wallet_color_tokens(is_dark = dark_theme)
    accent = wallet_accent_blue(dark_theme)
    brand = tokens.success
    outline = tokens.border
    return (accent, brand, outline)


def _format_profile_account_date(value = None):
    if not value:
        value
    raw = str('').strip()
    if raw or raw == '-':
        return '-'
    candidates = [
        raw]
    if 'T' in raw:
        candidates.append(raw.split('T', 1)[0])
    if ' ' in raw:
        candidates.append(raw.split(' ', 1)[0])
    for candidate in candidates:
        text = candidate.strip()
        if not text:
            continue
        for fmt in ('%Y-%m-%d', '%Y/%m/%d', '%d/%m/%Y', '%d-%m-%Y', '%m/%d/%Y', '%m-%d-%Y'):
            
            
            return candidates, ('%Y-%m-%d', '%Y/%m/%d', '%d/%m/%Y', '%d-%m-%Y', '%m/%d/%Y', '%m-%d-%Y'), datetime.strptime(text, fmt).strftime('%Y/%m/%d')
    return raw
    except ValueError:
        continue


def _format_profile_account_type(ctrl = None, value = None):
    if not value:
        value
    raw = str('').strip()
    if raw or raw == '-':
        return '-'
    normalized = raw.replace('-', '_').replace(' ', '_').lower()
    labels = {
        'trial': ('Trial', 'تجريبي'),
        'free_trial': ('Free trial', 'تجريبي مجاني'),
        'demo': ('Demo', 'تجريبي'),
        'paid': ('Paid', 'مدفوع'),
        'subscription': ('Subscription', 'اشتراك'),
        'license': ('License', 'ترخيص'),
        'licensed': ('Licensed', 'مرخص'),
        'production': ('Production', 'إنتاجي'),
        'premium': ('Premium', 'مميز'),
        'free': ('Free', 'مجاني') }
    label = labels.get(normalized)
# WARNING: Decompyle incomplete


def build_settings_view(ctrl = None):
    '''بناء شاشة الإعدادات/الصيانة.'''
    pass
# WARNING: Decompyle incomplete


def build_profile_view(ctrl = None):
    '''بطاقة ملف شخصي مستقلة.'''
    pass
# WARNING: Decompyle incomplete

