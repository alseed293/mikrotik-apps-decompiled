# Source Generated with Decompyle++
# File: repositories.pyc (Python 3.12)

'''
Repositories مبنية على SQLAlchemy.

تقوم بتحويل نماذج ORM إلى كيانات الدومين والعكس.

علاقة هذا الملف بالواجهة (UI):
- الواجهات (Flet) لا يجب أن تتعامل مع SQLAlchemy مباشرة.
- الـ `AppController` يستدعي `SqlAlchemyUnitOfWork` الذي بدوره يوفر هذه Repositories.
- النتيجة النهائية التي تصل للواجهة تكون "كيانات دومين" مثل `Router/Plan/Batch/Voucher`
  (أي بيانات نظيفة لا تعتمد على ORM)، ثم تُعرض في ListView/ListTile/Dropdown… إلخ.
'''
from __future__ import annotations
import ipaddress
from sqlalchemy import Select, case, exists, func, or_, select, update
from sqlalchemy.orm import Session, selectinload
from mkcards.domain.entities import Batch, Plan, Router, RouterConnectionProfile, Voucher
from mkcards.infra.storage.models import BatchORM, PlanORM, RouterConnectionProfileORM, RouterORM, SyncedUmMetaORM, SyncedUmSessionORM, SyncedUmUserORM, UmActivationTaskORM, UmCardLedgerORM, VoucherORM
from mkcards.security.crypto import is_sealed_value, open_sealed_text
from mkcards.infra.storage.secure_db import UnreadableEncryptedValue
_VOUCHER_PASSWORD_PURPOSE = 'db/voucher/password'
_VOUCHER_PASSWORD_AAD = 'vouchers.password'
_VOUCHER_PASSWORD_UNREADABLE = '[unreadable]'

def _normalize_router_uid_value(value = None):
    if not value:
        value
    text = str('').strip().lower()
    if not text:
        text


def _router_uid_lookup_values(value = None):
    normalized = _normalize_router_uid_value(value)
    if not normalized:
        return ()
    if normalized.startswith('rb:') and len(normalized) > 3:
        serial = normalized.split(':', 1)[1]
    else:
        serial = normalized
    values = [
        serial,
        normalized,
        f'''rb:{serial}''']
    uniq = []
    seen = set()
    for item in values:
        if item or item in seen:
            continue
        seen.add(item)
        uniq.append(item)
    return tuple(uniq)


def _resolve_router_uid_for_id(session = None, router_id = None):
    pass
# WARNING: Decompyle incomplete


def _connection_profile_to_domain(profile = None):
    pass
# WARNING: Decompyle incomplete


def _router_to_domain(row = None):
    '''تحويل RouterORM إلى كيان Router (Domain).'''
    pass
# WARNING: Decompyle incomplete


def _plan_to_domain(row = None):
    '''تحويل PlanORM إلى كيان Plan (Domain).'''
    AuthMode = AuthMode
    import mkcards.domain.enums
# WARNING: Decompyle incomplete


def _batch_to_domain(row = None):
    '''تحويل BatchORM إلى كيان Batch (Domain).'''
    pass
# WARNING: Decompyle incomplete


def _decode_stored_voucher_password(value = None):
    pass
# WARNING: Decompyle incomplete


def _voucher_to_domain(row = None):
    '''تحويل VoucherORM إلى كيان Voucher (Domain).'''
    VoucherStatus = VoucherStatus
    import mkcards.domain.enums
    
    try:
        status_enum = VoucherStatus(row.status)
        return Voucher(id = row.id, batch_id = row.batch_id, username = row.username, password = _decode_stored_voucher_password(row.password), status = status_enum, created_at = row.created_at, serial_number = row.serial_number, remote_id = row.remote_id, archived = bool(getattr(row, 'archived', False)), present = bool(getattr(row, 'present', True)), used_bytes = getattr(row, 'used_bytes', None), uptime_used_seconds = getattr(row, 'uptime_used_seconds', None), raw_json = getattr(row, 'raw_json', None))
    except ValueError:
        status_enum = VoucherStatus.ERROR
        continue



