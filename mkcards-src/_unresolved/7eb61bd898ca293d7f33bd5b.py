# Source Generated with Decompyle++
# File: 7eb61bd898ca293d7f33bd5b.pyc (Python 3.12)

'''أدوات مشتركة لشاشة تسجيل الدخول.

هذا الملف يجمع إعدادات الشكل العامة وبعض المساعدات الصغيرة
حتى يبقى ملف `login.py` مركزاً على تدفق الدخول نفسه.
'''
from __future__ import annotations
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any
import flet as ft
from mkcards.ui_flet.wallet_theme import WALLET_BG_ALT, WALLET_BLUE, WALLET_BLUE_DARK, WALLET_DARK_BORDER, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, WALLET_DARK_SURFACE_SOFT, WALLET_GOLD, WALLET_GREEN, WALLET_NAVY, WALLET_SURFACE, readable_text_on, wallet_accent_blue, wallet_shadow, wallet_soft_shadow, wallet_color_tokens, wallet_primary_gradient, SPACING_MD, SPACING_LG, SPACING_XL
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
LoginViewCtx = <NODE:12>()

def build_login_view_ctx(ctrl = None):
    '''يبني سياقاً موحداً للألوان والمقاسات بنظام ألوان أزرق مريح وهادئ للعين.'''
    is_rtl = ctrl.page.rtl
    main_align = ft.TextAlign.RIGHT if is_rtl else ft.TextAlign.LEFT
    dark_theme = bool(ctrl.state.theme == 'dark')
    desktop_lg_media = ctrl.is_large_desktop_view(1280)
    desktop_xl_media = ctrl.is_large_desktop_view(1540)
    tokens = wallet_color_tokens(is_dark = dark_theme)
    accent = tokens.primary
    brand = '#0F766E' if not dark_theme else '#2DD4BF'
    warm_accent = '#B7791F' if not dark_theme else '#FBBF24'
    text_primary = tokens.text_primary
    text_secondary = tokens.text_secondary
    outline_color = tokens.border
    surface_low = tokens.surface_high
    surface_high = tokens.surface
    card_bg = tokens.surface
    accent_tint_soft = ft.Colors.with_opacity(0.06, accent)
    selected_router_bg = ft.Colors.with_opacity(0.18, accent)
    compact_view = ctrl.is_compact_view(920)
    narrow_view = ctrl.is_compact_view(560)
    viewport_height = ctrl.viewport_height()
    if narrow_view:
        narrow_view
    spacious_phone = viewport_height >= 720
    card_shadow = wallet_shadow(0.045 if dark_theme else 0.035, blur = 22 if compact_view else 28, y = 6 if compact_view else 8)
    brand_gradient = wallet_primary_gradient()
    action_btn_height = 44 if narrow_view else 50
    field_height = 52 if narrow_view else 56
    action_btn_padding = ft.Padding.symmetric(horizontal = 12 if narrow_view else 16, vertical = 8 if narrow_view else 10)
    action_btn_shape = ft.RoundedRectangleBorder(radius = 12 if narrow_view else 14)
    if narrow_view:
        pass
    elif compact_view:
        pass
    elif desktop_xl_media:
        pass
    elif desktop_lg_media:
        pass
    
    page_padding = 22
    if spacious_phone:
        pass
    elif narrow_view:
        pass
    elif compact_view:
        pass
    elif desktop_lg_media:
        pass
    
    card_padding = 22
    ip_field_width = 34 if narrow_view else 68
    if narrow_view:
        pass
    elif desktop_lg_media:
        pass
    
    saved_list_height = 268
    if desktop_xl_media:
        pass
    elif desktop_lg_media:
        pass
    
    if narrow_view:
        pass
    elif desktop_lg_media:
        pass
    
    card_host_width = page_padding * 2(0, horizontal_margin = 24 + 6)
    section_gap = 8 if narrow_view else SPACING_LG
    if narrow_view:
        pass
    elif desktop_lg_media:
        pass
    
    panel_gap = SPACING_LG
    field_gap = 8 if narrow_view else SPACING_LG
    primary_overlay = {
        ft.ControlState.PRESSED: ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
        ft.ControlState.HOVERED: ft.Colors.with_opacity(0.1, ft.Colors.WHITE) }
    accent_overlay = {
        ft.ControlState.PRESSED: ft.Colors.with_opacity(0.12, accent),
        ft.ControlState.HOVERED: ft.Colors.with_opacity(0.05, accent) }
    danger_overlay = {
        ft.ControlState.PRESSED: ft.Colors.with_opacity(0.18, ft.Colors.ERROR),
        ft.ControlState.HOVERED: ft.Colors.with_opacity(0.08, ft.Colors.ERROR) }
    danger_border = ft.Colors.with_opacity(0.15, ft.Colors.ERROR)
    primary_fg = readable_text_on(accent)
    primary_btn_style = ft.ButtonStyle(bgcolor = accent, color = primary_fg, padding = action_btn_padding, shape = action_btn_shape, side = ft.BorderSide(width = 1, color = ft.Colors.with_opacity(0.15, accent)), overlay_color = primary_overlay)
    secondary_btn_style = ft.ButtonStyle(bgcolor = surface_high, color = text_primary, padding = action_btn_padding, shape = action_btn_shape, side = ft.BorderSide(width = 1, color = outline_color), overlay_color = accent_overlay)
    icon_btn_style = ft.ButtonStyle(bgcolor = surface_high, padding = ft.Padding.all(8), overlay_color = accent_overlay, shape = ft.RoundedRectangleBorder(radius = 12), side = ft.BorderSide(width = 1, color = outline_color))
    danger_icon_btn_style = ft.ButtonStyle(bgcolor = ft.Colors.with_opacity(0.05, ft.Colors.ERROR), padding = ft.Padding.all(8), overlay_color = danger_overlay, shape = ft.RoundedRectangleBorder(radius = 12), side = ft.BorderSide(width = 1, color = danger_border))
    dialog_btn_style = ft.ButtonStyle(overlay_color = accent_overlay, padding = ft.Padding.symmetric(horizontal = 16, vertical = 12), shape = ft.RoundedRectangleBorder(radius = 10))
    enter_icon = ft.Icons.ARROW_BACK if is_rtl else ft.Icons.ARROW_FORWARD
