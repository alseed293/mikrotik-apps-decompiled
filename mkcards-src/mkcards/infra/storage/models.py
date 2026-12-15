# Source Generated with Decompyle++
# File: models.pyc (Python 3.12)

'''
نماذج ORM لـ SQLAlchemy.

تمثل جداول قاعدة البيانات (routers/plans/batches/vouchers) مع العلاقات بينها.

كيف يرتبط هذا الملف بالواجهة (UI)؟
- شاشات Flet (مثل Routers/Plans/Batches/Dashboard) تعرض بيانات قادمة من قاعدة البيانات.
- لكن الواجهة لا تتعامل عادةً مع ORM مباشرة؛ بل عبر:
  `SqlAlchemyUnitOfWork` + Repositories -> ثم تتحول البيانات إلى كيانات الدومين (Router/Plan/Batch/Voucher).
- أي تغيير في هذه الجداول/الحقول سينعكس على:
  - ما يمكن حفظه/قراءته من التطبيق
  - وما يظهر لاحقاً في الواجهات (قوائم الراوترات/الباقات/الدفعات).
'''
from __future__ import annotations
from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Index, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from mkcards.infra.storage.secure_db import EncryptedString, RecoverableEncryptedString

def _utcnow_naive():
    return datetime.now(timezone.utc).replace(tzinfo = None)


class Base(DeclarativeBase):
    '''الأساس لجميع نماذج ORM.

    SQLAlchemy يحتاج DeclarativeBase واحد لتجميع كل الـ ORM models وربطها بالمحرك/الجداول.
    '''
    pass


class RouterORM(Base):
    '''جدول الراوترات المخزنة.

    يمثل معلومات الاتصال بـ MikroTik:
    - (host/port/username/password)
    - إعدادات RADIUS اختيارية (radius_host/radius_secret)
    '''
    __tablename__ = 'routers'
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    name: 'Mapped[str]' = mapped_column(String(100), unique = True, nullable = False)
    host: 'Mapped[str]' = mapped_column(String(255), nullable = False)
    port: 'Mapped[int]' = mapped_column(Integer, nullable = False, default = 8728)
    username: 'Mapped[str]' = mapped_column(String(100), nullable = False)
    password: 'Mapped[str]' = mapped_column(EncryptedString(purpose = 'db/router/password', aad = 'routers.password'), nullable = False)
    router_uid: 'Mapped[Optional[str]]' = mapped_column(String(255), unique = True, nullable = True)
    last_routeros_version: 'Mapped[Optional[str]]' = mapped_column(String(64), nullable = True)
    last_routeros_major: 'Mapped[Optional[int]]' = mapped_column(Integer, nullable = True)
    last_v7_upgrade_at: 'Mapped[Optional[datetime]]' = mapped_column(DateTime, nullable = True)
    last_v7_reconcile_at: 'Mapped[Optional[datetime]]' = mapped_column(DateTime, nullable = True)
    radius_host: 'Mapped[Optional[str]]' = mapped_column(String(255), nullable = True)
    radius_secret: 'Mapped[Optional[str]]' = mapped_column(EncryptedString(purpose = 'db/router/radius-secret', aad = 'routers.radius_secret'), nullable = True)
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    batches: "Mapped[list['BatchORM']]" = relationship(back_populates = 'router', cascade = 'all, delete-orphan')
    plans: "Mapped[list['PlanORM']]" = relationship(back_populates = 'router', cascade = 'all, delete-orphan')
    connection_profiles: "Mapped[list['RouterConnectionProfileORM']]" = relationship(back_populates = 'router', cascade = 'all, delete-orphan', order_by = 'RouterConnectionProfileORM.id')
    cloud_profile: "Mapped[Optional['CloudRouterProfileORM']]" = relationship(back_populates = 'router', cascade = 'all, delete-orphan', uselist = False)


