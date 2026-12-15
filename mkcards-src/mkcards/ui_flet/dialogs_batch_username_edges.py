# Source Generated with Decompyle++
# File: dialogs_batch_username_edges.pyc (Python 3.12)

'''
واجهة الدفعات (Batches) في تطبيق Flet.

تعرض صفحة بنمط "جدولي" مشابه للصورة المرجعية:
- شريط تبويبات علوي للأقسام.
- شريط أدوات للفلترة والفرز والبحث.
- جدول كروت بعناوين ثابتة وتمرير أفقي.
- شريط أسفل للصفحات والعدد.

ملاحظة: هذه الشاشة تُستخدم أيضاً لصفحات Hotspot و User Manager عبر `allowed_plan_modes`
حتى نعيد استخدام نفس بناء الواجهة مع اختلاف البيانات المعروضة.
'''
from __future__ import annotations
import asyncio
import base64
import json
import logging
import math
import time
from contextlib import suppress
from datetime import datetime, timedelta
from pathlib import Path
from typing import TYPE_CHECKING, Iterable
import flet as ft
from mkcards.domain.enums import AuthMode, VoucherStatus
from mkcards.infra.mikrotik.usermanager_incremental import normalize_user_remote_id
from mkcards.infra.mikrotik.usermanager_profile_config import _plan_time_seconds, _plan_validity_seconds
from mkcards.infra.mikrotik.usermanager_profiles import _parse_bytes, _parse_routeros_interval_seconds
from mkcards.ui_flet.batches_presenter import build_batches_refs_snapshot, build_batches_view_presenter
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding as _business_feature_button_binding, ensure_business_feature_allowed_ui as _ensure_business_feature_allowed_ui
from mkcards.ui_flet.dialogs import open_create_batch_dialog, open_plan_dialog
from mkcards.ui_flet.dialogs_batch_password_mode import open_change_batch_password_mode_dialog
from mkcards.ui_flet.dialogs_batch_username_edges import open_change_batch_username_edges_dialog
from mkcards.ui_flet.dialogs_missing_um_cards import open_missing_um_cards_dialog
from mkcards.ui_flet.dialogs_hotspot_consumption_limits import open_change_selected_hotspot_consumption_limits_dialog
from mkcards.ui_flet.dialogs_selected_um_repairs import confirm_selected_um_repair, ensure_selected_um_router_connection
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.searchable_selection import SearchableSelectionField
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_BG_ALT, WALLET_GREEN, WALLET_NAVY, readable_text_on, wallet_accent_blue, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.domain.entities import Batch, Plan, Router
    from mkcards.ui_flet.controller import AppController
_PROGRESS_STAGE_PREFIX = '__mkcards_stage:'
_DELETE_SCRIPT_BATCH_STAGE = '__mkcards_stage:delete_script_batch:'
_DELETE_EXPIRED_STAGE_PREFIX = '__mkcards_stage:expired_'
_DELETE_EXPIRED_STAGE_KEYS = {
    '__mkcards_stage:expired_hotspot_disable': 'delete_expired_cards_stage_hotspot_disable',
    '__mkcards_stage:expired_wait_after_delete': 'delete_expired_cards_stage_wait_after_delete',
    '__mkcards_stage:expired_delete_ids': 'delete_expired_cards_stage_delete_ids',
    '__mkcards_stage:expired_log_cleanup': 'delete_expired_cards_stage_log_cleanup',
    '__mkcards_stage:expired_wait_after_log_cleanup': 'delete_expired_cards_stage_wait_after_log_cleanup',
    '__mkcards_stage:expired_db_rebuild': 'delete_expired_cards_stage_db_rebuild',
    '__mkcards_stage:expired_db_optimize': 'delete_expired_cards_stage_db_optimize',
    '__mkcards_stage:expired_wait_after_optimize': 'delete_expired_cards_stage_wait_after_optimize',
    '__mkcards_stage:expired_wait_after_rebuild': 'delete_expired_cards_stage_wait_after_rebuild',
    '__mkcards_stage:expired_rebuild_log': 'delete_expired_cards_stage_rebuild_log',
    '__mkcards_stage:expired_step_not_required_v7': 'delete_expired_cards_stage_not_required_v7',
    '__mkcards_stage:expired_wait_after_rebuild_log': 'delete_expired_cards_stage_wait_after_rebuild_log',
    '__mkcards_stage:expired_hotspot_enable': 'delete_expired_cards_stage_hotspot_enable',
    '__mkcards_stage:expired_wait_before_reboot': 'delete_expired_cards_stage_wait_before_reboot',
    '__mkcards_stage:expired_reboot': 'delete_expired_cards_stage_reboot' }

def _lookup_voucher_page_details(ctrl = None, page_items = None, batch_router_id_map = None, *, is_hotspot_view):
    '''Read display details for this page without replacing voucher identities.'''
    page_items = list(page_items)
    batch_router_id_map = dict(batch_router_id_map)