# WARNING: Decompyle incomplete


def build_login_section_header(ctx = None, label = None, icon = None, *, tone):
    '''يبني عنوان قسم صغير داخل بطاقة الدخول بشكل أنيق وهادئ.'''
    if not tone:
        tone
    tone = ctx.accent
    if ctx.spacious_phone:
        pass
    elif ctx.narrow_view:
        pass
    
    if ctx.spacious_phone:
        pass
    elif ctx.narrow_view:
        pass
    
    if ctx.spacious_phone:
        pass
    elif ctx.narrow_view:
        pass
    
    icon_chip = 7 if ctx.narrow_view else 8(width = ft.Colors.with_opacity(0.1, tone), height = ft.Alignment.CENTER, border_radius = None, bgcolor = ft.Icon, alignment = icon, content = 14(13, size = 14, color = tone))
    header_controls = [
        icon_chip,
        ft.Text(label, size = 14, weight = ft.FontWeight.W_700, color = ctx.text_primary, expand = True)]
    if ctx.is_rtl:
        header_controls = list(reversed(header_controls))
    if ctx.narrow_view:
        return ft.Row(controls = header_controls, spacing = 7)
    return None(controls = ft.Row, spacing = header_controls)


def build_login_option_tile(ctx = None, label = None, control = None, icon = None, *, tone):
    '''يبني بطاقة خيار موحدة للمفاتيح والإعدادات الجانبية بتصميم مريح للعين.'''
    pass
# WARNING: Decompyle incomplete


def set_show_advanced(ctrl = None, value = None, persist = None):
    '''إظهار أو إخفاء الحقول المتقدمة ثم إعادة البناء.'''
    ctrl.state.login_show_advanced = value
    persist()
    ctrl.rebuild()


def set_load_sessions(ctrl = None, value = None):
    '''تفعيل الجلسات المحفوظة مع ضبط التبويب الحالي.'''
    ctrl.state.login_load_sessions = value
    if not ctrl.state.login_load_sessions:
        ctrl.state.login_tab = 'credentials'
    ctrl.persist_login_settings()
    ctrl.rebuild()


def set_attr(ctrl = None, attr = None, value = None, persist = ('ctrl', "'AppController'", 'attr', 'str', 'return', 'None')):
    '''مساعد صغير لتحديث قيمة في الحالة ثم حفظها.'''
    setattr(ctrl.state, attr, value)
    persist()

