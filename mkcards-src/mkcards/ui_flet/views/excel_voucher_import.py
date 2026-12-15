# Source Generated with Decompyle++
# File: excel_voucher_import.pyc (Python 3.12)

'''Shared Excel voucher import dialog for Hotspot and User Manager.'''
from __future__ import annotations
import asyncio
import os
import shutil
from contextlib import suppress
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.application.import_vouchers_excel import ExcelCardType, ImportVoucherBatchResult, MAX_CARDS_PER_IMPORTED_BATCH, MAX_AUTO_REPAIR_DUPLICATES, VoucherExcelAnalysis
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.searchable_selection import SearchableSelectionField
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_LG, BORDER_RADIUS_MD, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _is_dark(ctrl = None):
    return str(getattr(getattr(ctrl, 'state', None), 'theme', '')).lower() == 'dark'


def _is_compact(ctrl = None, breakpoint = None):
    checker = getattr(ctrl, 'is_compact_view', None)
    if callable(checker):
        suppress(Exception)
        None(None, None)
        return 
    with None:
        if not None:
            pass
    return False


def _bounded_width(ctrl = None, preferred = None, *, horizontal_margin):
    resolver = getattr(ctrl, 'bounded_width', None)
    if callable(resolver):
        suppress(Exception)
        None(None, None)
        return 
    return None(preferred)
    with None:
        if not None:
            pass
    return float(preferred)


def _bounded_dialog_body_height(ctrl = None, preferred = None, *, reserved_height):
    '''Keep dialog actions inside the viewport, especially on phones.'''
    resolver = getattr(ctrl, 'viewport_height', None)
    if callable(resolver):
        suppress(Exception)
        if not resolver():
            resolver()
        viewport_height = int(0)
        if viewport_height > 0:
            None(None, None)
            return 
        None(None, None)
        return float(preferred)
    return None(preferred)
    with None:
        if not None:
            pass
    return float(preferred)

_PROVISION_STAGE_PREFIX = '__mkcards_stage:'

def _normalize_provision_progress_label(label = None, *, current_stage):
    if not label:
        label
    visible_label = str('').strip()
    if visible_label.startswith(_PROVISION_STAGE_PREFIX):
        if not visible_label.split(':', 1)[1].strip():
            visible_label.split(':', 1)[1].strip()
        stage = current_stage
        return (stage, None)
    if not visible_label:
        visible_label
    return (None, None)


def _provision_progress_text_keys(*, auth_mode, stage):
    if auth_mode != AuthMode.RADIUS_USERMANAGER:
        return ('excel_import_provisioning', 'provision_add_counter')
    if stage == 'connect':
        return ('provision_connecting', 'provision_counter')
    if stage == 'add':
        return ('provision_adding', 'provision_add_counter')
    if stage == 'activate_prepare':
        return ('provision_activate_prepare', 'provision_counter')
    return ('provision_running', 'provision_counter')


def _close_top_dialog(ctrl = None):
    suppress(Exception)
    ctrl.page.pop_dialog()
    None(None, None)
    suppress(Exception)
    ctrl.update_controls()
    None(None, None)
    return None
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass


def _error_text(ctrl = None, exc = None):
    if not exc:
        exc
    raw = str('').strip()
    aliases = {
        'Router not found': 'err_router_not_found',
        'Plan not found': 'err_plan_not_found' }
    key = aliases.get(raw, raw)
    if key:
        if not ctrl.t(key):
            ctrl.t(key)
        translated = str('').strip()
        if translated and translated != key:
            return translated
        if not None:
            pass
    return ctrl.t('err_unexpected_error')


def _private_import_error_text(ctrl = None, exc = None, *, fallback_key):
