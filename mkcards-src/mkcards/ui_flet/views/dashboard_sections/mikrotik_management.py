# Source Generated with Decompyle++
# File: mikrotik_management.pyc (Python 3.12)

'''MikroTik management service hub within the existing dashboard detail route.'''
from __future__ import annotations
import flet as ft
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding
from mkcards.ui_flet.wallet_theme import wallet_color_tokens
from base import DashboardThemeCtx

def resolve_mikrotik_management_view(ctrl = None):
    '''Keep the leaf local to the current router and login; perform no I/O.'''
    selected = getattr(ctrl.state, 'selected_router_id', None)
    session_resolver = getattr(ctrl, '_netwatch_telegram_session_context', None)
    session = session_resolver() if callable(session_resolver) else None
    context = (selected, session)
# WARNING: Decompyle incomplete


def build_mikrotik_ip_bindings_page(ctx = None):
    '''Reuse the live table for repeated dashboard paints of the same view.'''
    ctrl = ctx.ctrl
    page_key = (getattr(ctrl, '_dashboard_mikrotik_context', None), ctrl.capture_active_view_guard(), bool(ctx.dark_theme), bool(ctx.compact_view), bool(ctx.narrow_view), bool(ctx.is_rtl))
    page = getattr(ctrl, '_dashboard_ip_bindings_page', None)
# WARNING: Decompyle incomplete


def build_mikrotik_management_hub(ctx = None, *, on_workspace_open, on_monitoring_open, on_ip_bindings_open, on_reboot_open, on_back):
    '''Use the system service-card layout for implemented router services.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_mikrotik_ip_bindings_page',
    'build_mikrotik_management_hub',
    'resolve_mikrotik_management_view']
