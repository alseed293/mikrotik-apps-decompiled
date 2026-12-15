# Source Generated with Decompyle++
# File: 249fe96bb15ee088daa290e4.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import base64
import inspect
import logging
import math
import os
import re
import sys
import time
import urllib.parse as urllib
from contextlib import suppress
from functools import update_wrapper
from pathlib import Path
from typing import Callable
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.infra.access_policy import FreeModeDisabled
from mkcards.ui_flet.business_feature_controls import ensure_business_feature_allowed_ui
from mkcards.ui_flet.i18n import t as tr
from mkcards.ui_flet.navigation import NAV_ITEMS
from mkcards.ui_flet.navigation_logger import nav_log_event, nav_log_exception, nav_log_perf, nav_monotonic_ms
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.state import AppState
from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_BG_ALT, WALLET_BLUE, WALLET_BLUE_DARK, WALLET_BORDER, WALLET_DARK_BG, WALLET_DARK_BORDER, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, WALLET_DARK_SURFACE_SOFT, WALLET_GREEN, WALLET_MUTED, WALLET_NAVY, WALLET_PRIMARY, WALLET_READABLE_FONT_FAMILY, WALLET_SURFACE, WALLET_TEXT_LINE_HEIGHT, readable_text_on, wallet_accent_blue, wallet_color_tokens, wallet_glow_shadow, wallet_primary_gradient, wallet_soft_shadow, wallet_text_style
_MAIN_NAVIGATION_TARGET_SETTLE_S = 0.016