class SqlRouterRepository:
    '''تنفيذ Repository للراوترات باستخدام SQLAlchemy Session.'''
    
    def __init__(self = None, session = None):
        self._session = session

    _normalize_router_uid = (lambda value = None: if not value:
valuestr('').strip().lower())()
    
    def _router_has_persistent_state(self = None, router_id = None):
        rid = int(router_id)
        checks = (select(exists().where(PlanORM.router_id == rid)), select(exists().where(BatchORM.router_id == rid)), select(exists().where(SyncedUmUserORM.router_id == rid)), select(exists().where(SyncedUmSessionORM.router_id == rid)), select(exists().where(SyncedUmMetaORM.router_id == rid)), select(exists().where(UmCardLedgerORM.router_id == rid)), select(exists().where(UmActivationTaskORM.router_id == rid)))
        for stmt in checks:
            if bool(self._session.execute(stmt).scalar()):
                checks
                return True
        continue
        return False
        except Exception:
            continue

    
    def _unique_router_name(self = None, *, base_name, suffix_hint):
        if not base_name:
            base_name
        if not str('').strip():
            str('').strip()
        base = 'Router'
        preferred = base
        if not suffix_hint:
            suffix_hint
        suffix = str('').strip()
        if suffix:
            preferred = f'''{base} [{suffix}]'''
        candidate = preferred
        idx = 2
    # WARNING: Decompyle incomplete

    
    def _apply_router_fields(self = None, row = None, router = None):
        '''تحديث بيانات الراوتر على سجل ORM موجود بدون تغيير هويته المنطقية.'''
        row.host = router.host
        row.port = router.port
        row.username = router.username
        row.password = router.password
        if router.router_uid:
            row.router_uid = router.router_uid
        row.radius_host = router.radius_host
        row.radius_secret = router.radius_secret
        return row

    normalize_connection_method = (lambda method = None, host = None: if not method:
methodnormalized = str('').strip().lower()if normalized in frozenset({'ip', 'cloud', 'domain'}):
normalizedif not host:
hosthost_text = None('').strip()normalized_host = host_text[1:-1].strip() if host_text.startswith('[') and host_text.endswith(']') else host_texttry:
ipaddress.ip_address(normalized_host)'ip'except ValueError:
'domain')()
    
    def upsert_connection_profile(self = None, *, router_id, profile):
        '''حفظ طريقة اتصال واحدة تحت الراوتر المحدد بدون لمس بقية طرقه.'''
        if profile.unreadable_credentials:
            raise ValueError('saved_connection_credentials_unavailable')
        rid = int(router_id)
        router_row = self._session.get(RouterORM, rid)
    # WARNING: Decompyle incomplete

    
    def add(self = None, router = None):
        '''إضافة راوتر جديد أو تحديث الموجود (حسب الاسم) ثم إرجاعه ككيان دومين.

        ملاحظة: `RouterORM.name` مُعرّف كـ unique. عند تكرار حفظ نفس الاسم (خصوصاً
        شاشة تسجيل الدخول التي تستخدم `host` كاسم افتراضي) نُحدّث السجل بدلاً من
        رمي IntegrityError.
        '''
        if router.unreadable_credentials:
            raise ValueError('saved_connection_credentials_unavailable')
        incoming_uid = self._normalize_router_uid(router.router_uid)
    # WARNING: Decompyle incomplete

    
    def list(self = None):
        '''إرجاع قائمة الراوترات مرتبة من الأحدث إلى الأقدم.'''
        rows = self._session.execute(select(RouterORM).options(selectinload(RouterORM.connection_profiles), selectinload(RouterORM.cloud_profile)).order_by(RouterORM.id.desc())).scalars().all()
    # WARNING: Decompyle incomplete

    
    def get(self = None, router_id = None):
        '''جلب راوتر حسب id أو None إن لم يوجد.'''
        row = self._session.execute(select(RouterORM).options(selectinload(RouterORM.connection_profiles), selectinload(RouterORM.cloud_profile)).where(RouterORM.id == int(router_id))).scalar_one_or_none()
        if row:
            return _router_to_domain(row)

    
    def delete(self = None, router_id = None):
        '''حذف راوتر حسب id وإرجاع True إن تم الحذف.'''
        row = self._session.get(RouterORM, router_id)
        if not row:
            return False
        self._session.delete(row)
        self._session.flush()
        return True



