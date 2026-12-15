# Source Generated with Decompyle++
# File: netwatch_inventory.pyc (Python 3.12)

'''Named device monitoring, local preferences and explicit router reads.'''
from __future__ import annotations
import asyncio
import json
import re
import time
from collections import Counter
from mkcards.infra.mikrotik import manual_ping as manual_ping_service
from mkcards.infra.mikrotik.netwatch_devices import MAX_NETWATCH_DEVICES, NetwatchDeviceConfig, configure_netwatch_device, discover_netwatch_devices, discover_netwatch_vlans, discover_netwatch_vlan_devices, list_netwatch_devices, remove_netwatch_device, set_netwatch_device_enabled
from mkcards.infra.mikrotik.netwatch_telegram import NetwatchTelegramConfig, NetwatchTelegramError, validate_netwatch_telegram_config
from mkcards.infra.mikrotik.manual_ping import MAX_LOCAL_INVENTORY_HOSTS, ManualPingError, disable_owned_periodic_netwatch, normalize_manual_ping_host, ping_router_hosts
from mkcards.trust.action_guard import router_operation
from mkcards.ui_flet.netwatch_aliases import NetwatchAliasError, netwatch_device_alias_key, safe_netwatch_device_aliases, validate_netwatch_device_alias_name
from mkcards.ui_flet.netwatch_inventory import apply_netwatch_device_overrides, apply_netwatch_imported_aliases, safe_netwatch_device_overrides, safe_netwatch_imported_devices, validate_netwatch_device_phone_number
_DEVICE_FIELDS = ('entry_id', 'name', 'group', 'host', 'mac_address', 'interval_seconds', 'timeout_seconds', 'probe_type', 'port', 'disabled', 'telegram_enabled', 'notify_up', 'notify_down', 'status', 'since', 'legacy', 'observed_at', 'observation', 'vlan_id', 'vlan_interface')
_PREFERENCE_FIELDS = (lambda .0: pass# WARNING: Decompyle incomplete
)(_DEVICE_FIELDS())
_PING_REPORT_CODES = frozenset({
    'netwatch_manual_ping_job_failed',
    'netwatch_manual_ping_read_failed',
    'netwatch_manual_ping_result_invalid',
    'netwatch_manual_ping_arguments_invalid',
    'netwatch_manual_ping_connection_failed',
    'netwatch_manual_ping_permission_denied',
    'netwatch_manual_ping_command_unsupported'})

