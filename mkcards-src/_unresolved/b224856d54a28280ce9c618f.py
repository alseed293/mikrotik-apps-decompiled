# Source Generated with Decompyle++
# File: b224856d54a28280ce9c618f.pyc (Python 3.12)

'''عناصر تبويبات شاشة الدخول.'''
from __future__ import annotations
import contextlib
from collections.abc import Callable
from dataclasses import dataclass
import flet as ft
from mkcards.ui_flet.wallet_theme import readable_text_on
from base import LoginViewCtx
LoginTabsUi = <NODE:12>()

def build_login_tabs_row(ctx = None, *, selected_tab, show_saved_tab, on_select):
    '''يبني صف التبويبات العلوي بين بيانات الدخول والجلسات المحفوظة بتصميم مجزأ حديث.'''
    pass
# WARNING: Decompyle incomplete


def build_login_tabs_box(ctx = None, tabs_row = None):
    '''يغلف صف التبويبات من دون إطار خارجي.'''
    return ft.Container(padding = 0, bgcolor = ft.Colors.TRANSPARENT, border = None, alignment = ft.Alignment.CENTER, content = tabs_row)