class SqlPlanRepository:
    '''تنفيذ Repository للباقات باستخدام SQLAlchemy Session.'''
    
    def __init__(self = None, session = None):
        self._session = session

    
    def _resolve_plan_router_uid(self = None, plan = None):
        if not _resolve_router_uid_for_id(self._session, plan.router_id):
            _resolve_router_uid_for_id(self._session, plan.router_id)
        return _normalize_router_uid_value(plan.router_uid)

    
    def add(self = None, plan = None):
        '''إضافة باقة جديدة وإرجاعها ككيان دومين.'''
        pass
    # WARNING: Decompyle incomplete

    
    def update(self = None, plan = None):
        '''تحديث باقة موجودة وإرجاعها ككيان دومين.'''
        pass
    # WARNING: Decompyle incomplete

    
    def list(self = None, *, router_id, router_uid, include_unassigned, auth_mode):
        '''إرجاع قائمة الباقات مرتبة من الأحدث إلى الأقدم مع فلاتر اختيارية.'''
        stmt = select(PlanORM)
        resolved_router_uid = _normalize_router_uid_value(router_uid)
    # WARNING: Decompyle incomplete

    
    def get(self = None, plan_id = None):
        '''جلب باقة حسب id أو None إن لم توجد.'''
        row = self._session.get(PlanORM, plan_id)
        if row:
            return _plan_to_domain(row)

    
    def delete(self = None, plan_id = None):
        '''حذف باقة حسب id وإرجاع True عند النجاح.'''
        row = self._session.get(PlanORM, plan_id)
        if not row:
            return False
        self._session.delete(row)
        self._session.flush()
        return True



class SqlBatchRepository:
    '''تنفيذ Repository للدفعات باستخدام SQLAlchemy Session.'''
    
    def __init__(self = None, session = None):
        self._session = session

    
    def _resolve_batch_router_uid(self = None, batch = None):
        if not _resolve_router_uid_for_id(self._session, batch.router_id):
            _resolve_router_uid_for_id(self._session, batch.router_id)
        return _normalize_router_uid_value(batch.router_uid)

    
    def _next_batch_number(self = None, *, batch, router_uid):
        pass
    # WARNING: Decompyle incomplete

    
    def add(self = None, batch = None):
        '''إضافة دفعة جديدة وإرجاعها ككيان دومين.'''
        router_uid = self._resolve_batch_router_uid(batch)
        if not getattr(batch, 'generation_options', None):
            getattr(batch, 'generation_options', None)
        if not getattr(batch, 'provisioning_mode', 'immediate'):
            getattr(batch, 'provisioning_mode', 'immediate')
        if not getattr(batch, 'activation_attempts', 0):
            getattr(batch, 'activation_attempts', 0)
        row = BatchORM(router_id = batch.router_id, router_uid = router_uid, plan_id = batch.plan_id, count = batch.count, batch_number = self._next_batch_number(batch = batch, router_uid = router_uid), prefix = batch.prefix, code_length = batch.code_length, created_at = batch.created_at, generation_options = str('{}'), provisioning_mode = str('immediate'), deferred_status = getattr(batch, 'deferred_status', None), deferred_created_at = getattr(batch, 'deferred_created_at', None), provisioned_at = getattr(batch, 'provisioned_at', None), activation_attempts = int(0), last_activation_error = getattr(batch, 'last_activation_error', None))
        self._session.add(row)
        self._session.flush()
        return _batch_to_domain(row)

    
    def list(self = None, limit = None, *, router_id, router_uid):
        '''إرجاع قائمة دفعات (مع حد أعلى) مرتبة من الأحدث إلى الأقدم.'''
        stmt = select(BatchORM)
        scope_parts = []
    # WARNING: Decompyle incomplete

    
    def get(self = None, batch_id = None):
        '''جلب دفعة حسب id أو None إن لم توجد.'''
        row = self._session.get(BatchORM, batch_id)
        if row:
            return _batch_to_domain(row)



