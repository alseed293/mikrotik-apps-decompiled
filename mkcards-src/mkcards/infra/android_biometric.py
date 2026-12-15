# Source Generated with Decompyle++
# File: android_biometric.pyc (Python 3.12)

'''Customer-account entry flow kept separate from legacy router authentication.'''
from __future__ import annotations
import asyncio
import hashlib
import math
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Any, Callable
import flet as ft
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.application.customer_auth import CustomerAuthCoordinator, CustomerAuthSession
from mkcards.infra.android_biometric import AndroidCustomerBiometricAdapter
from mkcards.infra.client_api_access import ClientApiSession
from mkcards.infra.customer_hardware_binding import CustomerHardwareBindingProvider
from mkcards.infra.platform_device import resolve_customer_hardware_metadata
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_CUSTOMER_INPUT_HISTORY_SETTING_KEY = 'customer_auth_input_history_v1'
_CUSTOMER_MULTI_ENTRY_PREFERRED_SETTING_KEY = 'customer_multi_entry_preferred_v1'
_CUSTOMER_INPUT_HISTORY_LIMIT = 6
_CUSTOMER_INPUT_HISTORY_MAX_LENGTHS = {
    'customer_login': 255,
    'customer_full_name': 255,
    'customer_email': 255,
    'customer_phone': 32,
    'customer_country': 128,
    'customer_city': 128,
    'customer_business_name': 255 }

