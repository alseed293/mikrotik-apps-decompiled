# Source Generated with Decompyle++
# File: 959f6d0f36ebeeaca6b865bc.pyc (Python 3.12)

from __future__ import annotations
from contextlib import suppress
from typing import Callable
import flet as ft
from mkcards.ui_flet.um_sync_policy import UmSyncPolicy, resolve_um_sync_policy
from usermanager_fast_index import UserManagerFastIndexMixin
from usermanager_guard_storage import UserManagerGuardStorageMixin

class UserManagerControllerMixin(UserManagerFastIndexMixin, UserManagerGuardStorageMixin):
    
    def _set_um_card_mutations_blocked(self = None, blocked = None):
        self._um_card_mutations_blocked = bool(blocked)

    
    def is_um_card_mutation_blocked(self = None):
        return bool(getattr(self, '_um_card_mutations_blocked', False))

    
    def _um_card_mutation_block_message(self = None):
        return self.t('err_um_cards_sync_required')

    
    def _um_sync_policy(self = None, router = None, *, full_accounting):
        return resolve_um_sync_policy(domain_mode = bool(self._router_uses_domain_mode(router)), cloud_mode = bool(self._router_uses_cloud_connection(router)), fast_sync = bool(getattr(self.state, 'login_fast_sync', False)), full_accounting = full_accounting)

    
    def _um_card_guard_sync_options(self = None, router = None):
        '''Choose one fresh synchronization route for guarded card mutations.'''
        policy = self._um_sync_policy(router)
        if bool(self.state.login_sync_backup):
            bool(self.state.login_sync_backup)
    # WARNING: Decompyle incomplete

    
    def show_um_card_mutation_sync_required_dialog(self = None, *, router_id, on_success):
        '''Offer one guarded users sync and optionally resume the requested UI action.'''
        pass
    # WARNING: Decompyle incomplete

    
    def ensure_um_card_mutation_allowed_ui(self = None, *, show_feedback):
        '''حارس الجلسة: المزامنة الناجحة تفتح التعديلات حتى نهاية الدخول.'''
        rid = self._selected_router_id_for_guard()
        if rid is not None:
            rid is not None
            if rid > 0:
                rid > 0
        allowed = bool(not self.is_um_card_mutation_blocked())
        if allowed:
            return True
        if show_feedback:
            self.show_um_card_mutation_sync_required_dialog(router_id = rid)
        return False

    
    def require_um_card_mutation_sync(self = None, *, router_id, feature):
        '''نفس حارس الواجهة لمسارات Controller التي قد تُستدعى مباشرة.'''
        self._require_router_mutation_authorization(feature = feature)
        rid = int(router_id)
        if rid <= 0 or self.is_um_card_mutation_blocked():
            raise ValueError(self._um_card_mutation_block_message())

    
    def _selected_router_id_for_guard(self = None, router_id = None):
        pass
    # WARNING: Decompyle incomplete

    
    def is_add_cards_data_loading(self = None, *, usermanager, router_id):
        del usermanager
        del router_id
        return False

    
    def is_um_primary_persist_active(self = None, *, router_id):
        pass
    # WARNING: Decompyle incomplete

    
    def ensure_add_cards_data_ready_ui(self = None, *, usermanager, router_id):
        if not self.is_add_cards_data_loading(usermanager = usermanager, router_id = router_id):
            return True
        self.show_snack(self.t('err_um_interfaces_loading_wait'), error = True)
        return False


__all__ = [
    'UserManagerControllerMixin']