class RouterConnectionProfileORM(Base):
    '''بيانات كل طريقة اتصال محفوظة تحت هوية راوتر واحدة.'''
    __tablename__ = 'router_connection_profiles'
    __table_args__ = (UniqueConstraint('router_id', 'connection_method', name = 'uq_router_connection_method'), Index('idx_router_connection_profiles_router_id', 'router_id'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False)
    connection_method: 'Mapped[str]' = mapped_column(String(16), nullable = False)
    host: 'Mapped[str]' = mapped_column(String(255), nullable = False)
    port: 'Mapped[int]' = mapped_column(Integer, nullable = False)
    username: 'Mapped[str]' = mapped_column(String(100), nullable = False)
    password: 'Mapped[str]' = mapped_column(RecoverableEncryptedString(purpose = 'db/router-connection/password', aad = 'router_connection_profiles.password'), nullable = False)
    radius_host: 'Mapped[Optional[str]]' = mapped_column(String(255), nullable = True)
    radius_secret: 'Mapped[Optional[str]]' = mapped_column(RecoverableEncryptedString(purpose = 'db/router-connection/radius-secret', aad = 'router_connection_profiles.radius_secret'), nullable = True)
    tls_enabled: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False)
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    updated_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, onupdate = _utcnow_naive, nullable = False)
    router: 'Mapped[RouterORM]' = relationship(back_populates = 'connection_profiles')


class CloudRouterProfileORM(Base):
    '''Public Cloud endpoint allocated by the control server for one local router.'''
    __tablename__ = 'cloud_router_profiles'
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, unique = True, index = True)
    router_uid: 'Mapped[str]' = mapped_column(String(255), nullable = False, unique = True, index = True)
    gateway_host: 'Mapped[str]' = mapped_column(String(255), nullable = False)
    external_api_port: 'Mapped[int]' = mapped_column(Integer, nullable = False, unique = True)
    vpn_ip: 'Mapped[str]' = mapped_column(String(64), nullable = False)
    l2tp_server: 'Mapped[str]' = mapped_column(String(255), nullable = False)
    status: 'Mapped[str]' = mapped_column(String(32), nullable = False, default = 'active', index = True)
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    updated_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, onupdate = _utcnow_naive, nullable = False)
    router: 'Mapped[RouterORM]' = relationship(back_populates = 'cloud_profile')


class CloudRouterServicePortsORM(Base):
    '''Last verified/manual private RouterOS service ports for one router UID.'''
    __tablename__ = 'cloud_router_service_ports'
    router_uid: 'Mapped[str]' = mapped_column(String(255), primary_key = True)
    api_port: 'Mapped[int]' = mapped_column(Integer, nullable = False)
    ftp_port: 'Mapped[int]' = mapped_column(Integer, nullable = False)
    updated_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, onupdate = _utcnow_naive, nullable = False)


