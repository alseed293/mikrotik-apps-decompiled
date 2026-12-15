# Source Generated with Decompyle++
# File: 47d5039f4bf948148c524026.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import copy
import logging
from contextlib import suppress
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.infra.rendering.reportlab_renderer import ReportlabCardRenderer
from mkcards.ui_flet.dialogs import open_plan_dialog, open_router_dialog
from mkcards.ui_flet.searchable_selection import SearchableSelectionField
from mkcards.ui_flet.views.hotspot_add_cards.component_base import _ComponentBase
from mkcards.ui_flet.views.hotspot_add_cards.constants import _DESKTOP_LABELED_FIELD_HEIGHT, _FIELD_HEIGHT
from mkcards.ui_flet.wallet_theme import WALLET_DARK_BORDER, WALLET_DARK_SURFACE_SOFT, WALLET_NAVY
_PHONE_PATTERN_HEIGHT = 42
_DESKTOP_PATTERN_FIELD_HEIGHT = 56
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan, Router
    from mkcards.ui_flet.controller import AppController
_EXCLUDE_CHAR_DIGIT_MAP = str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')
_PASSWORD_STYLE_ALIASES = {
    'same': 'same',
    'same_as_username': 'same',
    'passwordmode.same_as_username': 'same',
    'same as username': 'same',
    'نفس اسم المستخدم': 'same',
    'random': 'random',
    'passwordmode.random': 'random',
    'عشوائي': 'random',
    'fixed': 'fixed',
    'passwordmode.fixed': 'fixed',
    'ثابت': 'fixed',
    'empty': 'empty',
    'empty password': 'empty',
    'كلمة سر فارغة': 'empty' }

class _PlanOptionsForm(_ComponentBase):
    pass
# WARNING: Decompyle incomplete

