# Source Generated with Decompyle++
# File: main.pyc (Python 3.12)

'''
الشاشة الرئيسية (Main).

الصفحة الرئيسية تعرض بطاقات الخدمات فقط، وأي صفحة فرعية تُعرض منفصلة
مع زر رجوع في AppBar للعودة إلى الرئيسية.
'''
from __future__ import annotations
import logging
import time
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_NAVY, WALLET_SURFACE, WALLET_DARK_BG, WALLET_DARK_SURFACE, WALLET_DARK_BORDER, wallet_card_border, wallet_color_tokens, wallet_empty_state, wallet_glow_shadow, wallet_accent_blue, safe_area, wallet_soft_shadow
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_LOG = logging.getLogger('mkcards')

def build_main_root(ctrl = None):
    '''بناء غلاف بسيط للمحتوى فقط بدون قائمة جانبية.'''
    dark_theme = bool(ctrl.state.theme == 'dark')
    compact_view = ctrl.is_compact_view(980)
    narrow_view = ctrl.is_compact_view(560)
    phone_view = ctrl.is_compact_view(640)
    desktop_lg_media = ctrl.is_large_desktop_view(1280)
    desktop_xl_media = ctrl.is_large_desktop_view(1600)
    laptop_tier = ctrl.laptop_layout_tier()
    if not ctrl.is_mobile_platform():
        ctrl.is_mobile_platform()
    full_bleed_mobile = bool(narrow_view)
    page_margin = ctrl.adaptive_page_margin()
    panel_bg = ft.Colors.with_opacity(0.96, WALLET_DARK_SURFACE) if dark_theme else ft.Colors.with_opacity(0.99, WALLET_SURFACE)
    panel_gradient = None
    panel_border = wallet_card_border(is_dark = dark_theme, tone = WALLET_DARK_BORDER if dark_theme else None)
    panel_shadow = None
    mobile_bottom_inset = 0
    if full_bleed_mobile:
        pass
    elif phone_view:
        pass
    elif compact_view:
        pass
    
    base_panel_pad = ctrl.adaptive_spacing(compact = 14, base = 16, large = 20, xlarge = 22)
    panel_padding = ft.Padding.only(left = base_panel_pad, top = 0 if full_bleed_mobile else max(6, base_panel_pad), right = base_panel_pad, bottom = base_panel_pad + mobile_bottom_inset)
    android_content_switch = bool(ctrl.is_android_platform())
    initial_content = build_main_content(ctrl)
    content_frame = ft.Container(expand = True, opacity = 1, animate_opacity = None, content = initial_content)
    content_frame.offset = ft.Offset(0, 0)
    content_frame.animate_offset = None
    transition_accent = wallet_accent_blue(dark_theme)
    navigation_loading_overlay = ft.Container(key = 'main_navigation_loading_overlay', expand = True, visible = False, opacity = 0, animate_opacity = None if android_content_switch else ft.Animation(90, ft.AnimationCurve.EASE_OUT), alignment = ft.Alignment.CENTER, bgcolor = WALLET_DARK_SURFACE if dark_theme else WALLET_SURFACE, on_click = (lambda _e: pass), content = ft.Container(padding = ft.Padding.symmetric(horizontal = 18, vertical = 13), border_radius = 18, bgcolor = ft.Colors.with_opacity(0.98, WALLET_DARK_SURFACE if dark_theme else WALLET_SURFACE), border = ft.Border.all(1, ft.Colors.with_opacity(0.28, transition_accent)), shadow = wallet_soft_shadow(0.025, blur = 12, y = 3), content = ft.Row(controls = [
        ft.ProgressRing(width = 22, height = 22, stroke_width = 2.6, color = transition_accent),
        ft.Text(ctrl.t('loading_data'), size = 12, weight = ft.FontWeight.W_600, color = ft.Colors.WHITE if dark_theme else WALLET_NAVY)], spacing = 10, tight = True, vertical_alignment = ft.CrossAxisAlignment.CENTER)))
    content_stack = ft.Stack(expand = True, controls = [
        content_frame,
        navigation_loading_overlay])
    if full_bleed_mobile:
        pass
    elif not compact_view:
        pass
    
    content_panel = panel_padding(expand = 0 if full_bleed_mobile else 16, padding = panel_bg, border_radius = panel_gradient, bgcolor = None, gradient = panel_border, border = None, shadow = None if full_bleed_mobile else panel_shadow, content = content_stack)
    content_host = safe_area(content_panel, top = not full_bleed_mobile, expand = True)
    if desktop_lg_media:
        content_host = ft.Container(expand = True, alignment = ft.Alignment.TOP_CENTER, padding = ft.Padding.only(left = page_margin, right = page_margin, top = max(2, page_margin // 4), bottom = max(8, page_margin - 2)), content = ft.Container(expand = True, content = content_host))
    if compact_view:
        if full_bleed_mobile:
            pass
        elif phone_view or narrow_view:
            pass
        
        root = 0(expand = 2, padding = 4, bgcolor = WALLET_DARK_BG if dark_theme else WALLET_BG, gradient = None, content = content_host)
    elif desktop_lg_media:
        pass
    
    root = None(expand = ft.Padding.only, padding = page_margin(left = 4, right = page_margin if desktop_lg_media else 4, top = max(1, page_margin // 4) if desktop_lg_media else 2, bottom = page_margin if desktop_lg_media else 4), bgcolor = WALLET_DARK_BG if dark_theme else WALLET_BG, gradient = None, content = content_host)
    if desktop_lg_media:
        root = ft.Stack(expand = True, controls = [
            ft.Container(expand = True, padding = page_margin, bgcolor = WALLET_DARK_BG if dark_theme else WALLET_BG, gradient = None),
            content_host])
    
    try:
        ctrl._main_content_panel = content_panel
        ctrl._main_content_frame = content_frame
        ctrl._main_navigation_loading_overlay = navigation_loading_overlay
        ctrl._main_navigation_transition_target = None
        ctrl._main_navigation_transition_signature = None
        ctrl._main_navigation_transition_started_at = 0
        active_signature = getattr(ctrl, '_active_view_signature', None)
        ctrl._main_content_signature = active_signature() if callable(active_signature) else None
        ctrl._main_content_base_panel_pad = base_panel_pad
        ctrl._main_nav_refresh = None
        return root
    except Exception:
        ft.Container
        return root



def _main_view_name(ctrl = None, idx = None, settings_idx = None, profile_idx = ('ctrl', "'AppController'", 'idx', 'int', 'settings_idx', 'int', 'profile_idx', 'int', 'return', 'str')):
    if idx == 0:
        return 'dashboard'
    if idx == 1:
        return 'usermanager_system'
    if idx == 2:
        return 'hotspot_system'
    if idx == 3:
        return 'hotspot_actives'
    if idx == 4:
        return 'card_designs'
    if idx == 5:
        return 'accounting'
    if idx == 6:
        return 'expenses'
    if idx == profile_idx:
        return 'profile'
    if idx == settings_idx:
        return 'settings'
    return 'settings_fallback'


def build_main_content(ctrl = None):
    '''اختيار محتوى الصفحة حسب رقم التنقل الحالي.

    Data-level caches live in the controller/view loaders.  Do not cache Flet
    control trees here: re-attaching old controls after route changes can make
    Flutter receive patches for detached children on Android.
    '''
    started = time.monotonic()
    idx = ctrl.state.nav_index
    settings_idx = ctrl.resolve_settings_nav_index()
    profile_idx = ctrl.resolve_profile_nav_index()
    view_name = _main_view_name(ctrl, idx, settings_idx, profile_idx)
    if idx == 0:
        build_dashboard_view = build_dashboard_view
        import mkcards.ui_flet.views.dashboard
        content = build_dashboard_view(ctrl)
    elif idx == 1:
        build_usermanager_system_view = build_usermanager_system_view
        import mkcards.ui_flet.views.usermanager_system
        content = build_usermanager_system_view(ctrl)
    elif idx == 2:
        build_hotspot_system_view = build_hotspot_system_view
        import mkcards.ui_flet.views.hotspot_system
        content = build_hotspot_system_view(ctrl)
    elif idx == 3:
        build_hotspot_actives_view = build_hotspot_actives_view
        import mkcards.ui_flet.views.hotspot_actives
        content = build_hotspot_actives_view(ctrl)
    elif idx == 4:
        build_card_designs_view = build_card_designs_view
        import mkcards.ui_flet.views.card_designs
        content = build_card_designs_view(ctrl)
    elif idx == 5:
        build_accounting_view = build_accounting_view
        import mkcards.ui_flet.views.accounting
        
        try:
            content = build_accounting_view(ctrl)
        if idx == 6:
            build_expenses_view = build_expenses_view
            import mkcards.ui_flet.views.expenses
            content = build_expenses_view(ctrl)
        elif idx == profile_idx:
            build_profile_view = build_profile_view
            import mkcards.ui_flet.views.settings
            content = build_profile_view(ctrl)
        elif idx == settings_idx:
            build_settings_view = build_settings_view
            import mkcards.ui_flet.views.settings
            content = build_settings_view(ctrl)
        else:
            build_settings_view = build_settings_view
            import mkcards.ui_flet.views.settings
            content = build_settings_view(ctrl)

    elapsed_ms = (time.monotonic() - started) * 1000
    if elapsed_ms >= 150:
        _LOG.info('main_content_build_slow view=%s nav=%s elapsed_ms=%.1f', view_name, idx, elapsed_ms)
    return content
    except Exception:
        ex = None
        if not ctrl.present_business_policy_error(ex):
            raise 
        policy_error = ctrl._business_policy_error_from_exception(ex)
        if not getattr(policy_error, 'reason_code', ''):
            getattr(policy_error, 'reason_code', '')
        reason = str('')
        if reason == 'daily_card_limit_exceeded':
            pass
        elif reason == 'paid_feature_required':
            pass
        
        title_key = 'access_policy_unavailable_title'
        tokens = wallet_color_tokens(is_dark = ctrl.state.theme == 'dark')
        content = ft.Container(expand = True, padding = 12, content = wallet_empty_state(title = ctrl.t(title_key), is_dark = ctrl.state.theme == 'dark', icon = getattr(ft.Icons, 'LOCK_OUTLINE', ft.Icons.LOCK), tone = tokens.primary, compact = True, expand = True))
        ex = None
        del ex
        continue
        ex = None
        del ex