class NetwatchMonitoringControllerMixin:
    
    def _report_netwatch_manual_ping_errors(self = None, router = None, report = None, *, action, expected_session):
        '''Send one bounded diagnostic per failed check through the server sink.'''
        reporter = getattr(self, '_spawn_client_api_error_report', None)
        if callable(reporter) or self._netwatch_telegram_session_context() != expected_session:
            return None
        if not report.get('results'):
            report.get('results')
        rows = []
    # WARNING: Decompyle incomplete

    
    def _netwatch_monitoring_cache(self = None):
        return self.__dict__.setdefault('_netwatch_monitoring_rows', { })

    
    def _netwatch_session_up_bucket(self = None, router = None):
        '''Return in-memory Up results; caller holds the local store lock.'''
        context = self._netwatch_telegram_session_context()
        state = self.__dict__.get('_netwatch_session_ping_state')
    # WARNING: Decompyle incomplete

    
    def get_netwatch_session_up_hosts(self = None, router_id = None):
        '''Successful manual Ping addresses for this router and login only.'''
        router = self._netwatch_telegram_router(router_id)
        self._netwatch_telegram_secret_lock()
        None(None, None)
        return 
        with None:
            if not None, set(self._netwatch_session_up_bucket(router)):
                pass

    
    def get_netwatch_session_ping_results(self = None, router_id = None):
        '''Current-login positive observations, never stored on disk/server.'''
        router = self._netwatch_telegram_router(router_id)
        self._netwatch_telegram_secret_lock()
    # WARNING: Decompyle incomplete

    
    def _remember_netwatch_session_ping(self = None, router = None, rows = None, *, expected_session):
        if self._netwatch_telegram_session_context() != expected_session:
            return None
        self._netwatch_telegram_secret_lock()
        if self._netwatch_telegram_session_context() != expected_session:
            None(None, None)
            return None
        known_up = self._netwatch_session_up_bucket(router)
    # WARNING: Decompyle incomplete

    
    def _forget_netwatch_session_ping(self = None, router = None, *hosts):
        self._netwatch_telegram_secret_lock()
        known_up = self._netwatch_session_up_bucket(router)
        for host in hosts:
            known_up.pop(host, None)
        None(None, None)
        return None
        with None:
            if not None:
                pass

    _netwatch_monitoring_safe_row = (lambda row = None, *, observed: pass# WARNING: Decompyle incomplete
)()
    
    def get_netwatch_monitoring_settings(self = None, router_id = None):
        router = self._netwatch_telegram_router(router_id)
        saved = self._netwatch_telegram_saved(self._netwatch_telegram_secret_key(router))
        if not saved.get('chat_id', ''):
            saved.get('chat_id', '')
        return {
            'token_configured': bool(saved.get('bot_token')),
            'chat_id': str(''),
            'notify_up': bool(saved.get('notify_up', True)),
            'notify_down': bool(saved.get('notify_down', True)),
            'device_aliases': safe_netwatch_device_aliases(saved.get('device_aliases')) }

    
    def get_netwatch_device_aliases(self = None, router_id = None):
        router = self._netwatch_telegram_router(router_id)
        saved = self._netwatch_telegram_saved(self._netwatch_telegram_secret_key(router))
        return safe_netwatch_device_aliases(saved.get('device_aliases'))

    
    def get_cached_netwatch_imported_devices(self = None, router_id = None):
        router = self._netwatch_telegram_router(router_id)
        saved = self._netwatch_telegram_saved(self._netwatch_telegram_secret_key(router))
        return apply_netwatch_imported_aliases(safe_netwatch_imported_devices(saved.get('imported_devices')), safe_netwatch_device_aliases(saved.get('device_aliases')))

    
    def get_cached_router_netwatch_devices(self = None, router_id = None):
        '''Local display only; a saved preference is not live reachability.'''
        router = self._netwatch_telegram_router(router_id)
        key = self._netwatch_telegram_secret_key(router)
        self._netwatch_telegram_secret_lock()
        saved = self._netwatch_telegram_saved(key)
        overrides = safe_netwatch_device_overrides(saved.get('device_overrides'))
        cached = self._netwatch_monitoring_cache().get(key)
    # WARNING: Decompyle incomplete

    
    def _cache_netwatch_monitoring_result(self = None, key = None, *, row, replace_id, remove_id, rows, persist):
        self._netwatch_telegram_secret_lock()
        saved = self._netwatch_telegram_saved(key)
    # WARNING: Decompyle incomplete

    _netwatch_monitoring_job = (lambda self = None, action = None, router_id = router_operation, *, _expected_session, values = None, router = None: pass# WARNING: Decompyle incomplete
)()
    
    async def _run_netwatch_monitoring_job(self = None, action = None, router_id = None, **values):
        pass
    # WARNING: Decompyle incomplete

    
    async def list_router_netwatch_devices(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def save_netwatch_device_alias(self = None, router_id = None, *, host, mac_address, name):
        pass
    # WARNING: Decompyle incomplete

    
    async def import_router_netwatch_neighbors(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def open_netwatch_device_dialer(self = None, phone_number = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def open_netwatch_device_sms_composer(self = None, phone_number = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def open_netwatch_device_browser(self = None, host = None, *, router_id, is_current):
        pass
    # WARNING: Decompyle incomplete

    
    async def add_netwatch_manual_device(self = None, router_id = None, *, host, name, mac_address, phone_number):
        pass
    # WARNING: Decompyle incomplete

    
    async def create_netwatch_device_copy(self = None, router_id = None, *, host, name, mac_address, phone_number):
        """Create a distinct local card; never overwrite another card's IP."""
        pass
    # WARNING: Decompyle incomplete

    
    async def edit_netwatch_manual_device(self = None, router_id = None, *, original_host, original_entry_id, name, host, mac_address, phone_number):
        pass
    # WARNING: Decompyle incomplete

    
    async def ping_router_netwatch_device(self = None, router_id = None, *, host):
        pass
    # WARNING: Decompyle incomplete

    
    async def ping_router_netwatch_all(self = None, router_id = None, *, hosts, progress, cancelled):
        pass
    # WARNING: Decompyle incomplete

    
    async def disable_router_netwatch_periodic(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def remove_netwatch_imported_device(self = None, router_id = None, *, host):
        pass
    # WARNING: Decompyle incomplete

    
    async def discover_router_netwatch_devices(self = None, router_id = None, *, sources):
        pass
    # WARNING: Decompyle incomplete

    
    async def list_router_netwatch_vlans(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def discover_router_netwatch_vlan_devices(self = None, router_id = None, *, vlan_interface, sources):
        pass
    # WARNING: Decompyle incomplete

    
    async def save_router_netwatch_device(self = None, router_id = None, *, name, host, entry_id, group, mac_address, interval_seconds, timeout_seconds, probe_type, port, enabled, telegram_enabled, notify_up, notify_down, vlan_id, vlan_interface):
        pass
    # WARNING: Decompyle incomplete

    
    async def set_router_netwatch_device_enabled(self = None, router_id = None, *, entry_id, enabled):
        pass
    # WARNING: Decompyle incomplete

    
    async def remove_router_netwatch_device(self = None, router_id = None, *, entry_id):
        pass
    # WARNING: Decompyle incomplete

    
    async def save_netwatch_monitoring_telegram_settings(self = None, router_id = None, *, bot_token, chat_id, notify_up, notify_down):
        pass
    # WARNING: Decompyle incomplete


__all__ = [
    'NetwatchMonitoringControllerMixin',
    'netwatch_device_alias_key']