class PlanORM(Base):
    '''جدول الباقات المخزنة.

    الباقة تحدد طريقة إنشاء/تفعيل vouchers:
    - Hotspot local users
    - أو RADIUS User Manager
    '''
    __tablename__ = 'plans'
    __table_args__ = (UniqueConstraint('router_id', 'name', name = 'uq_plans_router_name'), Index('idx_plans_router_uid', 'router_uid'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[Optional[int]]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = True, index = True)
    router_uid: 'Mapped[Optional[str]]' = mapped_column(String(255), nullable = True)
    name: 'Mapped[str]' = mapped_column(String(100), nullable = False)
    auth_mode: 'Mapped[str]' = mapped_column(String(50), nullable = False)
    hotspot_user_profile: 'Mapped[Optional[str]]' = mapped_column(String(100), nullable = True)
    hotspot_server_profile: 'Mapped[Optional[str]]' = mapped_column(String(100), nullable = True)
    hotspot_shared_users: 'Mapped[Optional[int]]' = mapped_column(Integer, nullable = True)
    hotspot_rate_limit: 'Mapped[Optional[str]]' = mapped_column(String(255), nullable = True)
    usermanager_customer: 'Mapped[Optional[str]]' = mapped_column(String(100), nullable = True)
    usermanager_profile: 'Mapped[Optional[str]]' = mapped_column(String(100), nullable = True)
    usermanager_shared_users: 'Mapped[Optional[int]]' = mapped_column(Integer, nullable = True)
    validity_value: 'Mapped[Optional[float]]' = mapped_column(Float, nullable = True)
    validity_unit: 'Mapped[Optional[str]]' = mapped_column(String(20), nullable = True)
    time_value: 'Mapped[Optional[float]]' = mapped_column(Float, nullable = True)
    download_value: 'Mapped[Optional[float]]' = mapped_column(Float, nullable = True)
    download_unit: 'Mapped[Optional[str]]' = mapped_column(String(20), nullable = True)
    commission_enabled: 'Mapped[Optional[bool]]' = mapped_column(Boolean, nullable = True)
    commission_value: 'Mapped[Optional[float]]' = mapped_column(Float, nullable = True)
    sale_price: 'Mapped[Optional[float]]' = mapped_column(Float, nullable = True)
    template_price: 'Mapped[Optional[float]]' = mapped_column(Float, nullable = True)
    billing_method: 'Mapped[Optional[str]]' = mapped_column(String(20), nullable = True)
    permissions_enabled: 'Mapped[Optional[bool]]' = mapped_column(Boolean, nullable = True)
    perm_save_time_on_disconnect: 'Mapped[Optional[bool]]' = mapped_column(Boolean, nullable = True)
    perm_save_usage_on_disconnect: 'Mapped[Optional[bool]]' = mapped_column(Boolean, nullable = True)
    perm_save_sessions: 'Mapped[Optional[bool]]' = mapped_column(Boolean, nullable = True)
    perm_days_only: 'Mapped[Optional[bool]]' = mapped_column(Boolean, nullable = True)
    perm_start_on_login: 'Mapped[Optional[bool]]' = mapped_column(Boolean, nullable = True)
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    router: 'Mapped[Optional[RouterORM]]' = relationship(back_populates = 'plans')
    batches: "Mapped[list['BatchORM']]" = relationship(back_populates = 'plan', cascade = 'all, delete-orphan')


class BatchORM(Base):
    '''جدول الدفعات المخزنة.

    الدفعة هي مجموعة vouchers مرتبطة براوتر وباقة.
    تُستخدم في UI لعرض "آخر الدفعات" والتنقل لصفحات التفعيل/الطباعة.
    '''
    __tablename__ = 'batches'
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    router_uid: 'Mapped[Optional[str]]' = mapped_column(String(255), nullable = True, index = True)
    plan_id: 'Mapped[int]' = mapped_column(ForeignKey('plans.id', ondelete = 'CASCADE'), nullable = False, index = True)
    count: 'Mapped[int]' = mapped_column(Integer, nullable = False)
    batch_number: 'Mapped[int | None]' = mapped_column(Integer, nullable = True, index = True)
    prefix: 'Mapped[str]' = mapped_column(String(30), default = '', nullable = False)
    code_length: 'Mapped[int]' = mapped_column(Integer, nullable = False, default = 8)
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    archived: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False, index = True)
    generation_options: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '{}')
    provisioning_mode: 'Mapped[str]' = mapped_column(String(24), nullable = False, default = 'immediate', index = True)
    deferred_status: 'Mapped[str | None]' = mapped_column(String(32), nullable = True, index = True)
    deferred_created_at: 'Mapped[datetime | None]' = mapped_column(DateTime, nullable = True)
    provisioned_at: 'Mapped[datetime | None]' = mapped_column(DateTime, nullable = True)
    activation_attempts: 'Mapped[int]' = mapped_column(Integer, nullable = False, default = 0)
    last_activation_error: 'Mapped[str | None]' = mapped_column(Text, nullable = True)
    router: 'Mapped[RouterORM]' = relationship(back_populates = 'batches')
    plan: 'Mapped[PlanORM]' = relationship(back_populates = 'batches')
    vouchers: "Mapped[list['VoucherORM']]" = relationship(back_populates = 'batch', cascade = 'all, delete-orphan')


class VoucherORM(Base):
    '''جدول الـ vouchers المخزنة.

    كل Voucher = username/password ضمن دفعة معينة.
    تظهر في UI ضمن الدفعات، وتُستخدم عند التفعيل (Provision) وعند التصدير/الطباعة.
    '''
    __tablename__ = 'vouchers'
    __table_args__ = (UniqueConstraint('username', name = 'uq_vouchers_username'), Index('idx_vouchers_batch_serial_id', 'batch_id', 'serial_number', 'id'), Index('idx_vouchers_batch_status_serial_id', 'batch_id', 'status', 'serial_number', 'id'), Index('idx_vouchers_batch_archived_serial_id', 'batch_id', 'archived', 'serial_number', 'id'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    batch_id: 'Mapped[int]' = mapped_column(ForeignKey('batches.id', ondelete = 'CASCADE'), nullable = False, index = True)
    username: 'Mapped[str]' = mapped_column(String(128), nullable = False)
    password: 'Mapped[str]' = mapped_column(Text, nullable = False)
    serial_number: 'Mapped[int | None]' = mapped_column(Integer, nullable = True, index = True)
    remote_id: 'Mapped[str | None]' = mapped_column(String(64), nullable = True, index = True)
    status: 'Mapped[str]' = mapped_column(String(30), nullable = False, default = 'NEW')
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    archived: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False, index = True)
    present: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = True, index = True)
    used_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    uptime_used_seconds: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    raw_json: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '{}')
    batch: 'Mapped[BatchORM]' = relationship(back_populates = 'vouchers')


