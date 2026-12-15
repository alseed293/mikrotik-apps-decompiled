# Source Generated with Decompyle++
# File: urgent_card_access.pyc (Python 3.12)

'''Controller boundary for the local, offline urgent-cards service.'''
from __future__ import annotations
from contextlib import suppress
from typing import TYPE_CHECKING
from mkcards.infra.access_policy import AccessPolicy, FreeModeDisabled, PolicyDenied, PolicyUnavailable
from mkcards.infra.urgent_card_access import UrgentCardAccessStore
from mkcards.infra.storage.urgent_cards import DispensedUrgentCard, UrgentBatchInventory, UrgentNetworkInventory, UrgentPlanInventory, add_urgent_batch, count_recent_batches, dispense_urgent_card, list_network_inventory, list_plan_inventory, list_recent_batches, list_urgent_batch_ids as load_urgent_batch_ids
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

class UrgentCardsControllerMixin:
    '''Expose local urgent inventory without router or customer-API calls.'''
    
    def _urgent_cards_entitlement_store(self = None):
        store = getattr(self, '_urgent_card_access_store', None)
    # WARNING: Decompyle incomplete

    
    def _remember_urgent_cards_session_entitlement(self = None, session = None):
        '''Cache only an already authenticated principal, never its credentials.'''
        suppress(Exception)
        self._urgent_cards_entitlement_store().remember(session)
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _invalidate_urgent_cards_entitlement(self = None, account_id_hash = None):
        suppress(Exception)
        self._urgent_cards_entitlement_store().invalidate(account_id_hash)
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _urgent_cards_account_id(self = None, router_id = None):
        router = self.get_router(int(router_id))
        account_id = self.build_account_identifier(getattr(router, 'router_uid', None))
        if not account_id:
            raise PolicyUnavailable('urgent_card_account_identity_required')
        return account_id

    
    def _require_urgent_cards_access(self = None, router_id = None):
        '''Enforce per-router entitlement locally, including before-login use.'''
        api_enabled = getattr(self, 'is_client_api_enabled', None)
        if not callable(api_enabled) or api_enabled():
            return None
    # WARNING: Decompyle incomplete

    
    def urgent_cards_access_state(self = None, router_id = None):
        
        try:
            self._require_urgent_cards_access(router_id)
            return 'allowed'
        except PolicyDenied:
            return 'denied'
            except PolicyUnavailable:
                return 'unavailable'


    
    def ensure_urgent_cards_allowed_ui(self = None, router_id = None):
        
        try:
            self._require_urgent_cards_access(router_id)
            return True
        except (PolicyDenied, PolicyUnavailable):
            exc = None
            self.present_business_policy_error(exc)
            exc = None
            del exc
            return False
            exc = None
            del exc


    
    def list_recent_urgent_batches(self = None, *, router_id, system, limit, offset):
        return list_recent_batches(self.db, router_id = int(router_id), system = system, limit = limit, offset = offset)

    
    def count_recent_urgent_batches(self = None, *, router_id, system):
        return count_recent_batches(self.db, router_id = int(router_id), system = system)

    
    def open_urgent_cards_management_page(self = None, *, system):
        '''Open urgent-card management as a full page in its source system.'''
        if not system:
            system
        normalized = str('').strip().lower()
        if normalized not in frozenset({'hotspot', 'usermanager'}):
            raise ValueError(f'''Unsupported urgent-cards system: {system}''')
    # WARNING: Decompyle incomplete

    
    def close_urgent_cards_management_page(self = None, *, system):
        '''Return from the full urgent-card page to its system services.'''
        if not system:
            system
        normalized = str('').strip().lower()
        if normalized not in frozenset({'hotspot', 'usermanager'}):
            raise ValueError(f'''Unsupported urgent-cards system: {system}''')
        self._urgent_cards_management_refresh = None
        if normalized == 'usermanager':
            self._um_mobile_detail = ''
            if self.is_compact_view(920):
                self._um_mobile_menu_visible = True
            self.set_nav(1)
            return True
        self._hotspot_mobile_detail = ''
        if self.is_compact_view(920):
            self._hotspot_mobile_menu_visible = True
        self.set_nav(2)
        return True

    
    def add_batch_to_urgent_cards(self = None, *, batch_id, router_id, system):
        self._require_urgent_cards_access(int(router_id))
        added = add_urgent_batch(self.db, batch_id = int(batch_id), router_id = int(router_id), system = system)
        self.refresh_urgent_batch_status(system = system)
        return added

    
    def list_urgent_batch_ids(self = None, *, batch_ids):
        '''Load urgent markers for one visible page without per-row queries.'''
        return load_urgent_batch_ids(self.db, batch_ids = batch_ids)

    
    def refresh_urgent_batch_status(self = None, *, system):
        '''Refresh a mounted recent-batches table after adding its marker.'''
        if not system:
            system
        normalized = str('').strip().lower()
        refresh_names = {
            'usermanager': ('_um_add_cards_recent_batches_refresh', '_um_recent_batches_refresh'),
            'hotspot': ('_hotspot_add_cards_recent_batches_refresh', '_hotspot_recent_batches_refresh') }.get(normalized, ())
        called = set()
        for name in refresh_names:
            callback = getattr(self, name, None)
            if callable(callback) or id(callback) in called:
                continue
            called.add(id(callback))
            suppress(Exception)
            callback()
            None(None, None)
        return None
        with None:
            if not None:
                pass
        continue

    
    def list_urgent_plan_inventory(self = None, *, router_id, system):
        pass
    # WARNING: Decompyle incomplete

    
    def list_urgent_network_inventory(self = None):
        return list_network_inventory(self.db)

    
    def dispense_urgent_card_offline(self = None, *, router_id, plan_id, mark_sold):
        self._require_urgent_cards_access(int(router_id))
        return dispense_urgent_card(self.db, router_id = int(router_id), plan_id = int(plan_id), mark_sold = bool(mark_sold))

    
    def sync_urgent_cards_login_floating_entry(self = None, *, visible):
        '''Install or remove the movable quick-entry layer in ``page.overlay``.'''
        pass
    # WARNING: Decompyle incomplete

    
    def open_urgent_cards_quick(self = None):
        '''Open the offline dispenser from the login surface.'''
        if not getattr(self.state, 'screen', ''):
            getattr(self.state, 'screen', '')
        if str('').strip().lower() != 'login':
            return None
        if not self.ensure_urgent_cards_allowed_ui():
            return None
        self._login_detail = 'urgent_cards'
        self.state.urgent_quick_router_id = None
        self.state.urgent_quick_plan_id = None
        self.state.urgent_quick_mark_sold = True
        self._urgent_quick_result = None
        self.rebuild()

    
    def close_urgent_cards_quick(self = None):
        '''Return to the exact login flow without authenticating a session.'''
        if bool(getattr(self, '_urgent_dispense_running', False)):
            self.show_snack(self.t('urgent_cards_wait_dispense'))
            return False
        self._urgent_quick_result = None
        self._login_detail = ''
        self.rebuild()
        return True


__all__ = [
    'UrgentCardsControllerMixin']
