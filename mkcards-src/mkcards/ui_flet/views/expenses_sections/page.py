# Source Generated with Decompyle++
# File: page.pyc (Python 3.12)

'''صفحة دفتر المصروفات.'''
from __future__ import annotations
from contextlib import suppress
from datetime import date, datetime, timedelta
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import readable_text_on, wallet_soft_shadow
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, wallet_color_tokens, wallet_empty_state
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController, ExpenseEntry
_CATEGORIES: 'tuple[tuple[str, str], ...]' = (('general', 'expense_category_general'), ('internet', 'expense_category_internet'), ('electricity', 'expense_category_electricity'), ('maintenance', 'expense_category_maintenance'), ('rent', 'expense_category_rent'), ('salaries', 'expense_category_salaries'), ('equipment', 'expense_category_equipment'), ('other', 'expense_category_other'))
_PAYMENT_METHODS: 'tuple[tuple[str, str], ...]' = (('cash', 'expense_payment_cash'), ('transfer', 'expense_payment_transfer'), ('card', 'expense_payment_card'), ('debt', 'expense_payment_debt'))

def _fmt_money(value = None):
    
    try:
        if not value:
            value
        num = float(0)
        if num.is_integer():
            return f'''{int(num):,}'''
        return f'''{None:,.2f}'''.rstrip('0').rstrip('.')
    except Exception:
        return '0'



def _parse_ymd(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
    
    try:
        return datetime.strptime(text, '%Y-%m-%d')
    except Exception:
        return None



def _fmt_ymd(value = None):
    return value.strftime('%Y-%m-%d')


def _selected_date_to_ymd(value = None):
    pass
# WARNING: Decompyle incomplete


def _datepicker_datetime_to_ymd(value = None):
    pass
# WARNING: Decompyle incomplete


def _category_label(ctrl = None, key = None):
    pass
# WARNING: Decompyle incomplete


def _payment_label(ctrl = None, key = None):
    pass
# WARNING: Decompyle incomplete


def _field_style(ctrl = None, *, dense):
    tokens = wallet_color_tokens(is_dark = ctrl.state.theme == 'dark')
    return {
        'dense': dense,
        'border_radius': 10,
        'filled': True,
        'fill_color': tokens.surface_high,
        'border_color': tokens.border,
        'focused_border_color': tokens.primary,
        'color': tokens.text_primary,
        'text_size': 13,
        'label_style': ft.TextStyle(color = tokens.text_secondary, size = 12),
        'content_padding': ft.Padding.symmetric(horizontal = 12, vertical = 10) }


def build_expenses_view(ctrl = None):
    pass
# WARNING: Decompyle incomplete