class UrgentBatchORM(Base):
    '''Local opt-in marker for a batch exposed by the urgent-cards service.

    The marker deliberately stores only the batch identity.  Router, plan and
    voucher data are always read through the live batch relationships so edits
    made from Manage Cards are reflected without copying stale credentials.
    '''
    __tablename__ = 'urgent_batches'
    batch_id: 'Mapped[int]' = mapped_column(ForeignKey('batches.id', ondelete = 'CASCADE'), primary_key = True)
    added_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False, index = True)


class UrgentCardSaleORM(Base):
    '''One durable local sold marker for an urgently dispensed voucher.'''
    __tablename__ = 'urgent_card_sales'
    voucher_id: 'Mapped[int]' = mapped_column(ForeignKey('vouchers.id', ondelete = 'CASCADE'), primary_key = True)
    sold_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False, index = True)


class SyncedUmUserORM(Base):
    '''Snapshot لمستخدمي User Manager الذين تمّت مزامنتهم من الراوتر.

    الهدف من هذا الجدول:
    - تخزين نسخة محلية "للقاعدة" لعرضها في تبويبات (جميع الكروت / المنتهية) بدون استعلامات مباشرة من الراوتر.
    - الاحتفاظ بـ raw_json حتى نستطيع لاحقاً إجراء عمليات وتحليلات إضافية بدون إعادة مزامنة.
    '''
    __tablename__ = 'synced_um_users'
    __table_args__ = (Index('idx_synced_um_users_router_created_at', 'router_id', 'created_at'), Index('idx_synced_um_users_router_archived_id', 'router_id', 'archived', 'id'), Index('idx_synced_um_users_router_expired_archived_id', 'router_id', 'expired', 'archived', 'id'), Index('idx_synced_um_users_router_profile_id', 'router_id', 'profile', 'id'), Index('idx_synced_um_users_router_username_id', 'router_id', 'username', 'id'), Index('idx_synced_um_users_router_uid_username', 'router_uid', 'username'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True, index = True)
    remote_id: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    customer: 'Mapped[str | None]' = mapped_column(String(128), nullable = True)
    username: 'Mapped[str]' = mapped_column(String(128), nullable = False, index = True)
    disabled: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False)
    expired: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False, index = True)
    archived: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False, index = True)
    profile: 'Mapped[str | None]' = mapped_column(String(128), nullable = True)
    used_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    limit_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    uptime_used_seconds: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    uptime_limit_seconds: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    raw_json: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '{}')
    created_at: 'Mapped[datetime | None]' = mapped_column(DateTime, nullable = True)
    synced_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)


class SyncedUmAddUsernameORM(Base):
    '''Compact User Manager username index used only by add-card guards.

    Login synchronization needs the current usernames to prevent duplicates;
    copying every User Manager field into ``synced_um_users`` at that point is
    unnecessarily expensive on large Windows databases.  The richer snapshot
    table remains the source for Manage Cards and reporting views.
    '''
    __tablename__ = 'synced_um_add_usernames'
    __table_args__ = (UniqueConstraint('router_id', 'username', name = 'uq_synced_um_add_usernames_router_username'), Index('idx_synced_um_add_usernames_router_uid_username', 'router_uid', 'username'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True)
    username: 'Mapped[str]' = mapped_column(String(128), nullable = False)
    synced_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)


class PendingUmApiSnapshotORM(Base):
    '''Latest verified API response, consumed only when card details are opened.'''
    __tablename__ = 'pending_um_api_snapshots'
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), primary_key = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True)
    rows_json: 'Mapped[str]' = mapped_column(Text, nullable = False)
    synced_at: 'Mapped[datetime]' = mapped_column(DateTime, nullable = False)