# WARNING: Decompyle incomplete


def _lookup_missing_um_voucher_ids(ctrl = None, page_items = None, batch_router_id_map = None):
    '''Compute a display-only missing marker from the current synchronized cards.'''
    vouchers = list(page_items)
    router_map = dict(batch_router_id_map)
# WARNING: Decompyle incomplete


def _hotspot_voucher_consumption_limits(raw_value = None):
    '''Read per-card Hotspot limits stored by synchronization or a direct edit.'''
    if isinstance(raw_value, dict):
        raw = raw_value
# WARNING: Decompyle incomplete


def _toggle_router_card_page_selection(selected_usernames = None, page_usernames = None):
    '''Select the whole visible page unless it is already fully selected.'''
    pass
# WARNING: Decompyle incomplete


def _card_design_background_data_url(design = None):
    '''Return a lightweight preview URL for a saved card-design background.'''
    if not isinstance(design, dict):
        return None
    background = design.get('background')
    if not isinstance(background, dict) or bool(background.get('enabled', False)):
        return None
    if not background.get('base64'):
        background.get('base64')
    encoded = str('').strip()
    if not encoded:
        return None
    
    try:
        prefix = encoded[:64]
        prefix += '=' * (-len(prefix) % 4)
        raw_prefix = base64.b64decode(prefix, validate = True)
        if raw_prefix.startswith(b'\x89PNG\r\n\x1a\n'):
            mime = 'image/png'
        elif raw_prefix.startswith(b'\xff\xd8\xff'):
            mime = 'image/jpeg'
        elif raw_prefix.startswith((b'GIF87a', b'GIF89a')):
            mime = 'image/gif'
        elif raw_prefix.startswith(b'RIFF') and raw_prefix[8:12] == b'WEBP':
            mime = 'image/webp'
        else:
            return None
        return f'''data:{mime};base64,{encoded}'''
    except Exception:
        return None



def _is_internal_progress_stage(label = None):
    if isinstance(label, str):
        isinstance(label, str)
    return label.startswith(_PROGRESS_STAGE_PREFIX)


def _format_delete_progress_detail(ctrl = None, label = None):
    if not label:
        label
    text = str('').strip()
    if not text:
        return ''
    if text.startswith(_DELETE_EXPIRED_STAGE_PREFIX):
        return ''
    if text.startswith(_DELETE_SCRIPT_BATCH_STAGE):
        batch = text[len(_DELETE_SCRIPT_BATCH_STAGE):].strip()
        if batch:
            return ctrl.t('delete_script_batch_progress').format(batch = batch)
        return None.t('delete_script_running')
    if None == '__mkcards_stage:delete_script' or text.startswith(_PROGRESS_STAGE_PREFIX):
        return ctrl.t('delete_script_running')


def _format_delete_expired_stage_text(ctrl = None, label = None, *, total):
    if not label:
        label
    text = str('').strip()
    if not text.startswith(_DELETE_EXPIRED_STAGE_PREFIX):
        return ''
    key = _DELETE_EXPIRED_STAGE_KEYS.get(text)
    if not key:
        return ''
    if not total:
        total
    return ctrl.t(key).format(total = int(0))


def _load_page_row_display_data(ctrl = None, *, page_items, data_mode, selected_tab, batch_router_id_map, is_hotspot_view, is_usermanager_view, deferred_batch_waiting, selected_router_id, router_card_selection_enabled):
    """Prepare row metadata in the same worker as the page's synchronized data."""
    
    def _safe_json(raw = None):
        if not raw:
            return { }
        
        try:
            value = json.loads(raw)
            if isinstance(value, dict):
                return value
            return None
        except Exception:
            return 


    page_voucher_details_map = _lookup_voucher_page_details(ctrl, page_items, batch_router_id_map, is_hotspot_view = is_hotspot_view) if data_mode == 'vouchers' else { }
    page_missing_um_voucher_ids = _lookup_missing_um_voucher_ids(ctrl, page_items, batch_router_id_map) if not data_mode == 'vouchers' and selected_tab == 'card_batches' and is_usermanager_view and deferred_batch_waiting else set()
    page_voucher_serial_map = { }
    page_voucher_password_map = { }
    page_um_local_plan_map = { }
    page_um_profile_repair_map = { }
    page_um_password_repair_map = { }
    page_um_status_repair_map = { }
    page_um_deleted_usernames = set()
    page_um_username_override_map = { }
# WARNING: Decompyle incomplete


def build_batches_view(ctrl = None, *, title, show_title, allowed_plan_modes, hotspot_mode, defer_initial_load, refresh_cb, refresh_scope, _self_refresh_bound):
    '''يبني شاشة الدفعات.'''
    pass
# WARNING: Decompyle incomplete