class CustomerAuthControllerMixin:
    
    def _initialize_customer_auth(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _restore_customer_entry_preference(self = None):
        if self.settings.get(_CUSTOMER_MULTI_ENTRY_PREFERRED_SETTING_KEY) is True:
            self.state.customer_access_mode = 'multi'
            self.state.customer_entry_stage = 'customer'
            self.state.customer_auth_tab = 'login'
            self._restore_customer_biometric_login_identifier()
            self._customer_biometric_auto_prompt_pending = True
            return True
        return False

    _normalize_customer_input_history_value = (lambda value = None, *, max_length: if not value:
valuetext = str('').strip()if text or len(text) > int(max_length):
''if (lambda .0: pass# WARNING: Decompyle incomplete
)(text()):
            return ''
        return text
)()
    
    def customer_input_suggestions(self = None, attribute = None):
        '''Return recent non-password values stored only in local app settings.'''
        if not attribute:
            attribute
        max_length = _CUSTOMER_INPUT_HISTORY_MAX_LENGTHS.get(str(''))
    # WARNING: Decompyle incomplete

    
    def remember_customer_input_value(self = None, attribute = None, value = None):
        '''Remember a bounded non-password field value without touching secrets.'''
        pass
    # WARNING: Decompyle incomplete

    
    def remember_customer_auth_inputs(self = None, *attributes):
        for attribute in attributes:
            self.remember_customer_input_value(attribute, getattr(self.state, attribute, ''))

    
    def customer_auth_entry_enabled(self = None):
        if getattr(self.config, 'customer_auth_v2_enabled', False):
            getattr(self.config, 'customer_auth_v2_enabled', False)
        return bool(self.is_client_api_enabled())

    
    def select_customer_access_mode(self = None, mode = None):
        if not mode:
            mode
        normalized = str('').strip().lower()
        if normalized not in frozenset({'multi', 'single'}):
            raise ValueError('customer_access_mode_invalid')
        self.invalidate_login_attempts()
        self._invalidate_customer_biometric_auto_prompt()
        self.state.customer_access_mode = normalized
        self.state.customer_entry_stage = 'router' if normalized == 'single' else 'customer'
        self.state.customer_auth_tab = 'login'
        if normalized == 'multi':
            self._restore_customer_biometric_login_identifier()
        self.rebuild()
        if normalized == 'multi':
            self._schedule_customer_biometric_auto_login()
            return None

    
    def show_customer_mode_selection(self = None):
        self.invalidate_login_attempts()
        self._invalidate_customer_biometric_auto_prompt()
        self.state.customer_entry_stage = 'mode'
        self.state.customer_access_mode = ''
        self.state.customer_password = ''
        self.rebuild()

    
    def show_customer_auth(self = None, tab = None):
        self.invalidate_login_attempts()
        self._invalidate_customer_biometric_auto_prompt()
        self.state.customer_access_mode = 'multi'
        self.state.customer_entry_stage = 'customer'
        self.state.customer_auth_tab = 'login'
        self._restore_customer_biometric_login_identifier()
        self.rebuild()
        self._schedule_customer_biometric_auto_login()

    
    def open_customer_device_replacement_request(self = None):
        '''Keep obsolete callers on login; device enrollment is automatic/admin-only.'''
        self.show_customer_auth('login')

    
    def _invalidate_customer_biometric_auto_prompt(self = None):
        generation = int(getattr(self, '_customer_biometric_auto_prompt_generation', 0))
        self._customer_biometric_auto_prompt_generation = generation + 1

    
    def _restore_customer_biometric_login_identifier(self = None):
        if not getattr(self.state, 'customer_login', ''):
            getattr(self.state, 'customer_login', '')
        if str('').strip():
            return str(self.state.customer_login).strip()
        login = None._customer_biometric.enrolled_login_identifier()
        if login:
            self.state.customer_login = login
        return login

    _customer_biometric_error_was_cancelled = (lambda error = None: pass# WARNING: Decompyle incomplete
)()
    
    def set_customer_biometric_feedback_callback(self = None, callback = None):
        self._customer_biometric_feedback_callback = callback
        if callable(callback):
            if bool(getattr(self, '_customer_biometric_auto_prompt_pending', False)):
                if self._schedule_customer_biometric_auto_login():
                    self._customer_biometric_auto_prompt_pending = False
                    return None
                return None
            return None

    
    def _publish_customer_biometric_feedback(self = None, stage = None, error = None):
        callback = getattr(self, '_customer_biometric_feedback_callback', None)
        if not callable(callback):
            return None
        
        try:
            if not stage:
                stage
            callback(str(''), error)
            return None
        except Exception:
            return None


    
    def _schedule_customer_biometric_auto_login(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def present_customer_auth_access_issue_v2(self = None, error = None):
        '''Explain certificate dates, installation recovery, or access restrictions.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def register_customer_account_v2(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def login_customer_account_v2(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _activate_customer_auth_session(self = None, session = None):
        report = getattr(self, '_security_guard_report', None)
    # WARNING: Decompyle incomplete

    
    def _customer_auth_expiry_warning(self = None, session = None, *, now):
        '''Return the paid multi-router warning during the last 30 days.'''
        pass
    # WARNING: Decompyle incomplete

    
    def customer_biometric_login_available(self = None):
        if self.customer_auth_entry_enabled():
            self.customer_auth_entry_enabled()
            if self.is_android_platform():
                self.is_android_platform()
        return bool(self._customer_biometric.can_login())

    
    def customer_biometric_enrollment_available(self = None):
        if self.is_android_platform():
            self.is_android_platform()
        return bool(self._customer_biometric.is_available())

    
    def customer_biometric_is_enrolled(self = None):
        return self._customer_biometric.enrolled_key_id() is not None

    
    async def login_customer_with_biometric_v2(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def enable_customer_biometric_v2(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def active_customer_auth_session(self = None):
        return getattr(self, '_customer_auth_session', None)

    
    def uses_customer_multi_router_access(self = None):
        session = self.active_customer_auth_session()
        if self.customer_auth_entry_enabled():
            self.customer_auth_entry_enabled()
            if self.state.customer_access_mode == 'multi':
                self.state.customer_access_mode == 'multi'
                if session is not None:
                    session is not None
        return bool(session.account_mode == 'multi')

    
    def authorize_router_identifier_for_customer_v2(self = None, *, raw_identifier, router_name):
        '''Authorize a known router identity through the active parent account.'''
        session = self.active_customer_auth_session()
    # WARNING: Decompyle incomplete

    
    def authorize_router_for_customer_v2(self = None, *, router, overview):
        raw_identifier = self._resolve_client_api_identifier(overview)
        if not raw_identifier:
            raise ValueError('customer_router_identifier_required')
        return self.authorize_router_identifier_for_customer_v2(raw_identifier = raw_identifier, router_name = self._resolve_client_api_device_name(router = router, overview = overview))

    
    def _local_customer_router_candidates(self = None):
        candidates = []
        seen = set()
        for router in self.list_routers():
            raw_identifier = self._resolve_client_api_identifier_from_router_uid(getattr(router, 'router_uid', None))
            if not raw_identifier:
                continue
            router_hash = hashlib.sha256(raw_identifier.encode('utf-8')).hexdigest()
            if router_hash in seen:
                continue
            seen.add(router_hash)
            if not getattr(router, 'name', ''):
                getattr(router, 'name', '')
                if not getattr(router, 'host', ''):
                    getattr(router, 'host', '')
            if not str('').strip():
                str('').strip()
            candidates.append((raw_identifier, None))
        return candidates

    
    async def refresh_customer_router_management_v2(self = None, *, auto_prompt):
        pass
    # WARNING: Decompyle incomplete

    
    def open_customer_router_transfer_dialog(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def show_customer_router_transfer_dialog(self = None, *, available_slots):
        pass
    # WARNING: Decompyle incomplete

    
    def open_customer_routers_dialog(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def show_customer_routers_dialog(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def confirm_remove_customer_router(self = None, router = None):
        pass
    # WARNING: Decompyle incomplete

    
    def show_customer_password_change_dialog(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def logout_customer_account_v2(self = None):
        pass
    # WARNING: Decompyle incomplete