class DeletedUmUserTombstoneORM(Base):
    '''Names deleted by MKCards but still present in an older downloaded UM DB.

    Selected-card deletion paths physically remove current ``synced_um_users``
    and voucher rows. This small marker prevents the immutable local RouterOS
    snapshot from temporarily resurrecting the same card. Expired-maintenance
    deletion instead archives its synchronized row. A later snapshot sync
    removes the marker once that snapshot no longer contains the username.
    '''
    __tablename__ = 'deleted_um_user_tombstones'
    __table_args__ = (UniqueConstraint('router_id', 'username', name = 'uq_deleted_um_user_tombstones_router_username'), Index('idx_deleted_um_user_tombstones_router_username', 'router_id', 'username'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    username: 'Mapped[str]' = mapped_column(String(128), nullable = False, index = True)
    deleted_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)


class SyncedUmSessionORM(Base):
    '''Snapshot لجلسات User Manager التي تمّت مزامنتها من الراوتر.'''
    __tablename__ = 'synced_um_sessions'
    __table_args__ = (Index('idx_synced_um_sessions_router_id_id', 'router_id', 'id'), Index('idx_synced_um_sessions_router_username_id', 'router_id', 'username', 'id'), Index('idx_synced_um_sessions_router_remote_id', 'router_id', 'remote_id'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True, index = True)
    remote_id: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    username: 'Mapped[str | None]' = mapped_column(String(128), nullable = True, index = True)
    from_time: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    till_time: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    uptime: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    download_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    upload_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    address: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    mac_address: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    raw_json: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '{}')
    synced_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)


class SyncedUmMetaORM(Base):
    '''بيانات تعريف المزامنة (آخر وقت مزامنة) حتى لو كانت النتائج فارغة.'''
    __tablename__ = 'synced_um_meta'
    __table_args__ = (UniqueConstraint('router_id', name = 'uq_synced_um_meta_router_id'), Index('idx_synced_um_meta_router_uid', 'router_uid'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True)
    last_sync_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    users_count: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    sessions_count: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)


class SyncedHotspotUserORM(Base):
    '''Snapshot وأرشيف دائم مستقل لمستخدمي Hotspot المحليين.

    لا تُحذف الصفوف التي تختفي من الراوتر؛ بل تتحول إلى ``archived`` حتى
    تبقى كروت الراوتر السابقة ظاهرة بعد حذف الكروت المنتهية.  ويمنع المفتاح
    الفريد تكرار المستخدم نفسه ضمن الراوتر عند كل مزامنة.
    '''
    __tablename__ = 'synced_hotspot_users'
    __table_args__ = (Index('uq_synced_hotspot_users_router_username', 'router_id', 'username', unique = True), Index('idx_synced_hotspot_users_router_username', 'router_id', 'username'), Index('idx_synced_hotspot_users_router_uid_username', 'router_uid', 'username'), Index('idx_synced_hotspot_users_router_archived_id', 'router_id', 'archived', 'id'), Index('idx_synced_hotspot_users_router_expired_archived_id', 'router_id', 'expired', 'archived', 'id'), Index('idx_synced_hotspot_users_router_profile_id', 'router_id', 'profile', 'id'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True, index = True)
    remote_id: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    username: 'Mapped[str]' = mapped_column(String(128), nullable = False, index = True)
    disabled: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False)
    expired: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False, index = True)
    archived: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False, index = True)
    profile: 'Mapped[str | None]' = mapped_column(String(128), nullable = True)
    used_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    limit_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    uptime_used_seconds: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    uptime_limit_seconds: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    raw_json: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '{}')
    created_at: 'Mapped[datetime | None]' = mapped_column(DateTime, nullable = True)
    synced_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)


