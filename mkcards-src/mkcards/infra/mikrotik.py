# Source Generated with Decompyle++
# File: mikrotik.pyc (Python 3.12)

'''User-requested router-side monitoring; no MkCards server telemetry.'''
from __future__ import annotations
import asyncio
import hashlib
import json
import threading
from typing import TYPE_CHECKING
from mkcards.infra.mikrotik import manual_ping as manual_ping_service
from mkcards.infra.mikrotik.netwatch_telegram import NetwatchTelegramConfig, NetwatchTelegramError, configure_netwatch_telegram, get_netwatch_telegram_status, remove_netwatch_telegram, test_netwatch_telegram, validate_netwatch_telegram_config
from mkcards.trust.action_guard import router_operation
from mkcards.ui_flet.netwatch_aliases import safe_netwatch_device_aliases
from mkcards.ui_flet.netwatch_inventory import safe_netwatch_imported_devices
if TYPE_CHECKING:
    from mkcards.domain.entities import Router
    from mkcards.ui_flet.controller import AppController

class NetwatchTelegramControllerMixin:
    
    def _netwatch_telegram_lock(self):
        return self.__dict__.setdefault('_netwatch_telegram_job_lock', threading.RLock())

    
    def _netwatch_telegram_secret_lock(self):
        return self.__dict__.setdefault('_netwatch_telegram_store_lock', threading.RLock())

    
    def _netwatch_telegram_session_context(self = None):
        session = getattr(self, '_client_api_session', None)
        if not getattr(session, 'session_token', ''):
            getattr(session, 'session_token', '')
        if not getattr(session, 'account_id_hash', ''):
            getattr(session, 'account_id_hash', '')
        return (getattr(self, '_client_api_heartbeat_generation', 0), str(''), str(''))

    
    def _netwatch_telegram_router(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _netwatch_telegram_secret_key(self = None, router = None):
        if not router.router_uid:
            router.router_uid
        uid = str('').strip().casefold()
        identity = [
            'uid',
            uid] if uid else [
            'endpoint',
            router.id,
            router.host,
            router.port,
            router.username]
        session = getattr(self, '_client_api_session', None)
        if not getattr(session, 'account_id_hash', ''):
            getattr(session, 'account_id_hash', '')
        account = str('')
        digest = hashlib.sha256(json.dumps([
            account,
            identity], ensure_ascii = True).encode('utf-8')).hexdigest()
        return f'''netwatch-telegram-v1::{digest}'''

    
    def _netwatch_telegram_saved(self = None, key = None):
        store = getattr(self, '_secret_store', None)
    # WARNING: Decompyle incomplete

    
    def get_netwatch_telegram_settings(self = None, router_id = None):
        '''Return local preferences without putting a saved token in Flet controls.'''
        self._netwatch_telegram_secret_lock()
        router = self._netwatch_telegram_router(router_id)
        saved = self._netwatch_telegram_saved(self._netwatch_telegram_secret_key(router))
        None(None, None)
        return 
        with None:
            if not None, {
                'host': saved.get('host', '1.1.1.1'),
                'interval_seconds': saved.get('interval_seconds', 120),
                'chat_id': saved.get('chat_id', ''),
                'notify_up': saved.get('notify_up', True),
                'notify_down': saved.get('notify_down', True),
                'token_configured': bool(saved.get('bot_token')) }:
                pass

    _router_netwatch_telegram_job = (lambda self = None, action = None, router_id = None, *, _expected_session, values = None, expected_session = None: pass# WARNING: Decompyle incomplete
)()
    
    async def get_router_netwatch_telegram_status(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def save_router_netwatch_telegram(self = None, router_id = None, *, host, interval_seconds, bot_token, chat_id, notify_up, notify_down):
        pass
    # WARNING: Decompyle incomplete

    
    async def remove_router_netwatch_telegram(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def test_router_netwatch_telegram(self = None, router_id = None, *, host, interval_seconds, bot_token, chat_id, notify_up, notify_down):
        pass
    # WARNING: Decompyle incomplete


__all__ = [
    'NetwatchTelegramControllerMixin']
