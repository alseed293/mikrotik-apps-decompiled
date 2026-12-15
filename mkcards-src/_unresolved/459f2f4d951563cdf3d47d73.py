# Source Generated with Decompyle++
# File: 459f2f4d951563cdf3d47d73.pyc (Python 3.12)

from __future__ import annotations
from contextlib import suppress
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import wallet_color_tokens
from base import SettingsTabSpec, build_settings_panel_card, build_settings_section_header, build_settings_status_badge
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def build_settings_feedback_tab(ctrl = None, *, is_admin, panel_bg, surface_low, outline_color, text_primary, text_secondary, accent, compact_view, narrow_view, dark_theme):
    pass
# WARNING: Decompyle incomplete


def _build_feedback_status_badge(ctrl = None, state = None, *, narrow_view, accent, dark_theme):
    if not bool(state.get('enabled')):
        label = ctrl.t('settings_feedback_status_disabled_short')
        tone = ft.Colors.RED_300 if dark_theme else ft.Colors.ERROR
    elif bool(state.get('loading')):
        label = ctrl.t('settings_feedback_status_loading_short')
        tone = accent
    elif bool(state.get('daily_limit_reached')):
        label = ctrl.t('settings_feedback_status_limit_short')
        tone = wallet_color_tokens(is_dark = dark_theme).warning
    elif not bool(state.get('session_active')):
        label = ctrl.t('settings_feedback_status_login_short')
        tone = wallet_color_tokens(is_dark = dark_theme).warning
    else:
        label = ctrl.t('settings_feedback_status_ready_short')
        tone = ft.Colors.GREEN_300 if dark_theme else accent
    return build_settings_status_badge(label = label, tone = tone, narrow_view = narrow_view)


def _feedback_status_line(ctrl = None, state = None):
    chunks = []
    if not bool(state.get('enabled')):
        chunks.append(ctrl.t('settings_feedback_status_disabled_short'))
    elif not bool(state.get('session_active')):
        chunks.append(ctrl.t('settings_feedback_login_required'))
    elif bool(state.get('loading')):
        chunks.append(ctrl.t('settings_feedback_status_loading_short'))
    else:
        chunks.append(ctrl.t('settings_feedback_ready'))
    if not state.get('error'):
        state.get('error')
    error_text = str('').strip()
    if error_text:
        chunks.append(ctrl._sanitize_user_notification_text(ctrl.t(error_text), error = True))
    elif bool(state.get('daily_limit_reached')):
        chunks.append(ctrl.t('client_feedback_daily_limit_reached'))
    if not state.get('items'):
        state.get('items')
    items = list([])
    if items:
        chunks.append(ctrl.t('settings_feedback_items_count').format(count = len(items)))
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(chunks())

SPEC = SettingsTabSpec(key = 'feedback', label_key = 'settings_tab_feedback', build_content = build_settings_feedback_tab)
