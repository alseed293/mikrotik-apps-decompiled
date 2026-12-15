# Source Generated with Decompyle++
# File: 240f72012a027ef6335ff809.pyc (Python 3.12)

'''تبويب الراوترات والجلسات المحفوظة.'''
from __future__ import annotations
from collections.abc import Awaitable, Callable, Sequence
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.button_loading import button_loading_handler
from mkcards.ui_flet.wallet_theme import readable_text_on, wallet_empty_state
from base import LoginViewCtx
if TYPE_CHECKING:
    from mkcards.domain.entities import Router, RouterConnectionProfile

def build_saved_routers_list(ctx = None, *, routers, selected_router_id, on_pick_saved, on_pick_method, on_edit_saved, on_delete_saved, on_connect_saved):
    '''يبني قائمة الراوترات المحفوظة مع تمييز العنصر المحدد وتأثيرات حركية عصرية.'''
    pass
# WARNING: Decompyle incomplete


def build_saved_box(ctx = None, *, saved_list, on_refresh, on_add, on_login_saved, on_enter_app, visible):
    '''يبني تبويب الراوترات المحفوظة بلوحة حديثة ومنظمة.'''
    if ctx.narrow_view:
        pass
    elif ctx.narrow_view:
        pass
    
    if ctx.narrow_view:
        pass
    elif ctx.dark_theme:
        pass
    
    return None if ctx.narrow_view else ft.Border.all(1, ctx.outline_color)(padding = None, border_radius = None, bgcolor = ft.BoxShadow, border = 10, shadow = 0(blur_radius = None, spread_radius = ft.Colors.with_opacity, color = 0.06(0.04, ft.Colors.BLACK), offset = ft.Offset(0, 3)), visible = visible, content = ft.Column(controls = [
        ft.Row(controls = [
            ft.Text(ctx.ctrl.t('login_tab_saved'), weight = ft.FontWeight.W_800, color = ctx.text_primary, size = 14, expand = True),
            ft.Row(controls = [
                ft.IconButton(icon = ft.Icons.REFRESH_ROUNDED, on_click = on_refresh, style = ctx.icon_btn_style, tooltip = ctx.ctrl.t('refresh')),
                ft.IconButton(icon = ft.Icons.ADD_ROUNDED, on_click = on_add, style = ctx.icon_btn_style, tooltip = ctx.ctrl.t('add'))], tight = True, spacing = 6)], alignment = ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Container(height = ctx.saved_list_height, border_radius = 14, bgcolor = ctx.surface_low, border = ft.Border.all(1, ctx.outline_color), padding = 6 if ctx.narrow_view else 10, content = saved_list),
        ft.ResponsiveRow(controls = [
            ft.Container(col = {
                'xs': 12,
                'sm': 6 }, content = ft.Button(content = ctx.ctrl.t('login_btn'), icon = ft.Icons.LOGIN_ROUNDED, on_click = button_loading_handler(on_login_saved, ctx.ctrl.t('connecting'), color = readable_text_on(ctx.accent)), style = ctx.primary_btn_style, height = ctx.action_btn_height, expand = True)),
            ft.Container(col = {
                'xs': 12,
                'sm': 6 }, content = ft.OutlinedButton(content = ctx.ctrl.t('enter_app'), icon = ctx.enter_icon, on_click = on_enter_app, style = ctx.secondary_btn_style, height = ctx.action_btn_height, expand = True))], breakpoints = {
            'xs': 0,
            'sm': 320 }, spacing = 8 if ctx.narrow_view else 12, run_spacing = 8 if ctx.narrow_view else 12)], spacing = ctx.section_gap))

