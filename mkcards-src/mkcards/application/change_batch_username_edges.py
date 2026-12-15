# Source Generated with Decompyle++
# File: change_batch_username_edges.pyc (Python 3.12)

from __future__ import annotations
import json
import logging
import math
import re
import time
from contextlib import suppress
from dataclasses import dataclass
from datetime import datetime
from typing import Callable
from sqlalchemy import case, delete, func, select
from mkcards.application.change_batch_passwords import BatchPasswordMode, DEFAULT_PASSWORD_ALPHABET, build_batch_password_values, infer_batch_password_mode, normalize_batch_password_mode
from mkcards.application.change_batch_username_edges import BatchUsernameEdge, build_batch_username_edge_values, normalize_batch_username_edge, normalize_replacement_digits
from mkcards.domain.entities import Voucher
from mkcards.domain.enums import AuthMode, VoucherStatus
from mkcards.infra.mikrotik.backends.hotspot_local import HotspotLocalBackend
from mkcards.infra.mikrotik.hotspot_plan_sync import delete_hotspot_plan_profile, sync_hotspot_plan_profile
from mkcards.infra.android_background_operation import android_background_protected
from mkcards.infra.mikrotik.hotspot_user_sync import parse_hotspot_validity_comment, with_hotspot_validity_comment
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions
from mkcards.infra.mikrotik.usermanager_profile_config import _plan_time_seconds, _plan_validity_seconds
from mkcards.infra.storage.models import BatchORM, PlanORM, SyncedHotspotMetaORM, SyncedHotspotUserORM, VoucherORM
from mkcards.infra.storage.uow import SqlAlchemyUnitOfWork
from mkcards.ports.voucher_backend import DeletionError, DeletionReport, ProvisioningError, ProvisioningReport
from mkcards.trust.action_guard import router_operation
HotspotBatchDeleteInspection = <NODE:12>()

class _HotspotSnapshotAwareVoucherRepository:
    '''يوسّع فحص التكرار المحلي بمستخدمي Hotspot المتزامنين فقط.'''
    
    def __init__(self = None, *, delegate, controller, router_id):
        self._delegate = delegate
        self._controller = controller
        self._router_id = int(router_id)

    
    def __getattr__(self = None, name = None):
        return getattr(self._delegate, name)

    
    def exists_usernames(self = None, usernames = None):
        if not self._delegate.exists_usernames(usernames):
            self._delegate.exists_usernames(usernames)
        local = set(set())
        synced = self._controller.lookup_synced_hotspot_usernames_for_add(router_id = self._router_id, usernames = usernames)
        if not synced:
            synced
        return local | set(set())