class SqlVoucherRepository:
    '''تنفيذ Repository للـ vouchers باستخدام SQLAlchemy Session.'''
    
    def __init__(self = None, session = None):
        self._session = session

    
    def _serial_scope_for_batch(self = None, batch_id = None):
        batch = self._session.get(BatchORM, int(batch_id))
    # WARNING: Decompyle incomplete

    
    def add_many(self = None, vouchers = None):
        '''إضافة مجموعة vouchers دفعة واحدة.'''
        if not vouchers:
            return None
        next_serial_by_scope = { }
        reserved_serials_by_scope = { }
        batch_scope_cache = { }
        rows = []
    # WARNING: Decompyle incomplete

    
    def list_by_batch(self = None, batch_id = None, limit = None):
        '''إرجاع vouchers لدفعة محددة (مرتبة تصاعدياً) مع حد اختياري.'''
        stmt = select(VoucherORM).where(VoucherORM.batch_id == batch_id).order_by(VoucherORM.id.asc())
    # WARNING: Decompyle incomplete

    
    def exists_username(self = None, username = None):
        '''التحقق من وجود username مسبقاً (Unique).'''
        stmt = select(exists().where(VoucherORM.username == username))
        return bool(self._session.execute(stmt).scalar())

    
    def exists_usernames(self = None, usernames = None):
        '''إرجاع مجموعة usernames الموجودة مسبقاً (مع chunking لحدود SQLite).'''
        if not usernames:
            usernames
    # WARNING: Decompyle incomplete

    
    def list_usernames_for_router(self = None, *, router_id, router_uid):
        '''تحميل usernames لراوتر واحد كـ set مفهرس في الذاكرة بدون لمس الحقول المشفرة.'''
        pass
    # WARNING: Decompyle incomplete

    
    def list_by_batch_preserving_passwords(self = None, batch_id = None, *, plaintext_passwords_by_username, limit):
        '''إرجاع كروت دفعة منشأة للتو بدون قراءة عمود password المشفر وفك تشفيره.'''
        VoucherStatus = VoucherStatus
        import mkcards.domain.enums
        stmt = select(VoucherORM.id, VoucherORM.batch_id, VoucherORM.username, VoucherORM.status, VoucherORM.created_at, VoucherORM.serial_number, VoucherORM.remote_id).where(VoucherORM.batch_id == batch_id).order_by(VoucherORM.id.asc())
    # WARNING: Decompyle incomplete

    
    def update_status(self = None, voucher_id = None, status = None):
        '''تحديث حالة voucher (status) إن كان موجوداً.'''
        row = self._session.get(VoucherORM, voucher_id)
        if not row:
            return None
        row.status = status
        self._session.flush()

    
    def bulk_update_provision_results(self = None, *, batch_id, failed_usernames, remote_ids, mark_provisioned):
        '''تحديث حالات vouchers لدفعة كاملة مع حفظ remote_id عند توفره.'''
        VoucherStatus = VoucherStatus
        import mkcards.domain.enums
        if mark_provisioned:
            self._session.execute(update(VoucherORM).execution_options(synchronize_session = False).where(VoucherORM.batch_id == batch_id).values(status = VoucherStatus.PROVISIONED.value))
        if not failed_usernames:
            failed_usernames
    # WARNING: Decompyle incomplete

    
    def bulk_update_provision_statuses(self = None, *, batch_id, failed_usernames):
        '''تحديث حالات vouchers لدفعة كاملة دفعة واحدة (أسرع بكثير من تحديث كل كرت على حدة).'''
        VoucherStatus = VoucherStatus
        import mkcards.domain.enums
        self._session.execute(update(VoucherORM).execution_options(synchronize_session = False).where(VoucherORM.batch_id == batch_id).values(status = VoucherStatus.PROVISIONED.value))
        if not failed_usernames:
            failed_usernames
    # WARNING: Decompyle incomplete