class SyncedHotspotMetaORM(Base):
    '''حالة آخر مزامنة Hotspot ناجحة، مستقلة كلياً عن User Manager.'''
    __tablename__ = 'synced_hotspot_meta'
    __table_args__ = (UniqueConstraint('router_id', name = 'uq_synced_hotspot_meta_router_id'), Index('idx_synced_hotspot_meta_router_uid', 'router_uid'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True)
    last_sync_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    users_count: 'Mapped[int]' = mapped_column(Integer, nullable = False, default = 0)


class UmCardLedgerORM(Base):
    '''سجل دائم (Ledger) لكروت/مستخدمين User Manager لغايات الحسابات.

    الهدف من هذا الجدول:
    - حفظ "المبيعات" والكروت المنتهية بشكل دائم بدون تكرار عند كل مزامنة.
    - إبقاء سجل الحسابات حتى لو تم حذف الكروت من الراوتر أو من جدول snapshot المحلي.

    كل سجل يمثل (router_id + username) بشكل فريد أثناء ارتباطه براوتر محلي،
    مع الاحتفاظ أيضاً بـ `router_uid` كهوية مستقرة لإعادة الربط إذا حُذف
    الراوتر محلياً ثم أُضيف من جديد.
    '''
    __tablename__ = 'um_cards_ledger'
    __table_args__ = (UniqueConstraint('router_id', 'username', name = 'uq_um_cards_ledger_router_username'), Index('idx_um_cards_ledger_router_uid', 'router_uid'), Index('idx_um_cards_ledger_router_present_expired_id', 'router_id', 'present', 'expired', 'id'), Index('idx_um_cards_ledger_router_uid_present_expired_id', 'router_uid', 'present', 'expired', 'id'), Index('idx_um_cards_ledger_router_profile_id', 'router_id', 'profile', 'id'), Index('idx_um_cards_ledger_router_last_synced_id', 'router_id', 'last_synced_at', 'id'), Index('idx_um_cards_ledger_router_first_synced_id', 'router_id', 'first_synced_at', 'id'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int | None]' = mapped_column(ForeignKey('routers.id', ondelete = 'SET NULL'), nullable = True, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True)
    remote_id: 'Mapped[str | None]' = mapped_column(String(64), nullable = True)
    customer: 'Mapped[str | None]' = mapped_column(String(128), nullable = True)
    username: 'Mapped[str]' = mapped_column(String(128), nullable = False, index = True)
    disabled: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False)
    expired: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = False, index = True)
    profile: 'Mapped[str | None]' = mapped_column(String(128), nullable = True)
    used_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    limit_bytes: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    uptime_used_seconds: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    uptime_limit_seconds: 'Mapped[int | None]' = mapped_column(Integer, nullable = True)
    raw_json: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '{}')
    first_synced_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    last_synced_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    present: 'Mapped[bool]' = mapped_column(Boolean, nullable = False, default = True, index = True)


class UmActivationTaskORM(Base):
    '''سجل تتبع مهام تفعيل دفعات User Manager عبر Scheduler.'''
    __tablename__ = 'um_activation_tasks'
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int]' = mapped_column(ForeignKey('routers.id', ondelete = 'CASCADE'), nullable = False, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True, index = True)
    plan_id: 'Mapped[int | None]' = mapped_column(ForeignKey('plans.id', ondelete = 'SET NULL'), nullable = True, index = True)
    batch_id: 'Mapped[int | None]' = mapped_column(ForeignKey('batches.id', ondelete = 'SET NULL'), nullable = True, index = True)
    profile_name: 'Mapped[str | None]' = mapped_column(String(128), nullable = True)
    scheduler_names: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '[]')
    script_names: 'Mapped[str]' = mapped_column(Text, nullable = False, default = '[]')
    status: 'Mapped[str]' = mapped_column(String(32), nullable = False, default = 'scheduled', index = True)
    activated_count: 'Mapped[int]' = mapped_column(Integer, nullable = False, default = 0)
    total_count: 'Mapped[int]' = mapped_column(Integer, nullable = False, default = 0)
    detail: 'Mapped[str | None]' = mapped_column(Text, nullable = True)
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False, index = True)
    last_checked_at: 'Mapped[datetime | None]' = mapped_column(DateTime, nullable = True)
    finished_at: 'Mapped[datetime | None]' = mapped_column(DateTime, nullable = True)


class ExpenseORM(Base):
    '''دفتر مصروفات محلي بسيط مرتبط اختيارياً بالراوتر المحدد.'''
    __tablename__ = 'expenses'
    __table_args__ = (Index('idx_expenses_date_id', 'expense_date', 'id'), Index('idx_expenses_router_date_id', 'router_id', 'expense_date', 'id'), Index('idx_expenses_category_date_id', 'category', 'expense_date', 'id'))
    id: 'Mapped[int]' = mapped_column(Integer, primary_key = True, autoincrement = True)
    router_id: 'Mapped[int | None]' = mapped_column(ForeignKey('routers.id', ondelete = 'SET NULL'), nullable = True, index = True)
    router_uid: 'Mapped[str | None]' = mapped_column(String(255), nullable = True, index = True)
    expense_date: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False)
    category: 'Mapped[str]' = mapped_column(String(80), nullable = False, default = 'general', index = True)
    description: 'Mapped[str]' = mapped_column(String(255), nullable = False, default = '')
    amount: 'Mapped[float]' = mapped_column(Float, nullable = False, default = 0)
    payment_method: 'Mapped[str]' = mapped_column(String(60), nullable = False, default = 'cash')
    notes: 'Mapped[str | None]' = mapped_column(Text, nullable = True)
    created_at: 'Mapped[datetime]' = mapped_column(DateTime, default = _utcnow_naive, nullable = False, index = True)