class HotspotControllerMixin:
    '''حارسا Hotspot ومصدر التحقق الخاص به، دون أي اعتماد على جداول User Manager.'''
    
    def _set_hotspot_card_mutations_blocked(self = None, blocked = None):
        self._hotspot_card_mutations_blocked = bool(blocked)

    
    def is_hotspot_card_mutation_blocked(self = None):
        return bool(getattr(self, '_hotspot_card_mutations_blocked', False))

    
    def _hotspot_card_mutation_block_message(self = None):
        return self.t('err_hotspot_cards_sync_required')

    
    def _selected_hotspot_router_id_for_guard(self = None, router_id = None):
        state = getattr(self, 'state', None)
    # WARNING: Decompyle incomplete

    
    def ensure_hotspot_card_mutation_allowed_ui(self = None):
        '''حارس موحد: حالة المزامنة وسجل Snapshot كلاهما إلزاميان.'''
        rid = self._selected_hotspot_router_id_for_guard()
        if rid is not None:
            rid is not None
            if not self.is_hotspot_card_mutation_blocked():
                not self.is_hotspot_card_mutation_blocked()
        allowed = bool(self.has_synced_hotspot_users_for_add(router_id = rid))
        if allowed:
            return True
        self.show_snack(self._hotspot_card_mutation_block_message(), error = True)
        return False

    
    def require_hotspot_card_mutation_sync(self = None, *, router_id, feature):
        '''نفس حارس الواجهة لمسارات Controller التي قد تُستدعى مباشرة.'''
        self._require_router_mutation_authorization(feature = feature)
        rid = int(router_id)
        if not self.is_hotspot_card_mutation_blocked() or self.has_synced_hotspot_users_for_add(router_id = rid):
            raise ValueError(self._hotspot_card_mutation_block_message())

    add_hotspot_plan = (lambda self = None, plan = None, *, router_id, router = None: if getattr(plan, 'auth_mode', None) != AuthMode.HOTSPOT_LOCAL:
raise ValueError(self.t('err_plan_not_supported'))if not getattr(plan, 'router_id', None):
getattr(plan, 'router_id', None)router = self._resolve_router_for_hotspot_plan_change(router_id, feature = 'plans.add')sync_hotspot_plan_profile(router = router, plan = plan, previous_plan = None)self.add_plan(plan))()
    update_hotspot_plan = (lambda self = None, plan = None, *, router_id, plan_id = None: plan_id = getattr(plan, 'id', None)# WARNING: Decompyle incomplete
)()
    delete_hotspot_plan = (lambda self = None, plan_id = None, *, router_id, current = None: current = self.get_plan(int(plan_id))# WARNING: Decompyle incomplete
)()
    
    def has_synced_hotspot_users_for_add(self = None, *, router_id):
        '''الحارس الثاني: نجاح Snapshot وعدد صفوف مطابق للعدد المسجل في meta.'''
        pass
    # WARNING: Decompyle incomplete

    
    def lookup_synced_hotspot_usernames_for_add(self = None, *, router_id, usernames):
        '''فحص تكرار Hotspot من الـ Snapshot المستقل، على دفعات صغيرة.'''
        pass
    # WARNING: Decompyle incomplete

    _synced_hotspot_user_expired_expr = (lambda : SyncedHotspotUserORM.expired.is_(True))()
    
    def count_synced_hotspot_users(self = None, *, router_id, expired_only, include_archived, archived_only, search_term, search_field):
        '''عدد كروت Hotspot المتزامنة/المؤرشفة من السجل المستقل.'''
        rid = int(router_id)
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def _filter_synced_hotspot_users_query(self = None, stmt = None, *, search_term, search_field):
        pass
    # WARNING: Decompyle incomplete

    
    def list_synced_hotspot_users(self = None, *, router_id, expired_only, include_archived, archived_only, search_term, search_field, sort_field, sort_desc, limit, offset):
        '''صفحة من سجل Hotspot، بنفس عقد صفحات كروت User Manager.'''
        rid = int(router_id)
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def list_synced_hotspot_expired_delete_usernames(self = None, *, router_id):
        '''Return only current expired Hotspot rows with safe saved RouterOS IDs.'''
        rid = int(router_id)
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def remove_synced_hotspot_usernames(self = None, *, router_id, usernames):
        '''أرشفة مستخدمي Hotspot بعد حذفهم مع إبقاء سجل كروت الراوتر دائماً.'''
        pass
    # WARNING: Decompyle incomplete

    
    def mirror_hotspot_provisioned_batch_to_snapshot(self = None, *, router, plan, batch_id, report, usernames):
        '''أضف نتائج إنشاء Hotspot الناجحة فورًا إلى Snapshot دون مزامنة جديدة.'''
        if not getattr(router, 'id', 0):
            getattr(router, 'id', 0)
        rid = int(0)
        bid = int(batch_id)
        if rid <= 0 or bid <= 0:
            return 0
    # WARNING: Decompyle incomplete

    
    def delete_local_hotspot_voucher(self = None, *, voucher_id):
        '''حذف كرت Hotspot محلي وتحديث عدد الدفعة، مع رفض لمس كروت User Manager.'''
        pass
    # WARNING: Decompyle incomplete

    
    def delete_local_hotspot_batch(self = None, *, batch_id):
        '''حذف دفعة Hotspot وكروتها محليًا بعد نجاح حذفها من الراوتر.'''
        pass
    # WARNING: Decompyle incomplete

    
    def delete_local_hotspot_batches_by_created_range(self = None, *, start, end, router_id, plan_id):
        '''حذف دفعات Hotspot محليًا ضمن نطاق تاريخ، مع رفض أي باقة User Manager.'''
        if end < start:
            raise ValueError('end must be >= start')
        rid = int(router_id)
    # WARNING: Decompyle incomplete

    
    def _invalidate_hotspot_batches_after_local_delete(self = None, *, batch_id):
        pass
    # WARNING: Decompyle incomplete

    
    def inspect_hotspot_batch_delete_targets(self = None, *, batch_id):
        '''طابق التعليق و`.id` من Snapshot ولا تعتمد اسم المستخدم وحده للحذف.'''
        bid = int(batch_id)
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    delete_hotspot_batch_from_router = (lambda self = None, *, batch_id: bid = int(batch_id)targets = inspection# WARNING: Decompyle incomplete
)()()
    delete_hotspot_card = (lambda self = None, *, router_id: self.require_hotspot_card_mutation_sync(router_id = int(router_id), feature = 'cards.delete')if not username:
usernamecleaned_username = str('').strip()if not cleaned_username:
raise ValueError(self.t('err_username_required'))report = self.delete_vouchers_from_router(router_id = int(router_id), plan_id = int(plan_id), usernames = [
cleaned_username])if not getattr(report, 'failed', 0):
getattr(report, 'failed', 0)if int(0) > 0:
if not getattr(report, 'errors', []):
getattr(report, 'errors', [])first_error = next(iter([]), None)if not getattr(first_error, 'message', ''):
getattr(first_error, 'message', '')raise ValueError(str(self.t('hotspot_card_delete_failed')))if not self.delete_local_hotspot_voucher(voucher_id = int(voucher_id)):
raise ValueError(self.t('err_card_not_found'))report)()()
    
    def lookup_local_hotspot_card_context(self = None, *, router_id, username):
        '''ربط صف سجل الراوتر بكرت Hotspot المحلي دون الاعتماد على User Manager.'''
        rid = int(router_id)
        if not username:
            username
        uname = str('').strip()
        if not uname:
            return { }
        uow = None(db = self.db)
    # WARNING: Decompyle incomplete

    
    def lookup_synced_hotspot_users_by_username(self = None, *, router_id, usernames):
        '''قراءة صفوف Hotspot المحددة من السجل المستقل دون أي اتصال بالراوتر.'''
        rid = int(router_id)
    # WARNING: Decompyle incomplete

    _normalize_selected_hotspot_usernames = (lambda usernames = None: dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
)()
    _hotspot_raw_object = (lambda value = None: if isinstance(value, dict):
dict(value)try:
if not value:
valueparsed = json.loads(str('{}'))if isinstance(parsed, dict):
dict(parsed)Noneexcept (TypeError, ValueError, json.JSONDecodeError):
)()
    
    def _selected_hotspot_card_passwords(self = None, *, router_id, usernames, synced_rows):
        '''Resolve selected Hotspot passwords from sync data, then local cards.'''
        rid = int(router_id)
        cleaned = self._normalize_selected_hotspot_usernames(usernames)
    # WARNING: Decompyle incomplete

    
    def get_selected_hotspot_cards_password_mode_info(self = None, *, router_id, usernames):
        cleaned = self._normalize_selected_hotspot_usernames(usernames)
        if not cleaned:
            raise ValueError(self.t('um_router_cards_select_first'))
        rows = self.lookup_synced_hotspot_users_by_username(router_id = int(router_id), usernames = cleaned)
        passwords = self._selected_hotspot_card_passwords(router_id = int(router_id), usernames = cleaned, synced_rows = rows)
    # WARNING: Decompyle incomplete

    
    def get_selected_hotspot_cards_username_edge_info(self = None, *, router_id, usernames):
        del router_id
        cleaned = self._normalize_selected_hotspot_usernames(usernames)
        if not cleaned:
            raise ValueError(self.t('um_router_cards_select_first'))
        return {
            'count': min,
            'min_length': (lambda .0: pass# WARNING: Decompyle incomplete
)(cleaned()),
            'examples': cleaned[:3] }

    
    def get_hotspot_batch_mutation_target(self = None, *, batch_id):
        '''Return the router and every voucher username in one Hotspot batch.'''
        bid = int(batch_id)
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def is_hotspot_batch_provisioning_complete(self = None, *, batch_id):
        '''Treat a synchronized disabled Hotspot card as provisioned, not recoverable.

        Safe resume repairs interrupted creation. It must not re-enable cards that
        were intentionally disabled on the router and reflected by Hotspot sync.
        '''
        pass
    # WARNING: Decompyle incomplete

    _set_hotspot_user_fields_by_saved_id = (lambda resource = None, *, remote_id: if not remote_id:
remote_idsaved_id = str('').strip()if not saved_id:
raise ValueError('err_batch_card_remote_id_required')last_error = None# WARNING: Decompyle incomplete
)()
    _set_hotspot_user_fields_compat = (lambda cls = None, resource = None, changes = classmethod: results = []for remote_id, fields in changes:
cls._set_hotspot_user_fields_by_saved_id(resource, remote_id = remote_id, fields = fields)results.append(None)resultsexcept Exception:
exc = Noneresults.append(exc)exc = Nonedel exccontinueexc = Nonedel exc)()
    
    def _set_hotspot_user_fields_by_app_scripts(self = None, session = None, *, changes):
        '''Split Hotspot changes in the app and execute one script per chunk.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _update_selected_hotspot_passwords_locally(self = None, *, router_id, passwords):
        rid = int(router_id)
        if not passwords:
            passwords
    # WARNING: Decompyle incomplete

    change_selected_hotspot_cards_password_mode = (lambda self = None, *, router_id: rid = int(router_id)cleaned = self._normalize_selected_hotspot_usernames(usernames)if not cleaned:
raise ValueError(self.t('um_router_cards_select_first'))self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.passwords.change')router = self.get_router(rid)# WARNING: Decompyle incomplete
)()
    change_selected_hotspot_cards_username_edge = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
    change_selected_hotspot_cards_profile = (lambda self = None, *, router_id: rid = int(router_id)cleaned = self._normalize_selected_hotspot_usernames(usernames)if not cleaned:
raise ValueError(self.t('um_router_cards_select_first'))self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.profiles.change')router = self.get_router(rid)plan = self.get_plan(int(plan_id))# WARNING: Decompyle incomplete
)()
    _hotspot_limit_duration = (lambda seconds = None: remaining = max(1, int(seconds))(weeks, remaining) = divmod(remaining, 604800)(days, remaining) = divmod(remaining, 86400)(hours, remaining) = divmod(remaining, 3600)(minutes, seconds_value) = divmod(remaining, 60)parts = []if weeks:
parts.append(f'''{weeks}w''')if days:
parts.append(f'''{days}d''')if hours:
parts.append(f'''{hours}h''')if minutes:
parts.append(f'''{minutes}m''')if not seconds_value or parts:
parts.append(f'''{seconds_value}s''')''.join(parts))()
    _selected_hotspot_limit_values = (lambda *: try:
validity_number = float(validity_value)time_number = float(time_hours)download_number = float(download_value)if (lambda .0: pass# WARNING: Decompyle incomplete
)((validity_number, time_number, download_number)()) and validity_number <= 0 and time_number <= 0 or download_number <= 0:
                raise ValueError('hotspot_limits_positive_values_required')
            if not validity_unit:
                validity_unit
            validity_key = str('days').strip().lower()
            validity_multipliers = {
                'days': 86400,
                'weeks': 604800,
                'months': 2592000 }
            if validity_key not in validity_multipliers:
                raise ValueError('hotspot_limits_positive_values_required')
            if not download_unit:
                download_unit
            download_key = str('mb').strip().lower()
            download_multipliers = {
                'mb': 1048576,
                'gb': 1073741824 }
            if download_key not in download_multipliers:
                raise ValueError('hotspot_limits_positive_values_required')
            validity_seconds = int(round(validity_number * validity_multipliers[validity_key]))
            time_seconds = int(round(time_number * 3600))
            download_bytes = int(round(download_number * download_multipliers[download_key]))
            if validity_seconds <= 0 and time_seconds <= 0 or download_bytes <= 0:
                raise ValueError('hotspot_limits_positive_values_required')
            return (validity_seconds, time_seconds, download_bytes)
        except (TypeError, ValueError):
            raise ValueError('hotspot_limits_positive_values_required'), None

)()
    change_selected_hotspot_cards_consumption_limits = (lambda self = None, *, router_id: rid = int(router_id)cleaned = self._normalize_selected_hotspot_usernames(usernames)if not cleaned:
raise ValueError(self.t('um_router_cards_select_first'))self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.limits.change')router = self.get_router(rid)# WARNING: Decompyle incomplete
)()
    
    def _remove_single_hotspot_user_by_saved_id(self = None, *, router, remote_id):
        '''حذف مستخدم Hotspot واحد بالـ ID المحفوظ، بلا مسح قائمة المستخدمين.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _purge_local_hotspot_username(self = None, *, router_id, username):
        '''حذف النسخة التشغيلية المحلية فقط؛ سجل المزامنة/الأرشيف لا يُمس.'''
        rid = int(router_id)
        if not username:
            username
        uname = str('').strip()
        if not uname:
            return 0
        removed = 0
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def _archive_synced_hotspot_card(self = None, *, router_id, username):
        if not username:
            username
        self.remove_synced_hotspot_usernames(router_id = int(router_id), usernames = [
            str('').strip()])
        suppress(Exception)
        self.invalidate_batches_pages()
        None(None, None)
        return None
        with None:
            if not None:
                pass

    delete_synced_hotspot_card_by_id = (lambda self = None, *, router_id: rid = int(router_id)self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.delete')if not username:
usernameuname = str('').strip()if not remote_id:
remote_idsaved_id = str('').strip()if not uname or saved_id:
raise ValueError(self.t('hotspot_card_remote_id_required'))synced = self.lookup_synced_hotspot_users_by_username(router_id = rid, usernames = [
uname]).get(uname)if not getattr(synced, 'remote_id', ''):
getattr(synced, 'remote_id', '')current_id = str('').strip()# WARNING: Decompyle incomplete
)()()
    
    def _create_single_hotspot_local_record(self = None, *, router_id, plan_id, username, password):
        '''إنشاء دفعة محلية من كرت واحد حتى تبقى وظائف الطباعة والدفعات مترابطة.'''
        rid = int(router_id)
        pid = int(plan_id)
        if not username:
            username
        uname = str('').strip()
        now = datetime.now()
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    create_single_hotspot_card = (lambda self = None, *, router_id: rid = int(router_id)self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.add')self._create_single_hotspot_card_with_existing_strategy(router_id = rid, plan_id = plan_id, username = username, password = password))()()
    
    def _create_single_hotspot_card_with_existing_strategy(self = None, *, router_id, plan_id, username, password, mirror_to_snapshot, allow_router_scan):
        '''Validate and create one Hotspot card through the existing strategy.'''
        rid = int(router_id)
        pid = int(plan_id)
        if not username:
            username
        uname = str('').strip()
        if not uname:
            raise ValueError(self.t('hotspot_single_card_number_required'))
        router = self.get_router(rid)
        plan = self.get_plan(pid)
    # WARNING: Decompyle incomplete

    create_single_hotspot_service_card = (lambda self = None, *, router_id: rid = int(router_id)self._require_router_mutation_authorization(feature = 'cards.add')snapshot_was_complete = self.has_synced_hotspot_users_for_add(router_id = rid)self._create_single_hotspot_card_with_existing_strategy(router_id = rid, plan_id = plan_id, username = username, password = password, mirror_to_snapshot = bool(snapshot_was_complete), allow_router_scan = False))()()
    renew_synced_hotspot_card_by_id = (lambda self = None, *, router_id: rid = int(router_id)self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.renew')if not username:
usernameuname = str('').strip()if not remote_id:
remote_idsaved_id = str('').strip()if not uname or saved_id:
raise ValueError(self.t('hotspot_card_remote_id_required'))synced = self.lookup_synced_hotspot_users_by_username(router_id = rid, usernames = [
uname]).get(uname)if not getattr(synced, 'remote_id', ''):
getattr(synced, 'remote_id', '')current_id = str('').strip()# WARNING: Decompyle incomplete
)()
    
    def list_synced_hotspot_usernames_created_in_range(self = None, *, router_id, start, end):
        '''أسماء كروت Hotspot الحالية ضمن تاريخ الإنشاء المحفوظ محليًا.'''
        rid = int(router_id)
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    delete_synced_hotspot_usernames_from_router = (lambda self = None, *, router_id: rid = int(router_id)self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.delete')self._delete_synced_hotspot_usernames_from_router(router_id = rid, usernames = usernames, progress = progress))()()
    
    def _delete_synced_hotspot_usernames_from_router(self = None, *, router_id, usernames, progress):
        '''تنفيذ حذف داخلي بعد أن يعتمد المدخل العام صلاحية العملية المحددة.'''
        rid = int(router_id)
        ordered = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
        rows = self.lookup_synced_hotspot_users_by_username(router_id = rid, usernames = ordered)
        router = self.get_router(rid)
    # WARNING: Decompyle incomplete

    delete_synced_hotspot_expired_cards_from_router = (lambda self = None, *, router_id: rid = int(router_id)self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.delete_expired')usernames = self.list_synced_hotspot_expired_delete_usernames(router_id = rid)if not usernames:
DeletionReport(total = 0, deleted = 0, missing = 0, failed = 0, errors = [])report = None._delete_synced_hotspot_usernames_from_router(router_id = rid, usernames = usernames, progress = progress)suppress(Exception)self.invalidate_dashboard_snapshots()None(None, None)reportwith None:
if not None:
passreport)()()
    change_hotspot_batch_plan_remote = (lambda self = None, *, router_id: rid = int(router_id)self.require_hotspot_card_mutation_sync(router_id = rid, feature = 'cards.profiles.change')pid = int(plan_id)bid = int(batch_id)uow = SqlAlchemyUnitOfWork(db = self.db)# WARNING: Decompyle incomplete
)()
    
    def reconcile_hotspot_batch_provisioning(self = None, *, batch_id):
        '''مصالحة حيّة لدفعة Hotspot؛ الموجود المطابق لا يُعاد إنشاؤه.'''
        bid = int(batch_id)
        uow = SqlAlchemyUnitOfWork(db = self.db)
    # WARNING: Decompyle incomplete

    
    def is_hotspot_batch_provision_sync_required(self = None, *, batch_id):
        summary = self.batch_provision_reconcile_summary(batch_id = int(batch_id))
        if not getattr(summary, 'sync_required', 0):
            getattr(summary, 'sync_required', 0)
        return bool(int(0) > 0)

    
    def is_hotspot_batch_provision_sync_pending(self = None, *, batch_id):
        '''لا ينتظر Hotspot Snapshot؛ المصالحة الحيّة جزء من الاستكمال نفسه.'''
        del batch_id
        return False

    
    def resume_hotspot_batch_provisioning_safely(self = None, *, batch_id, progress):
        '''افحص الراوتر حيًا ثم مرّر المفقود فقط إلى منفذ الإضافة العام.'''
        bid = int(batch_id)
        if self.is_hotspot_batch_provisioning_complete(batch_id = bid):
            counts = self.batch_voucher_status_counts(batch_id = bid)
            total = (lambda .0: pass# WARNING: Decompyle incomplete
)(counts.values()())
            return ProvisioningReport(total = total, succeeded = total, failed = 0, errors = [], remote_ids = { })
        summary = None.reconcile_hotspot_batch_provisioning(batch_id = bid)
        if not getattr(summary, 'conflict', 0):
            getattr(summary, 'conflict', 0)
        conflicts = int(0)
        if not getattr(summary, 'error', 0):
            getattr(summary, 'error', 0)
        errors_count = int(0)
    # WARNING: Decompyle incomplete

    
    def hotspot_snapshot_aware_voucher_repository(self = None, *, repository, router_id):
        return _HotspotSnapshotAwareVoucherRepository(delegate = repository, controller = self, router_id = int(router_id))


