# Source Generated with Decompyle++
# File: usermanager_system.pyc (Python 3.12)

'''
واجهة نظام اليوزرمنجر (User Manager).

تضم تنقل داخلي (Sub navigation) داخل نفس الصفحة:
- إضافة كروت
- إدارة الكروت
- إدارة الباقات
- تقارير اليوزرمنجر
- تقارير الفيلانات
- تتبع حالة تفعيل الكروت
'''
from __future__ import annotations
import asyncio
import logging
import time
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.infra.mikrotik.hotspot_maintenance import HotspotMaintenancePreflightError
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding, ensure_business_feature_allowed_ui
from mkcards.ui_flet.dialogs_single_card_service import show_single_card_service_dialog
from mkcards.ui_flet.wallet_theme import WALLET_BORDER, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, readable_text_on, wallet_color_tokens, wallet_empty_state, wallet_soft_shadow
from mkcards.ui_flet.views.usermanager_tabs import USERMANAGER_TAB_ORDER, build_usermanager_tab_content, build_usermanager_tab_shell, get_usermanager_tab_icon, get_usermanager_tab_label, normalize_usermanager_tab
from mkcards.ui_flet.views.urgent_cards import build_urgent_cards_management_page, build_urgent_cards_service_card
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_DELETE_EXPIRED_STAGE_PREFIX = '__mkcards_stage:expired_'
_DELETE_EXPIRED_STAGE_KEYS = {
    '__mkcards_stage:expired_financial_migration': 'delete_expired_cards_stage_financial_migration',
    '__mkcards_stage:expired_hotspot_disable': 'delete_expired_cards_stage_hotspot_disable',
    '__mkcards_stage:expired_backup_database': 'expired_maintenance_step_backup_title',
    '__mkcards_stage:expired_delete_ids': 'delete_expired_cards_stage_delete_ids',
    '__mkcards_stage:expired_log_cleanup': 'delete_expired_cards_stage_log_cleanup',
    '__mkcards_stage:expired_db_rebuild': 'delete_expired_cards_stage_db_rebuild',
    '__mkcards_stage:expired_db_optimize': 'delete_expired_cards_stage_db_optimize',
    '__mkcards_stage:expired_db_rebuild_wait_ready': 'delete_expired_cards_stage_db_rebuild_wait_ready',
    '__mkcards_stage:expired_rebuild_log': 'delete_expired_cards_stage_rebuild_log',
    '__mkcards_stage:expired_rebuild_log_wait_ready': 'delete_expired_cards_stage_rebuild_log_wait_ready',
    '__mkcards_stage:expired_step_not_required_v7': 'delete_expired_cards_stage_not_required_v7',
    '__mkcards_stage:expired_hotspot_enable': 'delete_expired_cards_stage_hotspot_enable',
    '__mkcards_stage:expired_reboot': 'delete_expired_cards_stage_reboot' }
_MOBILE_SERVICE_CARD_TARGET = 10
_EXPIRED_HOTSPOT_ENABLE_SETTLE_SECONDS = 20
_EXPIRED_MAINTENANCE_DIAGNOSTIC_STEPS = frozenset({
    'reboot',
    'db_rebuild',
    'log_cleanup',
    'rebuild_log',
    'delete_expired',
    'hotspot_enable',
    'backup_database',
    'hotspot_disable',
    'financial_migration'})
_EXPIRED_MAINTENANCE_V7_STAGES = frozenset({
    '__mkcards_stage:expired_db_optimize',
    '__mkcards_stage:expired_step_not_required_v7'})
_EXPIRED_MAINTENANCE_V6_STAGES = frozenset({
    '__mkcards_stage:expired_db_rebuild',
    '__mkcards_stage:expired_log_cleanup',
    '__mkcards_stage:expired_rebuild_log',
    '__mkcards_stage:expired_db_rebuild_wait_ready',
    '__mkcards_stage:expired_rebuild_log_wait_ready'})

async def _wait_for_expired_hotspot_enable_settle():
    pass
# WARNING: Decompyle incomplete


def _expired_maintenance_free_features(ctrl = None):
    '''Presentation only: controller admission still checks current policy/time.'''
    session = getattr(ctrl, '_client_api_session', None)
    policy = getattr(session, 'access_policy', None)
    if not getattr(policy, 'plan', None):
        getattr(policy, 'plan', None)
    plan = getattr(session, 'plan_type', None)
    if plan != 'free':
        return None
    if not getattr(policy, 'features', ()):
        getattr(policy, 'features', ())
    return frozenset(())


def _format_expired_maintenance_stage(ctrl = None, label = None, *, total):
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


def _expired_maintenance_connection_mode(ctrl = None, *, router_id):
    '''Return only the non-secret connection classifier used by diagnostics.'''
    router = None
# WARNING: Decompyle incomplete


def _expired_maintenance_nonnegative_int(value = None):
    if isinstance(value, bool):
        return None
    
    try:
        normalized = int(value)
        if normalized < 0 or normalized > 0x7FFFFFFFFFFFFFFF:
            return None
        return normalized
    except (TypeError, ValueError, OverflowError):
        return None



def _expired_maintenance_error_context(base_context = None, *, step_key, connection_mode, stage, error):
    '''Encode allowlisted maintenance facts in the existing context field.

    ``log_exception`` currently has no structured-metadata argument. Keeping
    this compact and allowlisted avoids ever placing router hosts, credentials,
    or arbitrary exception text in the context field.
    '''
    if not base_context:
        base_context
    if not (lambda .0: pass# WARNING: Decompyle incomplete
)(str('expired_maintenance_step').strip().lower()())[:48]:
        (lambda .0: pass# WARNING: Decompyle incomplete
)(str('expired_maintenance_step').strip().lower()())[:48]
    normalized_base = 'expired_maintenance_step'
    if not step_key:
        step_key
    normalized_step = str('').strip().lower()
    if normalized_step not in _EXPIRED_MAINTENANCE_DIAGNOSTIC_STEPS:
        normalized_step = 'unknown'
    if not connection_mode:
        connection_mode
    normalized_mode = str('').strip().lower()
    if normalized_mode not in frozenset({'ip', 'cloud', 'domain'}):
        normalized_mode = 'ip'
    parts = [
        normalized_base,
        f'''step={normalized_step}''',
        f'''mode={normalized_mode}''']
    if not stage:
        stage
    normalized_stage = str('').strip()
    if normalized_stage in _DELETE_EXPIRED_STAGE_KEYS:
        parts.append(f'''stage={normalized_stage.removeprefix(_DELETE_EXPIRED_STAGE_PREFIX)}''')
    if not getattr(error, '_mkcards_expired_um_generation', ''):
        getattr(error, '_mkcards_expired_um_generation', '')
    generation = str('').strip()
    if generation not in frozenset({'6', '7'}):
        if normalized_stage in _EXPIRED_MAINTENANCE_V7_STAGES:
            generation = '7'
        elif normalized_stage in _EXPIRED_MAINTENANCE_V6_STAGES:
            generation = '6'
        else:
            generation = 'unknown'
    parts.append(f'''um={generation}''')
# WARNING: Decompyle incomplete


def build_usermanager_system_view(ctrl = None):
    '''بناء صفحة نظام اليوزرمنجر مع تبويبات داخلية.'''
    pass
# WARNING: Decompyle incomplete