class NavigationControllerMixin:
    
    def _leave_dashboard_netwatch_monitoring_page(self = None):
        """Cancel the page's manual probe when navigation leaves its leaf."""
        manager = getattr(self, '_dashboard_netwatch_monitoring_page_manager', None)
    # WARNING: Decompyle incomplete

    
    def _ensure_global_free_navigation_access(self = None):
        checker = getattr(self, '_require_global_free_access', None)
        if callable(checker):
            
            try:
                checker()
                return True
                return True
            except FreeModeDisabled:
                error = None
                self.present_business_policy_error(error)
                error = None
                del error
                return False
                error = None
                del error


    
    def clear_manage_cards_search(self = None, *, reason):
        '''Clear the transient Manage Cards search after leaving its surface.'''
        if not getattr(self.state, 'batches_search_term', ''):
            getattr(self.state, 'batches_search_term', '')
        current = str('')
        if not current:
            return False
        self.state.batches_search_term = ''
        self.state.batches_page_index = 1
        if not reason:
            reason
        logging.getLogger('mkcards').info('manage_cards_search_cleared reason=%s', str('exit'))
        return True

    
    def set_lang(self = None, lang = None):
        '''تغيير لغة الواجهة ثم إعادة بناء الشاشة.'''
        if lang not in ('ar', 'en'):
            return None
        if lang == self.state.lang:
            return None
        self.state.lang = lang
        self.schedule_save_settings()
        self.rebuild()

    
    def toggle_theme(self = None):
        '''تبديل الثيم بين (فاتح/داكن).'''
        prev_theme = self.state.theme
        next_theme = 'light' if prev_theme == 'dark' else 'dark'
        self._pending_theme_transition = None
        self.state.theme = next_theme
        self.schedule_save_settings()
        self.rebuild()

    
    def _apply_mobile_theme_chrome(self = None):
        '''تطبيق أساسيات الثيم على الصفحة بدون إعادة بناء محتوى الموبايل فوراً.'''
        
        try:
            self.page.theme_mode = ft.ThemeMode.DARK if self.state.theme == 'dark' else ft.ThemeMode.LIGHT
            self.page.title = self.t('app_title')
            self.page.rtl = self.state.lang == 'ar'
            self.page.bgcolor = WALLET_DARK_BG if self.state.theme == 'dark' else WALLET_BG
            suppress(Exception)
            self._update_appbar_state_refs(update_controls = False)
            
            try:
                None(None, None)
                suppress(Exception)
                self._sync_android_views_for_current_state()
                
                try:
                    None(None, None)
                    suppress(Exception)
                    self.page.update()
                    
                    try:
                        None(None, None)
                        return None
                        with None:
                            if not None:
                                pass
                        
                        try:
                            continue
                            with None:
                                if not None:
                                    pass
                            
                            try:
                                continue
                                with None:
                                    if not None:
                                        pass
                                
                                try:
                                    return None
                                    
                                    try:
                                        pass
                                    except Exception:
                                        ex = None
                                        self.log_exception(ex, context = 'mobile_theme_chrome')
                                        ex = None
                                        del ex
                                        return None
                                        ex = None
                                        del ex









    
    def _schedule_mobile_theme_rebuild(self = None):
        pass
    # WARNING: Decompyle incomplete

    _theme_transition_base_color = (lambda theme = None: if theme == 'dark':
'#0F1116''#F7F8FB')()
    
    def _play_theme_transition(self = None, from_theme = None, to_theme = None, *, switch_on_cover):
        pass
    # WARNING: Decompyle incomplete

    
    def _maybe_play_theme_transition(self = None):
        pending = getattr(self, '_pending_theme_transition', None)
        if not pending:
            return None
        self._pending_theme_transition = None
        self._play_theme_transition(pending, self.state.theme)

    
    def build_theme_btn(self = None, *, compact):
        '''زر تبديل الثيم.'''
        pass
    # WARNING: Decompyle incomplete

    
    def build_lang_menu(self = None, *, compact):
        '''قائمة اختيار اللغة.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _resolve_appbar_context_label(self = None, active_idx = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _resolve_compact_appbar_tab_label(self = None, active_idx = None):
        '''تسمية مختصرة وواضحة لشارة AppBar في العرض المدمج.

        في الشاشات الضيقة نعرض اسم الصفحة الفرعية الحالية إن وُجد
        (مثل: تقارير اليوزرمنجر) بدل الاكتفاء باسم النظام العام
        لأن ذلك يسهّل فهم مكان المستخدم أثناء التنقل السريع.
        '''
        pass
    # WARNING: Decompyle incomplete

    
    def _resolve_appbar_router_summary(self = None):
        selected_router = self.get_router(self.state.selected_router_id) if self.state.selected_router_id else None
        overview = None
        error_text = ''
        label = ''
        rid = None
    # WARNING: Decompyle incomplete

    
    def _resolve_appbar_router_status_color(self = None, status = None):
        if not status:
            status
        normalized = str('').strip().lower()
        if normalized == 'online':
            if self.state.theme == 'dark':
                return ft.Colors.GREEN_300
            return None.Colors.GREEN_700
        if None == 'error':
            if self.state.theme == 'dark':
                return ft.Colors.RED_300
            return None.Colors.RED_700
        return None(self.state.theme == 'dark')

    
    def _resolve_appbar_connectivity_status(self = None):
        '''Return the device-network state rendered in the compact AppBar.'''
        if not getattr(self, '_connectivity_types', ()):
            getattr(self, '_connectivity_types', ())
    # WARNING: Decompyle incomplete

    
    def _resolve_appbar_subscription_badge(self = None):
        '''Project the authenticated session plan without deriving it locally.'''
        session = getattr(self, '_client_api_session', None)
        policy = getattr(session, 'access_policy', None)
        if not getattr(session, 'plan_type', ''):
            getattr(session, 'plan_type', '')
            if not getattr(policy, 'plan', ''):
                getattr(policy, 'plan', '')
        plan = str('').strip().lower()
        labels = {
            'trial': 'appbar_subscription_trial',
            'free': 'appbar_subscription_free',
            'paid': 'appbar_subscription_paid' }
        label_key = labels.get(plan)
    # WARNING: Decompyle incomplete

    
    def _publish_appbar_subscription_badge_if_changed(self = None):
        '''Publish one mounted badge patch only when its rendered state changed.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _update_appbar_connectivity_refs(self = None, *, update_controls):
        '''Refresh the compact AppBar connection chip without rebuilding the view.'''
        (_connected, label, color) = self._resolve_appbar_connectivity_status()
        dot = getattr(self, '_appbar_connectivity_dot', None)
        text = getattr(self, '_appbar_connectivity_text', None)
        chip = getattr(self, '_appbar_connectivity_chip', None)
    # WARNING: Decompyle incomplete

    
    def _resolve_appbar_profile_initials(self = None):
        if not self.state.login_username:
            self.state.login_username
        raw = str('').strip()
    # WARNING: Decompyle incomplete

    
    def _load_appbar_profile_image_bytes(self = None):
        return self.load_profile_image_bytes_cached()

    
    def _update_appbar_state_refs(self = None, *, update_controls):
        active_idx = max(0, min(self.state.nav_index, len(NAV_ITEMS) - 1))
        active_item = NAV_ITEMS[active_idx]
        if update_controls:
            update_controls
        update_refs_now = bool(not self.is_android_platform())
    # WARNING: Decompyle incomplete

    
    def _main_root_is_mounted(self = None):
        main_root = getattr(self, '_main_root', None)
    # WARNING: Decompyle incomplete

    
    def _clear_mobile_bottom_overlay_controls(self = None):
        overlay = getattr(self.page, 'overlay', None)
    # WARNING: Decompyle incomplete

    
    def _sync_mobile_home_bottom_overlay(self = None):
        '''Synchronize the Home-only bottom bar without requiring a rebuild.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _replace_mobile_home_bottom_overlay_controls(self = None):
        '''Reconcile a fresh mobile overlay tree instead of mutating frozen controls.'''
        overlay = getattr(self.page, 'overlay', None)
    # WARNING: Decompyle incomplete

    
    def _schedule_mobile_tree_growth(self = None, token = None):
        '''Reveal the frozen-safe shortcut tree once without a recurring rebuild.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _mark_main_content_signature_current(self = None):
        self._main_content_signature = self._active_view_signature()

    
    def _begin_main_navigation_transition(self = None, *, target_idx, target_signature):
        '''Paint a lightweight content-area loader before building the target view.'''
        if not self.state.screen != 'main' or self._main_root_is_mounted():
            return False
        overlay = getattr(self, '_main_navigation_loading_overlay', None)
    # WARNING: Decompyle incomplete

    
    def _finish_main_navigation_transition(self = None, *, token, update_overlay, sync_home_bottom_overlay):
        pass
    # WARNING: Decompyle incomplete

    
    def _schedule_main_navigation_content_swap(self = None):
        '''Build a desktop target after the loader received one paint cycle.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _schedule_android_main_content_swap(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def set_nav(self = None, idx = None):
        '''تغيير صفحة التنقل الجانبي.'''
        pass
    # WARNING: Decompyle incomplete

    
    def consume_settings_tab_override_once(self = None):
        '''إرجاع override تبويب الإعدادات مرة واحدة ثم مسحه.'''
        if not getattr(self, '_settings_tab_override_once', ''):
            getattr(self, '_settings_tab_override_once', '')
        raw = str('').strip().lower()
        self._settings_tab_override_once = None
        if raw in frozenset({'plans', 'routers', 'subscriptions'}):
            return 'settings'
        if raw in frozenset({'backups', 'feedback', 'settings'}):
            return raw

    
    def resolve_settings_nav_index(self = None):
        '''إرجاع رقم صفحة الإعدادات/الصيانة داخل NAV_ITEMS.'''
        for idx, item in enumerate(NAV_ITEMS):
            if not getattr(item, 'label_key', '') == 'nav_settings_maintenance':
                continue
            
            return enumerate(NAV_ITEMS), idx
        return max(0, len(NAV_ITEMS) - 1)

    
    def resolve_profile_nav_index(self = None):
        '''إرجاع رقم صفحة الملف الشخصي داخل NAV_ITEMS.'''
        for idx, item in enumerate(NAV_ITEMS):
            if not getattr(item, 'label_key', '') == 'nav_profile':
                continue
            
            return enumerate(NAV_ITEMS), idx
        return self.resolve_settings_nav_index()

    _is_leaf_main_route = (lambda route = None: if not route:
routenormalized = str('').strip().lower()if not normalized == '/main/profile':
normalized == '/main/profile'normalized.startswith('/main/settings/'))()
    
    def _remember_main_leaf_back_anchor(self = None, candidate = None):
        if not candidate:
            candidate
            if not self._route_for_current_state():
                self._route_for_current_state()
        route = str('').strip()
        if not route.startswith('/main/'):
            return None
        if self._is_leaf_main_route(route):
            return None
        self._main_leaf_back_anchor_route = route

    
    def _resolve_main_leaf_back_anchor(self = None, current_base_route = None):
        if not current_base_route:
            current_base_route
            if not self._route_for_current_state():
                self._route_for_current_state()
        current_route = str('').strip()
        if not getattr(self, '_main_leaf_back_anchor_route', ''):
            getattr(self, '_main_leaf_back_anchor_route', '')
        anchor = str('').strip()
        if not anchor.startswith('/main/'):
            return '/main/home'
        if self._is_leaf_main_route(anchor):
            return '/main/home'
        if anchor == current_route:
            return '/main/home'
        return anchor

    
    def open_home(self = None):
        '''الانتقال للرئيسية.'''
        self._mobile_ops_open = False
        self._leave_dashboard_netwatch_monitoring_page()
        suppress(Exception)
        self._dashboard_mobile_detail = ''
        self._dashboard_detail_loading = ''
        self._dashboard_detail_closing = ''
        if not getattr(self, '_dashboard_detail_refresh_token', 0):
            getattr(self, '_dashboard_detail_refresh_token', 0)
        self._dashboard_detail_refresh_token = int(0) + 1
        None(None, None)
        suppress(Exception)
        self._um_mobile_menu_visible = False
        None(None, None)
        suppress(Exception)
        self._um_mobile_detail = ''
        None(None, None)
        suppress(Exception)
        self._hotspot_mobile_menu_visible = True
        self._hotspot_mobile_detail = ''
        None(None, None)
        self.set_nav(0)
        return None
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        continue

    
    def open_services(self = None):
        '''الانتقال إلى النظام/الخدمات الحالية (User Manager أو Hotspot).'''
        self._mobile_ops_open = False
        target = self.resolve_current_system_nav()
        if target == 1:
            self._um_mobile_detail = ''
        elif target == 2:
            self._hotspot_mobile_detail = ''
        if self.is_compact_view(920):
            if target == 1:
                if not getattr(self.state, 'usermanager_tab', ''):
                    getattr(self.state, 'usermanager_tab', '')
                if str('').strip().lower() == 'manage_cards':
                    self.clear_manage_cards_search(reason = 'usermanager_menu')
                self._um_mobile_detail = ''
                self._um_mobile_menu_visible = False
                self._um_mobile_menu_visible = True
            elif target == 2:
                if not getattr(self.state, 'hotspot_tab', ''):
                    getattr(self.state, 'hotspot_tab', '')
                if str('').strip().lower() == 'manage_cards':
                    self.clear_manage_cards_search(reason = 'hotspot_menu')
                self._hotspot_mobile_detail = ''
                self._hotspot_mobile_menu_visible = True
        self.set_nav(target)

    
    def open_usermanager_menu(self = None):
        '''فتح صفحة بطاقات خدمات اليوزرمنجر في وضع الهاتف.'''
        self._mobile_ops_open = False
        self._um_mobile_detail = ''
        if self.is_compact_view(920):
            if not getattr(self.state, 'usermanager_tab', ''):
                getattr(self.state, 'usermanager_tab', '')
            if str('').strip().lower() == 'manage_cards':
                self.clear_manage_cards_search(reason = 'usermanager_menu')
            self._um_mobile_menu_visible = True
        self.set_nav(1)

    
    def open_hotspot_menu(self = None):
        '''فتح صفحة بطاقات خدمات الهوتسبوت في وضع الهاتف.'''
        self._mobile_ops_open = False
        self._hotspot_mobile_detail = ''
        if self.is_compact_view(920):
            if not getattr(self.state, 'hotspot_tab', ''):
                getattr(self.state, 'hotspot_tab', '')
            if str('').strip().lower() == 'manage_cards':
                self.clear_manage_cards_search(reason = 'hotspot_menu')
            self._hotspot_mobile_menu_visible = True
        self.set_nav(2)

    
    def open_usermanager_expired_maintenance(self = None):
        '''فتح واجهة صيانة حذف الكروت المنتهية بخطوات منفصلة.'''
        self._mobile_ops_open = False
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        if int(0) == 1:
            if not getattr(self.state, 'usermanager_tab', ''):
                getattr(self.state, 'usermanager_tab', '')
            if str('').strip().lower() == 'manage_cards':
                self.clear_manage_cards_search(reason = 'expired_maintenance')
        self._um_mobile_detail = 'expired_maintenance'
        if self.is_compact_view(920):
            self._um_mobile_menu_visible = False
        self.set_nav(1)

    
    def open_reports(self = None):
        '''الانتقال إلى شاشة التقارير/الحسابات.'''
        self._mobile_ops_open = False
        self.set_nav(5)

    
    def open_expenses_page(self = None):
        '''فتح دفتر المصروفات.'''
        self._mobile_ops_open = False
        self.set_nav(6)

    
    def open_profile_page(self = None):
        '''فتح صفحة الملف الشخصي المستقلة.'''
        self._remember_main_leaf_back_anchor()
        self._mobile_ops_open = False
        target = self.resolve_profile_nav_index()
        if self.state.nav_index == target:
            self.refresh_client_api_admin_contact(force = False)
            self.refresh_client_api_profile(force = False)
            return None
        self.set_nav(target)

    
    def open_profile_settings(self = None):
        '''Backward compatibility: فتح صفحة الملف الشخصي المستقلة.'''
        self.open_profile_page()

    
    def open_usermanager_tab(self = None, tab = None):
        '''فتح تبويب داخل نظام اليوزرمنجر مباشرة.'''
        if not tab:
            tab
        normalized = str('add_cards').strip().lower()
        if normalized == 'ip_bindings':
            self.open_mikrotik_ip_bindings()
            return None
        allowed = {
            'reports',
            'advanced',
            'add_cards',
            'manage_cards',
            'manage_plans',
            'device_reports'}
        if normalized not in allowed:
            normalized = 'add_cards'
        if not normalized == 'advanced' and ensure_business_feature_allowed_ui(self, 'cards.maintenance'):
            return None
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        if int(0) == 1:
            if not getattr(self.state, 'usermanager_tab', ''):
                getattr(self.state, 'usermanager_tab', '')
            if str('').strip().lower() == 'manage_cards' and normalized != 'manage_cards':
                self.clear_manage_cards_search(reason = 'usermanager_tab')
        self._mobile_ops_open = False
        changed = False
        if not getattr(self, '_um_mobile_detail', ''):
            getattr(self, '_um_mobile_detail', '')
        if str('').strip():
            self._um_mobile_detail = ''
            changed = True
        if self.state.usermanager_tab != normalized:
            self.state.usermanager_tab = normalized
            changed = True
        if self.is_compact_view(920) and bool(getattr(self, '_um_mobile_menu_visible', True)):
            self._um_mobile_menu_visible = False
            changed = True
        if self.state.nav_index != 1:
            self.set_nav(1)
            return None
        if changed:
            self._update_appbar_state_refs(update_controls = False)
            self.set_nav(self.state.nav_index)
            return None

    
    def open_mikrotik_ip_bindings(self = None):
        '''Open the existing Hotspot binding table from MikroTik management.'''
        if not self._ensure_global_free_navigation_access():
            return None
        resolve_mikrotik_management_view = resolve_mikrotik_management_view
        import mkcards.ui_flet.views.dashboard_sections.mikrotik_management
        self._leave_dashboard_netwatch_monitoring_page()
        resolve_mikrotik_management_view(self)
        self._mobile_ops_open = False
        self._dashboard_mobile_detail = 'winbox'
        self._dashboard_detail_loading = ''
        self._dashboard_detail_closing = ''
        self._dashboard_mikrotik_view = 'ip_bindings'
        self._dashboard_ip_bindings_page = None
        self._dashboard_ip_bindings_page_key = None
        self._bump_active_view_generation(reason = 'mikrotik_ip_bindings_open')
        self.set_nav(0)

    
    def open_hotspot_tab(self = None, tab = None):
        '''فتح تبويب داخل نظام الهوتسبوت مباشرة.'''
        allowed = {
            'pages',
            'actives',
            'reports',
            'add_cards',
            'accounting',
            'manage_cards',
            'manage_plans'}
        if not tab:
            tab
        normalized = str('add_cards').strip().lower()
        if normalized not in allowed:
            normalized = 'add_cards'
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        if int(0) == 2:
            if not getattr(self.state, 'hotspot_tab', ''):
                getattr(self.state, 'hotspot_tab', '')
            if str('').strip().lower() == 'manage_cards' and normalized != 'manage_cards':
                self.clear_manage_cards_search(reason = 'hotspot_tab')
        self._mobile_ops_open = False
        changed = False
        if not getattr(self, '_hotspot_mobile_detail', ''):
            getattr(self, '_hotspot_mobile_detail', '')
        if str('').strip():
            self._hotspot_mobile_detail = ''
            changed = True
        if self.state.hotspot_tab != normalized:
            self.state.hotspot_tab = normalized
            changed = True
        if self.is_compact_view(920) and bool(getattr(self, '_hotspot_mobile_menu_visible', True)):
            self._hotspot_mobile_menu_visible = False
            changed = True
        if self.state.nav_index != 2:
            self.set_nav(2)
            return None
        if changed:
            self.save_settings()
            self._update_appbar_state_refs(update_controls = False)
            self.set_nav(self.state.nav_index)
            return None

    
    def open_settings_tab(self = None, tab = None):
        '''فتح شاشة الإعدادات مباشرة على التبويب المطلوب.'''
        if not tab:
            tab
        normalized = str('settings').strip().lower()
        if normalized in frozenset({'plans', 'routers', 'subscriptions'}):
            normalized = 'settings'
        if normalized not in frozenset({'backups', 'feedback', 'settings'}):
            normalized = 'settings'
        self._remember_main_leaf_back_anchor()
        self._settings_tab_override_once = normalized
        changed = False
        if self.state.settings_tab != normalized:
            self.state.settings_tab = normalized
            changed = True
        if self._mobile_ops_open:
            self._mobile_ops_open = False
            changed = True
        if self.state.nav_index != self.resolve_settings_nav_index():
            self.set_nav(self.resolve_settings_nav_index())
            return None
        if changed:
            self.save_settings()
            self._update_appbar_state_refs(update_controls = False)
            self.set_nav(self.state.nav_index)
            return None

    
    def open_settings_routers(self = None):
        '''فتح شاشة الإعدادات على تبويب الإعدادات العام.'''
        self.open_settings_tab('settings')

    
    def open_settings_backups(self = None):
        '''فتح شاشة الإعدادات على تبويب النسخ الاحتياطية.'''
        self.open_settings_tab('backups')

    
    def open_settings_feedback(self = None):
        '''فتح شاشة الإعدادات على تبويب الملاحظات.'''
        self.open_settings_tab('feedback')

    
    def resolve_current_system_nav(self = None):
        '''تحديد النظام الأنسب حالياً للتنقل بين User Manager وHotspot.'''
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        nav_index = int(0)
        if nav_index in (1, 2):
            return nav_index
        selected_plan_id = None(self.state, 'selected_plan_id', None)
    # WARNING: Decompyle incomplete

    
    def open_current_system_manage_plans(self = None):
        '''فتح تبويب إدارة الباقات داخل النظام الجاري أو آخر نظام مستخدم.'''
        target_nav = self.resolve_current_system_nav()
        self.state.last_system_nav_index = target_nav
        if target_nav == 1:
            if not getattr(self.state, 'nav_index', 0):
                getattr(self.state, 'nav_index', 0)
            if int(0) == 1:
                if not getattr(self.state, 'usermanager_tab', ''):
                    getattr(self.state, 'usermanager_tab', '')
                if str('').strip().lower() == 'manage_cards':
                    self.clear_manage_cards_search(reason = 'usermanager_manage_plans')
            self.state.usermanager_tab = 'manage_plans'
        elif not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        if int(0) == 2:
            if not getattr(self.state, 'hotspot_tab', ''):
                getattr(self.state, 'hotspot_tab', '')
            if str('').strip().lower() == 'manage_cards':
                self.clear_manage_cards_search(reason = 'hotspot_manage_plans')
        self.state.hotspot_tab = 'manage_plans'
        self.set_nav(target_nav)

    
    def hover_glow(self = None):
        '''لون لمعة خفيفة موحّد عند مرور المؤشر على العناصر التفاعلية.'''
        seed = self.page.theme.color_scheme_seed if self.page.theme else None
        if not seed:
            seed
        return ft.Colors.with_opacity(0.08, ft.Colors.DEEP_PURPLE)

    
    def _detect_mobile_platform(self = None):
        platform = getattr(self.page, 'platform', None)
    # WARNING: Decompyle incomplete

    
    def is_mobile_platform(self = None):
        if self.is_android_platform():
            self._mobile_platform = True
            return True
        if self.is_native_mobile_runtime():
            self._mobile_platform = True
            return True
        detected = self._detect_mobile_platform()
        if detected:
            self._mobile_platform = True
            return True
        return bool(getattr(self, '_mobile_platform', False))

    
    def is_android_platform(self = None):
        if sys.platform == 'android':
            return True
        android_env_markers = [
            os.environ.get('ANDROID_STORAGE'),
            os.environ.get('ANDROID_ROOT'),
            os.environ.get('ANDROID_DATA')]
        if (lambda .0: pass# WARNING: Decompyle incomplete
)(android_env_markers()):
            return True
        platform = getattr(self.page, 'platform', None)
        candidates = [
            getattr(platform, 'value', None),
            getattr(platform, 'name', None),
            platform]
        for raw in candidates:
            if not raw:
                raw
            text = str('').strip().lower()
            if not text in frozenset({'android', 'pageplatform.android'}):
                continue
            candidates
            return True
        return False

    
    def _prepare_android_views_for_rebuild(self = None):
        if not self.is_android_platform():
            return None
        if not getattr(self.page, 'views', None):
            getattr(self.page, 'views', None)
        existing_views = list([])
        if existing_views:
            active_view = existing_views[-1]
            active_view.route = self._display_route_for_current_state()
        elif not getattr(self.page, 'controls', None):
            getattr(self.page, 'controls', None)
        active_view = ft.View(route = self._display_route_for_current_state(), controls = list([]), appbar = self.page.appbar, navigation_bar = self.page.navigation_bar, bgcolor = self.page.bgcolor, padding = 0, spacing = 0)
        self._configure_android_active_view_back_guard(active_view)
        self.page.views = [
            active_view]

    
    def _build_mobile_home_overlay_controls(self = None, *, inline):
        pass
    # WARNING: Decompyle incomplete

    
    def _route_for_current_state(self = None):
        if not getattr(self.state, 'screen', ''):
            getattr(self.state, 'screen', '')
        screen = str('').strip().lower()
        if screen == 'splash':
            return '/splash'
        if screen == 'runtime_security':
            return '/runtime-security'
        if screen == 'login':
            if not getattr(self, '_login_detail', ''):
                getattr(self, '_login_detail', '')
            if str('').strip().lower() == 'urgent_cards':
                return '/login/urgent-cards'
            if not getattr(self.state, 'login_tab', 'credentials'):
                getattr(self.state, 'login_tab', 'credentials')
            login_tab = str('credentials').strip().lower()
            if login_tab not in frozenset({'saved', 'credentials'}):
                login_tab = 'credentials'
            if not login_tab == 'saved' and bool(getattr(self.state, 'login_load_sessions', False)):
                login_tab = 'credentials'
            return f'''/login/{login_tab}'''
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        nav_index = None(0)
        settings_idx = self.resolve_settings_nav_index()
        profile_idx = self.resolve_profile_nav_index()
        if nav_index == 0:
            if not getattr(self, '_dashboard_mobile_detail', ''):
                getattr(self, '_dashboard_mobile_detail', '')
            dashboard_detail = str('').strip().lower()
            if dashboard_detail in frozenset({'cloud', 'winbox', 'about_app', 'neighbors', 'router_info', 'support_help', 'purchase_copy', 'recent_activity'}):
                if dashboard_detail == 'winbox':
                    resolve_mikrotik_management_view = resolve_mikrotik_management_view
                    import mkcards.ui_flet.views.dashboard_sections.mikrotik_management
                    if resolve_mikrotik_management_view(self) == 'ip_bindings':
                        return '/main/dashboard/winbox/ip_bindings'
                return f'''/main/dashboard/{dashboard_detail}'''
        if nav_index == 1:
            if not getattr(self, '_um_mobile_detail', ''):
                getattr(self, '_um_mobile_detail', '')
            usermanager_detail = str('').strip().lower()
            if usermanager_detail == 'urgent_cards':
                return '/main/usermanager/urgent-cards'
            if usermanager_detail == 'expired_maintenance':
                return '/main/usermanager/expired-maintenance'
            if self.is_compact_view(920) and bool(getattr(self, '_um_mobile_menu_visible', False)):
                return '/main/usermanager/menu'
            if not getattr(self.state, 'usermanager_tab', 'add_cards'):
                getattr(self.state, 'usermanager_tab', 'add_cards')
            tab = str('add_cards').strip().lower()
            if tab not in frozenset({'reports', 'advanced', 'add_cards', 'manage_cards', 'manage_plans', 'device_reports'}):
                tab = 'add_cards'
            return f'''/main/usermanager/{tab}'''
        if None == 2:
            if not getattr(self, '_hotspot_mobile_detail', ''):
                getattr(self, '_hotspot_mobile_detail', '')
            hotspot_detail = str('').strip().lower()
            if hotspot_detail == 'urgent_cards':
                return '/main/hotspot/urgent-cards'
            if self.is_compact_view(920) and bool(getattr(self, '_hotspot_mobile_menu_visible', True)):
                return '/main/hotspot/menu'
            if not getattr(self.state, 'hotspot_tab', 'add_cards'):
                getattr(self.state, 'hotspot_tab', 'add_cards')
            tab = str('add_cards').strip().lower()
            if tab not in frozenset({'pages', 'actives', 'reports', 'add_cards', 'accounting', 'manage_cards', 'manage_plans'}):
                tab = 'add_cards'
            return f'''/main/hotspot/{tab}'''
        if None == 3:
            return '/main/actives'
        if nav_index == 4:
            return '/main/designs'
        if nav_index == 5:
            return '/main/accounting'
        if nav_index == 6:
            return '/main/expenses'
        if nav_index == profile_idx:
            return '/main/profile'
        if nav_index == settings_idx:
            if not getattr(self.state, 'settings_tab', 'settings'):
                getattr(self.state, 'settings_tab', 'settings')
            settings_tab = str('settings').strip().lower()
            if settings_tab in frozenset({'plans', 'routers', 'subscriptions'}):
                settings_tab = 'settings'
            if settings_tab not in frozenset({'backups', 'feedback', 'settings'}):
                settings_tab = 'settings'
            return f'''/main/settings/{settings_tab}'''

    
    def _connectivity_notice_hidden_for_current_view(self = None):
        '''Hide the network-change toast only on card add/manage surfaces.'''
        if not self._route_for_current_state():
            self._route_for_current_state()
        route = str('').split('?', 1)[0].rstrip('/')
        return route in frozenset({'/main/hotspot/add_cards', '/main/hotspot/manage_cards', '/main/usermanager/add_cards', '/main/usermanager/manage_cards'})

    
    def _active_view_signature(self = None):
        '''Stable identity for the currently mounted UI surface.'''
        if not getattr(self.state, 'screen', ''):
            getattr(self.state, 'screen', '')
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        if not getattr(self.state, 'usermanager_tab', ''):
            getattr(self.state, 'usermanager_tab', '')
        if not getattr(self.state, 'hotspot_tab', ''):
            getattr(self.state, 'hotspot_tab', '')
        if not getattr(self.state, 'settings_tab', ''):
            getattr(self.state, 'settings_tab', '')
        if not getattr(self, '_dashboard_mobile_detail', ''):
            getattr(self, '_dashboard_mobile_detail', '')
        if not getattr(self, '_um_mobile_detail', ''):
            getattr(self, '_um_mobile_detail', '')
        if not getattr(self, '_hotspot_mobile_detail', ''):
            getattr(self, '_hotspot_mobile_detail', '')
        if not getattr(self, '_login_detail', ''):
            getattr(self, '_login_detail', '')
        if not getattr(self.state, 'theme', ''):
            getattr(self.state, 'theme', '')
        if not getattr(self.state, 'lang', ''):
            getattr(self.state, 'lang', '')
        return (str('').strip().lower(), int(0), str('').strip().lower(), str('').strip().lower(), str('').strip().lower(), str('').strip().lower(), str('').strip().lower(), str('').strip().lower(), str('').strip().lower(), bool(getattr(self, '_um_mobile_menu_visible', False)) if self.is_compact_view(920) else False, getattr(self.state, 'selected_router_id', None), str(''), str(''))

    
    def _bump_active_view_generation(self = None, *, reason):
        if not getattr(self, '_active_view_generation', 0):
            getattr(self, '_active_view_generation', 0)
        self._active_view_generation = int(0) + 1
        logging.getLogger('mkcards').debug('active_view_generation bump=%s reason=%s signature=%s', self._active_view_generation, reason, self._active_view_signature())
        return self._active_view_generation

    
    def capture_active_view_guard(self = None):
        if not getattr(self, '_active_view_generation', 0):
            getattr(self, '_active_view_generation', 0)
        return (int(0), self._active_view_signature())

    
    def is_active_view_guard_current(self = None, guard = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _display_route_for_current_state(self = None):
        route = self._route_for_current_state()
        if not getattr(self, '_android_route_token', 0):
            getattr(self, '_android_route_token', 0)
        token = int(0)
        if self.is_android_platform() and token > 0:
            separator = '&' if '?' in route else '?'
            return f'''{route}{separator}_v={token}'''

    _normalize_navigation_history_route = (lambda route = None: if not route:
routeif not str('').strip():
str('').strip()parsed = urllib.parse.urlparse('/')if not parsed.path:
parsed.pathif not str('/').strip():
str('/').strip()path = '/'if path.startswith('/__guard__/'):
''if path == '/main/usermanager/menu':
''path)()
    _compact_menu_navigation_routes = (lambda : frozenset({
'/main/usermanager/menu',
'/main/hotspot/menu'}))()
    
    def _filter_navigation_history_for_current_layout(self = None, history = None):
        if self.is_compact_view(920):
            return history
        compact_menu_routes = None._compact_menu_navigation_routes()
    # WARNING: Decompyle incomplete

    
    def _current_navigation_history(self = None):
        if not getattr(self, '_nav_route_history', []):
            getattr(self, '_nav_route_history', [])
        raw_history = list([])
        normalized = []
        for route in raw_history:
            normalized_route = self._normalize_navigation_history_route(route)
            if not normalized_route:
                continue
            normalized.append(normalized_route)
        return self._filter_navigation_history_for_current_layout(normalized)

    
    def _sync_navigation_history_with_current_route(self = None):
        current_route = self._normalize_navigation_history_route(self._route_for_current_state())
        if not current_route:
            return None
    # WARNING: Decompyle incomplete

    
    def _route_history_back_target(self = None, current_route = None):
        if not current_route:
            current_route
        normalized_current = self._normalize_navigation_history_route(self._route_for_current_state())
        if not normalized_current:
            return None
        history = self._filter_navigation_history_for_current_layout(self._current_navigation_history())
    # WARNING: Decompyle incomplete

    
    def _android_main_route_history_stack(self = None, *, current_base_route, current_display_route):
        normalized_current = self._normalize_navigation_history_route(current_base_route)
        if not normalized_current.startswith('/main/'):
            return None
    # WARNING: Decompyle incomplete

    _android_guard_route = (lambda name = None: if not name:
nameif not re.sub('[^a-z0-9_/.-]+', '_', str('root').strip().lower()):
re.sub('[^a-z0-9_/.-]+', '_', str('root').strip().lower())token = 'root'f'''/__guard__/{token}''')()
    
    def _route_stack_for_current_state(self = None):
        current_base_route = self._route_for_current_state()
        current_route = self._display_route_for_current_state()
        if self.is_android_platform():
            return [
                current_route]
        if None.startswith('/login/'):
            return [
                self._android_guard_route('login'),
                current_route]
        if not None.startswith('/main/'):
            if not current_base_route.strip('/'):
                current_base_route.strip('/')
            return [
                self._android_guard_route('root'),
                current_route]
        history_stack = None
        if not self.is_android_platform():
            history_stack = self._android_main_route_history_stack(current_base_route = current_base_route, current_display_route = current_route)
    # WARNING: Decompyle incomplete

    
    def _fallback_back_route(self = None):
        if not getattr(self.state, 'screen', ''):
            getattr(self.state, 'screen', '')
        screen = str('').strip().lower()
        if screen == 'main':
            return '/main/home'
        if screen == 'runtime_security':
            return '/runtime-security'
        if screen == 'login':
            return '/login/credentials'
        return '/splash'

    
    def _begin_sync_back_navigation_lock(self = None):
        if not getattr(self, '_sync_back_navigation_lock_depth', 0):
            getattr(self, '_sync_back_navigation_lock_depth', 0)
        self._sync_back_navigation_lock_depth = max(0, int(0)) + 1

    
    def _end_sync_back_navigation_lock(self = None):
        if not getattr(self, '_sync_back_navigation_lock_depth', 0):
            getattr(self, '_sync_back_navigation_lock_depth', 0)
        self._sync_back_navigation_lock_depth = max(0, int(0) - 1)

    
    def _is_sync_back_navigation_locked(self = None):
        if not getattr(self, '_sync_back_navigation_lock_depth', 0):
            getattr(self, '_sync_back_navigation_lock_depth', 0)
        return int(0) > 0

    
    def _notify_sync_back_navigation_blocked(self = None):
        now = time.monotonic()
        if not getattr(self, '_last_sync_back_navigation_notice_ts', 0):
            getattr(self, '_last_sync_back_navigation_notice_ts', 0)
        last = float(0)
        if now - last < 1:
            return None
        self._last_sync_back_navigation_notice_ts = now
        self.show_snack(self.t('msg_sync_back_blocked'))

    
    def _restore_current_android_route_stack(self = None):
        if not self.is_android_platform():
            return None
        if not getattr(self, '_android_route_stack_restore_depth', 0):
            getattr(self, '_android_route_stack_restore_depth', 0)
        if int(0) > 0:
            return None
        if not getattr(self, '_android_route_stack_restore_depth', 0):
            getattr(self, '_android_route_stack_restore_depth', 0)
        self._android_route_stack_restore_depth = max(0, int(0)) + 1
        self._android_synced_route = ''
        
        try:
            if self._sync_android_views_in_place():
                suppress(Exception)
                self.page.update()
                
                try:
                    None(None, None)
                    if not getattr(self, '_android_route_stack_restore_depth', 0):
                        getattr(self, '_android_route_stack_restore_depth', 0)
                    self._android_route_stack_restore_depth = max(0, int(0) - 1)
                    return None
                    
                    try:
                        self._finalize_android_views()
                        suppress(Exception)
                        self.page.update()
                        
                        try:
                            None(None, None)
                            if not getattr(self, '_android_route_stack_restore_depth', 0):
                                getattr(self, '_android_route_stack_restore_depth', 0)
                            self._android_route_stack_restore_depth = max(0, int(0) - 1)
                            return None
                            with None:
                                if not None:
                                    pass
                            
                            try:
                                continue
                                with None:
                                    if not None:
                                        pass
                                
                                try:
                                    continue
                                except Exception:
                                    ex = None
                                    self.log_exception(ex, context = 'android_restore_route_stack')
                                    self.rebuild()
                                    
                                    try:
                                        ex = None
                                        del ex
                                    ex = None
                                    del ex
                                    try:
                                        if not getattr(self, '_android_route_stack_restore_depth', 0):
                                            getattr(self, '_android_route_stack_restore_depth', 0)
                                        self._android_route_stack_restore_depth = max(0, int(0) - 1)
                                        return None
                                    except:
                                        if not getattr(self, '_android_route_stack_restore_depth', 0):
                                            getattr(self, '_android_route_stack_restore_depth', 0)
                                        self._android_route_stack_restore_depth = max(0, int(0) - 1)








    
    def _handle_compact_system_back_navigation(self = None):
        if not self.is_compact_view(920):
            return False
        if not getattr(self.state, 'screen', ''):
            getattr(self.state, 'screen', '')
        if str('').strip().lower() != 'main':
            return False
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        nav_index = int(0)
        if nav_index == 1:
            if not getattr(self, '_um_mobile_detail', ''):
                getattr(self, '_um_mobile_detail', '')
            if str('').strip():
                self._um_mobile_detail = ''
                self._um_mobile_menu_visible = True
                self.save_settings()
                self.set_nav(self.state.nav_index)
                return True
            if bool(getattr(self, '_um_mobile_menu_visible', True)):
                self._um_mobile_menu_visible = False
                self.open_home()
                return True
            if not getattr(self.state, 'usermanager_tab', ''):
                getattr(self.state, 'usermanager_tab', '')
            if str('').strip().lower() == 'manage_cards':
                self.clear_manage_cards_search(reason = 'usermanager_back_to_menu')
            self._um_mobile_menu_visible = True
            self.save_settings()
            self.set_nav(self.state.nav_index)
            return True
        if nav_index == 2:
            if not getattr(self, '_hotspot_mobile_detail', ''):
                getattr(self, '_hotspot_mobile_detail', '')
            if str('').strip():
                self._hotspot_mobile_detail = ''
                self._hotspot_mobile_menu_visible = True
                self.save_settings()
                self.set_nav(self.state.nav_index)
                return True
            if bool(getattr(self, '_hotspot_mobile_menu_visible', True)):
                self.open_home()
                return True
            if not getattr(self.state, 'hotspot_tab', ''):
                getattr(self.state, 'hotspot_tab', '')
            if str('').strip().lower() == 'manage_cards':
                self.clear_manage_cards_search(reason = 'hotspot_back_to_menu')
            self._hotspot_mobile_menu_visible = True
            self.save_settings()
            self.set_nav(self.state.nav_index)
            return True
        settings_idx = self.resolve_settings_nav_index()
        profile_idx = self.resolve_profile_nav_index()
        if nav_index in (3, 4, 5, 6, settings_idx, profile_idx):
            self.open_home()
            return True
        return False

    
    def _render_current_main_content_once(self = None, *, reason):
        if not self._ensure_global_free_navigation_access():
            return None
        if not getattr(self.state, 'screen', ''):
            getattr(self.state, 'screen', '')
        if str('').strip().lower() != 'main':
            self.rebuild()
            return None
        if not self._main_root_is_mounted():
            self.rebuild()
            return None
    # WARNING: Decompyle incomplete

    
    def _return_card_designs_to_add_cards_directly(self = None, *, reason, source):
        '''الرجوع من التصاميم إلى إضافة كروت دون المرور بمكدس مسارات الهاتف.'''
        if not self._ensure_global_free_navigation_access():
            return None
        if not source:
            source
        normalized_source = str('').strip().lower()
        return_to_hotspot = normalized_source == 'hotspot_add_cards'
        target_nav_index = 2 if return_to_hotspot else 1
        target_route = '/main/hotspot/add_cards' if return_to_hotspot else '/main/usermanager/add_cards'
        self._finish_main_navigation_transition(update_overlay = False)
        self.state.screen = 'main'
        self.state.nav_index = target_nav_index
        self.state.last_system_nav_index = target_nav_index
        if return_to_hotspot:
            self.state.hotspot_tab = 'add_cards'
            self._hotspot_mobile_menu_visible = False
        else:
            self.state.usermanager_tab = 'add_cards'
            self._um_mobile_detail = ''
            self._um_mobile_menu_visible = False
    # WARNING: Decompyle incomplete

    
    def _handle_back_navigation(self = None, popped_route = None, *, from_appbar):
        pass
    # WARNING: Decompyle incomplete

    
    def _is_stale_android_route_event(self = None, raw_route = None):
        '''منع أحداث route قديمة من إعادة الحالة للخلف بعد تنقل Android سريع.'''
        if not self.is_android_platform():
            return False
        if not raw_route:
            raw_route
        if not str('').strip():
            str('').strip()
        route = '/'
        if route.startswith('/__guard__/'):
            return False
        parsed = urllib.parse.urlparse(route)
        if not parsed.path:
            parsed.path
        if not str('/').strip():
            str('/').strip()
        path = '/'
        current_path = self._route_for_current_state()
        if not getattr(self, '_android_route_token', 0):
            getattr(self, '_android_route_token', 0)
        current_token = int(0)
        if not parsed.query:
            parsed.query
        query = urllib.parse.parse_qs(str(''), keep_blank_values = True)
        if not query.get('_v'):
            query.get('_v')
        token_value = [
            None][0]
        route_token = None
    # WARNING: Decompyle incomplete

    
    def _restore_current_android_route_stack_throttled(self = None):
        now = time.monotonic()
        if not getattr(self, '_android_last_stale_route_restore_ts', 0):
            getattr(self, '_android_last_stale_route_restore_ts', 0)
        last = float(0)
        if now - last < 0.45:
            return None
        self._android_last_stale_route_restore_ts = now
        self._restore_current_android_route_stack()

    
    def _apply_route_state(self = None, raw_route = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _configure_android_view_pop_handler(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _configure_android_active_view_back_guard(self = None, view = None):
        '''Route Android back through the controller, then cancel the native pop.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _finalize_android_views(self = None, *, active_view_source):
        if not self.is_android_platform():
            return None
        if not getattr(self, '_android_views_finalize_depth', 0):
            getattr(self, '_android_views_finalize_depth', 0)
        if int(0) > 0:
            return None
        if not getattr(self, '_android_views_finalize_depth', 0):
            getattr(self, '_android_views_finalize_depth', 0)
        self._android_views_finalize_depth = max(0, int(0)) + 1
    # WARNING: Decompyle incomplete

    
    def request_background_rebuild(self = None, *, delay_s):
        '''دمج rebuilds القادمة من loaders الخلفية لتقليل الضغط على الواجهة.'''
        pass
    # WARNING: Decompyle incomplete

    
    def request_mobile_data_loaded_rebuild(self = None, *, nav_index, delay_s):
        '''تحديث الصفحة النشطة بعد اكتمال بيانات صفحات التحميل على الهاتف.

        على Android نبدّل محتوى Main فقط حتى لا تعاد تهيئة AppBar وroute stack.
        يبقى الـ rebuild الكامل fallback عندما لا يكون الغلاف الحالي مركباً.
        '''
        pass
    # WARNING: Decompyle incomplete

    _normalize_path_text = (lambda raw = None: if not raw:
rawtext = str('').strip()if not text:
''if text.startswith('file://'):
parsed = urllib.parse.urlparse(text)if not parsed.path:
parsed.pathtext = urllib.parse.unquote('')text = text.replace('\\', '/')text = re.sub('/{2,}', '/', text)drive_match = re.match('^/([A-Za-z]:/.*)$', text)if drive_match:
text = drive_match.group(1)text.strip())()
    
    def normalized_path_text(self = None, raw = None):
        return self._normalize_path_text(raw)

    
    def _looks_like_mobile_device_path(self = None, raw = None):
        if not raw:
            raw
        raw_text = str('').strip().lower()
        text = self._normalize_path_text(raw).lower()
        if not raw_text.startswith('content://'):
            raw_text.startswith('content://')
            if not text.startswith('/storage/'):
                text.startswith('/storage/')
                if not text.startswith('/sdcard/'):
                    text.startswith('/sdcard/')
        return text.startswith('/data/')

    
    def _safe_path(self = None, raw = None):
        text = self._normalize_path_text(raw)
        
        try:
            if os.sep == '\\':
                WindowsPath = WindowsPath
                import pathlib
                return WindowsPath(text)
            PosixPath = PosixPath
            import pathlib
            return PosixPath(text)
        except Exception:
            PurePosixPath = PurePosixPath
            import pathlib
            return 


    
    def normalize_path(self = None, raw = None):
        text = self._normalize_path_text(raw)
        if not text:
            return None
        if text.lower().startswith('content://'):
            return None
        return self._safe_path(text)

    
    def preferred_mobile_output_dir(self = None):
        '''مجلد حفظ مسموح على الهاتف.

        على Android الحديث لا يمكن الكتابة مباشرة تحت /storage/emulated/0 بدون
        Storage Access Framework. لذلك نحفظ داخل مساحة التطبيق ثم نفتح/نشارك
        الملف عبر FileProvider.
        '''
        if not self.normalize_path(self.config.output_dir):
            self.normalize_path(self.config.output_dir)
        configured = self._safe_path(self.config.output_dir)
        if not self.is_mobile_platform():
            return configured
    # WARNING: Decompyle incomplete

    
    def resolve_mobile_output_dir(self = None, raw = None):
        '''تطبيع مسار الحفظ على الهاتف إلى مسار قابل للكتابة.'''
        resolved = self.normalize_path(raw)
        if not self.is_mobile_platform():
            if not resolved:
                resolved
                if not self.normalize_path(self.config.output_dir):
                    self.normalize_path(self.config.output_dir)
            return Path(self.config.output_dir)
    # WARNING: Decompyle incomplete

    
    def is_native_mobile_runtime(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def is_remote_mobile_frontend(self = None):
        if self.is_mobile_platform():
            self.is_mobile_platform()
        return not self.is_native_mobile_runtime()

    _coerce_px = (lambda raw = None: try:
max(0, int(float(raw)))except Exception:
0)()
    
    def viewport_width(self = None):
        '''إرجاع عرض الشاشة الحالي بوحدة px إن كان متوفراً.'''
        if not getattr(self.page, 'window_width', None):
            getattr(self.page, 'window_width', None)
        raw = getattr(self.page, 'width', None)
        width = self._coerce_px(raw)
        if width > 0:
            self._last_viewport_width = width
            return width
        if None._last_viewport_width > 0:
            return self._last_viewport_width
        if None.is_mobile_platform():
            return 390

    
    def viewport_height(self = None):
        '''إرجاع ارتفاع الشاشة الحالي بوحدة px إن كان متوفراً.'''
        if not getattr(self.page, 'window_height', None):
            getattr(self.page, 'window_height', None)
        raw = getattr(self.page, 'height', None)
        height = self._coerce_px(raw)
        if height > 0:
            self._last_viewport_height = height
            return height
        if None._last_viewport_height > 0:
            return self._last_viewport_height
        if None.is_mobile_platform():
            return 844

    
    def is_compact_view(self = None, breakpoint = None):
        '''هل الشاشة الحالية أصغر من breakpoint؟'''
        width = self.viewport_width()
        return width < int(breakpoint)

    
    def matches_media_query(self = None, *, min_width, max_width, desktop_only):
        '''مطابقة بسيطة لـ media query اعتماداً على عرض النافذة الحالية.'''
        if desktop_only and self.is_mobile_platform():
            return False
        width = self.viewport_width()
        if not min_width:
            min_width
        if width < int(0):
            return False
    # WARNING: Decompyle incomplete

    
    def is_large_desktop_view(self = None, breakpoint = None):
        '''حارس موحد لتحسينات الديسكتوب الكبيرة فقط.'''
        return self.matches_media_query(min_width = breakpoint, desktop_only = True)

    
    def responsive_bucket(self = None):
        '''تصنيف بسيط لحجم الشاشة لتجنب rebuild غير الضروري أثناء تغيير الحجم.'''
        width = self.viewport_width()
        height = self.viewport_height()
        if width < 480:
            if height > 0 and width > height:
                return 'phone_landscape'
            return 'phone'
        if width < 960:
            if height > 0 and width > height:
                return 'compact_landscape'
            return 'compact'
        if self.is_large_desktop_view(1540):
            return 'desktop_xlarge'
        if self.is_large_desktop_view(1280):
            return 'desktop_large'
        return 'desktop'

    
    def laptop_layout_tier(self = None):
        '''تصنيف أدق لشاشات اللابتوب الشائعة لتحسين التوزيع داخل كل bucket.'''
        if self.is_mobile_platform():
            return 'mobile'
        width = self.viewport_width()
        height = self.viewport_height()
        if width < 960:
            return 'compact'
        if width <= 1400 or height <= 800:
            return 'laptop_13'
        if width <= 1680 or height <= 930:
            return 'laptop_15'
        return 'laptop_17'

    
    def adaptive_spacing(self = None, *, compact, base, large, xlarge):
        '''Spacing token يتدرج بين 13 و15.6 و17 بوصة دون الاعتماد على حجم ثابت واحد.'''
        tier = self.laptop_layout_tier()
        if tier in frozenset({'mobile', 'compact', 'laptop_13'}):
            return int(compact)
        if None == 'laptop_15':
            return int(base)
    # WARNING: Decompyle incomplete

    
    def adaptive_page_margin(self = None):
        '''هامش خارجي متوازن يحافظ على كثافة 1366 ويعطي 1920 مساحة تنفس.'''
        tier = self.laptop_layout_tier()
        if tier in frozenset({'mobile', 'compact'}):
            return 0
        if tier == 'laptop_13':
            return 10
        if tier == 'laptop_15':
            return 16
        return 24

    
    def adaptive_table_width(self = None, *, compact_min, base_min, large_min, max_width, margin):
        '''عرض جدول متدرج يمنع تضخم الجداول على 13 بوصة ويحافظ على قراءة الأعمدة المهمة.'''
        tier = self.laptop_layout_tier()
        if tier in frozenset({'mobile', 'compact', 'laptop_13'}):
            min_width = int(compact_min)
        elif tier == 'laptop_15':
            min_width = int(base_min)
        else:
            min_width = int(large_min)
    # WARNING: Decompyle incomplete

    
    def bounded_width(self = None, max_width = None, *, horizontal_margin):
        '''عرض أقصى لا يتجاوز مساحة الشاشة المتاحة.'''
        width = self.viewport_width()
        if width <= 0:
            return int(max_width)
        available = None(1, width - int(horizontal_margin))
        return min(int(max_width), available)

    
    def apply_dark_label_styles(self = None, root = None):
        '''توحيد ألوان النصوص والليبلات حسب السمة الحالية لتفادي نص غير مرئي.'''
        pass
    # WARNING: Decompyle incomplete


__all__ = [
    'NavigationControllerMixin']
