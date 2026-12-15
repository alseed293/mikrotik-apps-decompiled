# Source Generated with Decompyle++
# File: urgent_cards.pyc (Python 3.12)

'''Urgent-card management and pre-login offline dispensing views.'''
from __future__ import annotations
import asyncio
from contextlib import suppress
from datetime import datetime
from typing import TYPE_CHECKING, Callable, Literal
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.infra.storage.urgent_cards import DispensedUrgentCard, UrgentBatchInventory, UrgentCardsOutOfStockError, UrgentPlanInventory
from mkcards.ui_flet.views.pagination_controls import build_pagination_row
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_DARK_BG, WALLET_GOLD, safe_area, wallet_color_tokens, wallet_empty_state, wallet_soft_shadow
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_BOLT_ICON = getattr(ft.Icons, 'BOLT_ROUNDED', getattr(ft.Icons, 'FLASH_ON', ft.Icons.STAR))
_URGENT_BATCH_PAGE_SIZE = 10
UrgentCardsSystem = Literal[('usermanager', 'hotspot')]

def _urgent_action_icon(ctrl = None, router_id = None):
    resolver = getattr(ctrl, 'urgent_cards_access_state', None)
    if callable(resolver) and resolver(router_id) != 'allowed':
        return ft.Icons.LOCK_OUTLINE


def _ensure_urgent_allowed(ctrl = None, router_id = None):
    preflight = getattr(ctrl, 'ensure_urgent_cards_allowed_ui', None)
    if callable(preflight):
        return bool(preflight(router_id))


def _present_policy_error(ctrl = None, error = None):
    presenter = getattr(ctrl, 'present_business_policy_error', None)
    if callable(presenter):
        return bool(presenter(error))


def _format_number(value = None):
    pass
# WARNING: Decompyle incomplete


def _format_date(value = None):
    if isinstance(value, datetime):
        return value.strftime('%Y-%m-%d %H:%M')


def _system_key(mode = None):
    if mode == AuthMode.HOTSPOT_LOCAL:
        return 'auth_hotspot_local'


def _system_name(ctrl = None, mode = None):
    return ctrl.t(_system_key(mode))


def _refresh_management(ctrl = None, on_refresh = None):
    if callable(on_refresh):
        on_refresh()
        return None
    ctrl.rebuild()


def _pop_dialog(ctrl = None):
    suppress(Exception)
    ctrl.page.pop_dialog()
    None(None, None)
    suppress(Exception)
    ctrl.page.update()
    None(None, None)
    return None
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass


def build_urgent_cards_floating_entry(ctrl = None):
    '''Movable login overlay that starts as a small lightning badge.'''
    pass
# WARNING: Decompyle incomplete


def build_urgent_cards_floating_overlay(ctrl = None):
    '''Build a page-overlay layer without changing any login view hierarchy.'''
    return ft.Stack(data = 'urgent-cards-floating-overlay', expand = True, controls = [
        build_urgent_cards_floating_entry(ctrl)])


def build_urgent_cards_service_card(ctrl = None, *, system):
    '''Build the service tile beside ``Add one card`` using Buy Copy styling.'''
    pass
# WARNING: Decompyle incomplete


def _metric_card(ctrl = None, *, label, value, icon, tone):
    tokens = wallet_color_tokens(is_dark = ctrl.state.theme == 'dark')
    return ft.Container(col = {
        'xs': 6,
        'sm': 4,
        'md': 4,
        'lg': 2 }, padding = 12, border_radius = 16, bgcolor = tokens.surface_high, border = ft.Border.all(1, tokens.border), content = ft.Column(tight = True, spacing = 7, controls = [
        ft.Row(tight = True, spacing = 7, controls = [
            ft.Icon(icon, size = 17, color = tone),
            ft.Text(label, size = 11, color = tokens.text_secondary, weight = ft.FontWeight.W_600, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS)]),
        ft.Text(value, size = 21, weight = ft.FontWeight.W_800, color = tokens.text_primary)]))


def _inventory_badge(ctrl = None, *, urgent):
    tokens = wallet_color_tokens(is_dark = ctrl.state.theme == 'dark')
    tone = tokens.warning if urgent else tokens.text_secondary
    return ft.Container(padding = ft.Padding.symmetric(horizontal = 9, vertical = 5), border_radius = 10, bgcolor = ft.Colors.with_opacity(0.12 if urgent else 0.07, tone), border = ft.Border.all(1, ft.Colors.with_opacity(0.3, tone)), content = ft.Text(ctrl.t('urgent_cards_status_urgent' if urgent else 'urgent_cards_status_regular'), size = 11, weight = ft.FontWeight.W_700, color = tone, max_lines = 1))


