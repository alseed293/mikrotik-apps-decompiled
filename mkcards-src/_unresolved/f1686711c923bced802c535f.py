# Source Generated with Decompyle++
# File: f1686711c923bced802c535f.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import logging
import ssl
import time
from dataclasses import replace
from mkcards.domain.entities import Router
from mkcards.infra.access_policy import FreeModeDisabled, PolicyDenied, PolicyUnavailable
from mkcards.infra.client_api_access import ClientApiAccessError, ClientApiAccountProfile, ClientApiSession

try:
    from mkcards.infra.client_api_access import is_client_api_profile_access_denied, is_client_api_profile_account_missing
    from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, is_routeros_connection_error
    from mkcards.ui_flet.settings_store import save_settings
    from mkcards.ui_flet.um_sync_policy import resolve_um_sync_policy
    
    class LoginControllerMixin:
        
        def begin_login_attempt(self = None):
            '''Create a token that makes every older asynchronous login result stale.'''
            if not getattr(self, '_login_attempt_generation', 0):
                getattr(self, '_login_attempt_generation', 0)
            self._login_attempt_generation = int(0) + 1
            return self._login_attempt_generation

        
        def invalidate_login_attempts(self = None):
            '''Prevent an in-flight login for an older router/form state from completing.'''
            if not getattr(self, '_login_attempt_generation', 0):
                getattr(self, '_login_attempt_generation', 0)
            self._login_attempt_generation = int(0) + 1

        
        def is_login_attempt_current(self = None, attempt_id = None):
            if not getattr(self, '_login_attempt_generation', 0):
                getattr(self, '_login_attempt_generation', 0)
            return int(0) == int(attempt_id)

        
        def _discard_stale_login_session(self = None, session = None):
            '''Close only the server session created by a superseded login attempt.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _require_free_login_access(self = None, *, principal):
            '''Reject globally closed free access for this newly verified account.'''
            policy = getattr(principal, 'access_policy', None)
            if not getattr(principal, 'plan_type', ''):
                getattr(principal, 'plan_type', '')
            known_plan = str('').strip().lower()
            if not getattr(policy, 'plan', ''):
                getattr(policy, 'plan', '')
            policy_plan = str('').strip().lower()
            if 'free' not in {
                known_plan,
                policy_plan}:
                return None
        # WARNING: Decompyle incomplete

        
        def _require_cloud_login_access(self = None, router = None, *, principal):
            """Check this attempt's free admission, then its optional Cloud feature."""
            self._require_free_login_access(principal = principal)
            if not self._router_uses_cloud_connection(router):
                return None
            policy = getattr(principal, 'access_policy', None)
        # WARNING: Decompyle incomplete

        
        async def _authorize_multi_customer_router_login(self = None, *, router, overview, attempt_id, auto_close_success_ms):
            pass
        # WARNING: Decompyle incomplete

        
        def _login_requests_um_sync(self = None, router = None, *, router_id):
            '''Resolve the effective login-sync choice, including legacy Cloud/IP state.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _use_fast_api_login_sync(self = None, router = None):
            '''حدد مسار مزامنة الدخول الخفيف للدومين أو لخيار Cloud/IP الصريح.'''
            return resolve_um_sync_policy(domain_mode = bool(self._router_uses_domain_mode(router)), cloud_mode = bool(self._router_uses_cloud_connection(router)), fast_sync = bool(getattr(self.state, 'login_fast_sync', False))).api_users_only

        
        def _schedule_persist_login_settings(self = None):
            '''حفظ إعدادات الدخول بالخلفية حتى لا يؤخر الانتقال لأول شاشة بعد نجاح الاتصال.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _migrate_legacy_login_secrets(self = None):
            login_payload = self.settings.get('login') if isinstance(self.settings.get('login'), dict) else { }
            if not isinstance(login_payload, dict):
                return None
            remember_password = self._coerce_flag(login_payload.get('remember_password'), True)
            if not login_payload.get('password'):
                login_payload.get('password')
            legacy_password = str('')
            if not login_payload.get('radius_secret'):
                login_payload.get('radius_secret')
            legacy_radius_secret = str('')
            changed = False
            if remember_password:
                if legacy_password:
                    self._secret_store.set_text('login_password', legacy_password)
                    changed = True
                if legacy_radius_secret:
                    self._secret_store.set_text('login_radius_secret', legacy_radius_secret)
                    changed = True
                elif legacy_password or legacy_radius_secret:
                    changed = True
            self._secret_store.delete('login_password')
            self._secret_store.delete('login_radius_secret')
            if legacy_password or legacy_radius_secret:
                login_payload['password'] = ''
                login_payload['radius_secret'] = ''
                self.settings['login'] = login_payload
                save_settings(self.settings_path, self.settings)
                return None
            if changed:
                self.settings['login'] = login_payload
                return None

        
        def _hydrate_login_secrets_from_store(self = None):
            if not bool(getattr(self.state, 'login_remember_password', False)):
                self.state.login_password = ''
                self.state.login_radius_secret = ''
                return None
            if not self._secret_store.get_text('login_password', ''):
                self._secret_store.get_text('login_password', '')
            self.state.login_password = str('')
            if not self._secret_store.get_text('login_radius_secret', ''):
                self._secret_store.get_text('login_radius_secret', '')
            self.state.login_radius_secret = str('')

        
        def _persist_login_secrets_to_store(self = None):
            if not self.state.login_password:
                self.state.login_password
            self._secret_store.set_text('login_password', '')
            if not self.state.login_radius_secret:
                self.state.login_radius_secret
            self._secret_store.set_text('login_radius_secret', '')

        
        def _clear_login_secrets_from_store(self = None):
            self._secret_store.delete('login_password')
            self._secret_store.delete('login_radius_secret')

        
        def persist_login_settings(self = None):
            '''حفظ إعدادات شاشة الدخول (مع اختيار حفظ كلمة المرور من عدمه).'''
            if getattr(self, '_login_unreadable_credentials', ()):
                return None
            if not self.state.login_sync_backup:
                self.state.login_sync_backup
            effective_login_sync_backup = bool(self.state.login_sync_db)
            self.state.login_sync_backup = effective_login_sync_backup
        # WARNING: Decompyle incomplete

        
        def _resolve_router_connection_error(self = None, router = None, error = None):
            '''تحويل أخطاء اتصال RouterOS/OSError إلى رسالة مستخدم واضحة ورمز خطأ.'''
            pass
        # WARNING: Decompyle incomplete

        
        def test_connection(self = None, router = None):
            '''اختبار اتصال سريع بالراوتر عبر قراءة identity وإرجاع Router UID إن أمكن.'''
            self._assert_vpn_not_active(router)
        # WARNING: Decompyle incomplete

        
        async def login_async(self = None, router = None, *, save_router, attempt_id):
            '''تسجيل الدخول (Async): اختبار الاتصال ثم (اختياري) مزامنة قاعدة البيانات ثم الانتقال.'''
            pass
        # WARNING: Decompyle incomplete

        
        def login(self = None, router = None, *, save_router):
            '''تسجيل الدخول: اختبار الاتصال (اختياري) ثم حفظ الراوتر (اختياري) ثم الانتقال للشاشة الرئيسية.'''
            pass
        # WARNING: Decompyle incomplete


    __all__ = [
        'LoginControllerMixin']
    return None
except ImportError:
    
    def is_client_api_profile_account_missing(profile = None):
        if not getattr(profile, 'reason', ''):
            getattr(profile, 'reason', '')
        if not str('').strip():
            str('').strip()
        reason = None
        found = bool(getattr(profile, 'found', False))
        if not found:
            not found
        return reason in frozenset({None, 'account_not_found'})

    
    def is_client_api_profile_access_denied(profile = None):
        allowed = bool(getattr(profile, 'allowed', False))
        if not allowed:
            not allowed
        return not is_client_api_profile_account_missing(profile)

    continue