def _build_stats_content(ctrl = None, rows = None):
    dark = ctrl.state.theme == 'dark'
    tokens = wallet_color_tokens(is_dark = dark)
    batches = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows())
    total = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows())
    sold = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows())
    unsold = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows())
    available = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows())
    unavailable = (lambda .0: pass# WARNING: Decompyle incomplete
)(rows())
    sell_through = (sold / total) * 100 if total else 0
    metrics = ft.ResponsiveRow(controls = [
        _metric_card(ctrl, label = ctrl.t('urgent_cards_metric_batches'), value = str(batches), icon = ft.Icons.INVENTORY_2_OUTLINED, tone = tokens.primary),
        _metric_card(ctrl, label = ctrl.t('urgent_cards_metric_total'), value = str(total), icon = ft.Icons.CONFIRMATION_NUMBER_OUTLINED, tone = tokens.primary),
        _metric_card(ctrl, label = ctrl.t('urgent_cards_metric_sold'), value = str(sold), icon = ft.Icons.CHECK_CIRCLE_OUTLINE, tone = tokens.success),
        _metric_card(ctrl, label = ctrl.t('urgent_cards_metric_unsold'), value = str(unsold), icon = ft.Icons.PENDING_OUTLINED, tone = tokens.warning),
        _metric_card(ctrl, label = ctrl.t('urgent_cards_metric_available'), value = str(available), icon = _BOLT_ICON, tone = '#FBBF24' if dark else '#B7791F'),
        _metric_card(ctrl, label = ctrl.t('urgent_cards_metric_sell_through'), value = f'''{sell_through:.1f}%''', icon = ft.Icons.INSIGHTS_OUTLINED, tone = '#C084FC' if dark else '#7E22CE')], spacing = 8, run_spacing = 8)
    if not rows:
        detail = ft.Container(padding = 26, alignment = ft.Alignment.CENTER, content = ft.Column(tight = True, spacing = 8, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = [
            ft.Icon(_BOLT_ICON, size = 36, color = tokens.text_disabled),
            ft.Text(ctrl.t('urgent_cards_no_inventory'), color = tokens.text_secondary, text_align = ft.TextAlign.CENTER)]))
# WARNING: Decompyle incomplete


def _confirm_add_batch(ctrl = None, row = None, *, on_refresh):
    pass
# WARNING: Decompyle incomplete


def _build_batches_content(ctrl = None, rows = None, *, on_refresh, page_index, total_pages, on_page):
    pass
# WARNING: Decompyle incomplete


def build_urgent_cards_management_panel(ctrl = None, *, system, on_refresh):
    '''Two-tab authenticated management panel for one system service card.'''
    pass
# WARNING: Decompyle incomplete


def build_urgent_cards_management_page(ctrl = None, *, system):
    '''Build the full management surface mounted inside one system page.'''
    pass
# WARNING: Decompyle incomplete


def show_urgent_cards_management_dialog(ctrl = None, *, system):
    """Open the responsive management dialog from one system's service grid."""
    pass
# WARNING: Decompyle incomplete


def format_urgent_card_share(ctrl = None, card = None):
    '''Format the urgent-specific card message with current package details.'''
    lines = [
        f'''{ctrl.t('voucher_username')}: {card.username}''']
    if card.password:
        lines.append(f'''{ctrl.t('voucher_password')}: {card.password}''')
    lines.append(f'''{ctrl.t('urgent_cards_plan_label')}: {card.plan_name}''')
# WARNING: Decompyle incomplete


def _quick_result_card(ctrl = None, card = None):
    pass
# WARNING: Decompyle incomplete


def build_urgent_cards_quick_root(ctrl = None):
    '''Offline dispenser mounted before login; all data comes from local SQLite.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_urgent_cards_floating_entry',
    'build_urgent_cards_floating_overlay',
    'build_urgent_cards_management_page',
    'build_urgent_cards_management_panel',
    'build_urgent_cards_quick_root',
    'build_urgent_cards_service_card',
    'format_urgent_card_share',
    'show_urgent_cards_management_dialog']
