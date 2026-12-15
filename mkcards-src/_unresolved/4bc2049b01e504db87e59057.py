# Source Generated with Decompyle++
# File: 4bc2049b01e504db87e59057.pyc (Python 3.12)

'''
تهيئة قاعدة البيانات (SQLAlchemy + SQLite).

`Database` مسؤول عن:
- إنشاء الـ Engine و Session factory.
- إنشاء الجداول عبر `Base.metadata.create_all`.
- تطبيق ترحيلات بسيطة (Light migrations) عند الحاجة.
'''
from __future__ import annotations
import ipaddress
import logging
import sqlite3
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from sqlalchemy import event, inspect, select, text
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker
from mkcards.infra.storage.models import Base, RouterConnectionProfileORM, RouterORM
DATABASE_SCHEMA_VERSION = 3

class Database:
    '''غلاف حول SQLAlchemy Engine/SessionFactory.'''
    
    def __init__(self = None, *, db_path):
        self._db_path = db_path
        self._db_existed_at_startup = db_path.exists()
        self._migration_backup_path = None
        self._engine = self._create_engine(db_path)
        self._session_factory = sessionmaker(self._engine, expire_on_commit = False)

    engine = (lambda self = None: self._engine)()
    db_path = (lambda self = None: self._db_path)()
    session_factory = (lambda self: self._session_factory)()
    
    def create_all(self = None):
        '''إنشاء الجداول ثم تطبيق ترحيلات خفيفة لتوافق الإصدارات.'''
        stored_schema_version = self._read_schema_version()
        schema_is_current = stored_schema_version == DATABASE_SCHEMA_VERSION
        if not self._light_migrations_required():
            self._light_migrations_required()
            if self._db_existed_at_startup:
                self._db_existed_at_startup
                if self._db_path.is_file():
                    self._db_path.is_file()
        migration_required = not schema_is_current
        if migration_required:
            self._backup_existing_database_before_migration()
        Base.metadata.create_all(self._engine)
        if not migration_required or schema_is_current:
            self._apply_light_migrations()
            self._write_schema_version(DATABASE_SCHEMA_VERSION)
            return None

    
    def _read_schema_version(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _write_schema_version(self = None, version = None):
        normalized = max(0, int(version))
        conn = self._engine.begin()
        conn.exec_driver_sql(f'''PRAGMA user_version = {normalized}''')
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _light_migrations_required(self = None):
        '''Return True only when an existing database needs schema-changing migrations.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _backfill_router_connection_profiles(self = None):
        '''نقل نقطة الاتصال القديمة مرة واحدة إلى جدول الطرق الجديد.'''
        inspector = inspect(self._engine)
        tables = set(inspector.get_table_names())
        if 'routers' not in tables or 'router_connection_profiles' not in tables:
            return None
        session = self._session_factory()
        routers = session.execute(select(RouterORM).order_by(RouterORM.id.asc())).scalars().all()
    # WARNING: Decompyle incomplete

    
    def _backup_existing_database_before_migration(self = None):
        '''إنشاء نسخة SQLite احتياطية قبل أي ترحيل محلي محتمل.'''
        pass
    # WARNING: Decompyle incomplete

    _create_engine = (lambda db_path = None: db_path.parent.mkdir(parents = True, exist_ok = True)resolved = db_path.resolve()url = f'''sqlite+pysqlite:///{resolved.as_posix()}'''engine = create_engine(url, future = True, connect_args = {
'timeout': 120,
'check_same_thread': False })_configure_sqlite = (lambda dbapi_connection = None, _connection_record = None: cursor = None# WARNING: Decompyle incomplete
)()
        return engine
)()
    _plan_payload_columns = (lambda : ('name', 'auth_mode', 'hotspot_user_profile', 'hotspot_server_profile', 'hotspot_shared_users', 'hotspot_rate_limit', 'usermanager_customer', 'usermanager_profile', 'usermanager_shared_users', 'validity_value', 'validity_unit', 'time_value', 'download_value', 'download_unit', 'commission_enabled', 'commission_value', 'sale_price', 'template_price', 'billing_method', 'permissions_enabled', 'perm_save_time_on_disconnect', 'perm_save_usage_on_disconnect', 'perm_save_sessions', 'perm_days_only', 'perm_start_on_login', 'created_at'))()
    
    def _migrate_plans_to_router_scope(self = None):
        '''إعادة بناء جدول plans ليصبح مرتبطاً براوتر محدد بدل كونه جدولاً عاماً.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _repair_batches_plan_foreign_key(self = None):
        '''إصلاح قواعد SQLite التي بقي فيها FK جدول batches يشير إلى جدول plans القديم.'''
        inspector = inspect(self._engine)
        tables = set(inspector.get_table_names())
        if 'plans' not in tables or 'batches' not in tables:
            return None
    # WARNING: Decompyle incomplete

    
    def _repair_um_activation_tasks_foreign_keys(self = None):
        '''إصلاح قواعد SQLite التي بقي فيها FK جدول um_activation_tasks يشير إلى plans القديم.'''
        inspector = inspect(self._engine)
        tables = set(inspector.get_table_names())
        required_tables = {
            'plans',
            'batches',
            'routers',
            'um_activation_tasks'}
        if not required_tables.issubset(tables):
            return None
    # WARNING: Decompyle incomplete

    
    def _cleanup_orphan_router_scope_rows(self = None):
        '''حذف السجلات المحلية اليتيمة التي تشير إلى router_id لم يعد موجوداً.

        هذه السجلات تظهر عادةً بعد دمج/حذف راوترات قديمة في نسخ سابقة مع تعطيل
        الـ FK أثناء بعض عمليات الترحيل. إبقاؤها يسبب التباساً في التقارير
        والحسابات ويزيد حجم البيانات بدون فائدة.
        '''
        inspector = inspect(self._engine)
        tables = set(inspector.get_table_names())
        if 'routers' not in tables:
            return None
        router_scoped_tables = ('plans', 'batches', 'synced_hotspot_users', 'synced_hotspot_meta', 'synced_um_add_usernames', 'synced_um_users', 'synced_um_sessions', 'synced_um_meta', 'um_cards_ledger', 'um_activation_tasks')
        conn = self._engine.begin()
    # WARNING: Decompyle incomplete

    
    def _migrate_um_cards_ledger_router_uid_support(self = None):
        '''إعادة بناء ledger لدعم router_uid وفصل السجل عن الراوتر عند الحذف.'''
        inspector = inspect(self._engine)
        tables = set(inspector.get_table_names())
        if 'um_cards_ledger' not in tables:
            return None
    # WARNING: Decompyle incomplete

    
    def _migrate_router_uid_scoped_columns(self = None):
        '''إضافة/تعبئة router_uid في الجداول المرتبطة بالراوتر لربطها بالسيريال.'''
        inspector = inspect(self._engine)
        tables = set(inspector.get_table_names())
        if 'routers' not in tables:
            return None
        router_uid_tables = {
            'plans': ('CREATE INDEX IF NOT EXISTS idx_plans_router_uid ON plans(router_uid)',),
            'batches': ('CREATE INDEX IF NOT EXISTS idx_batches_router_uid ON batches(router_uid)',),
            'synced_hotspot_users': ('CREATE INDEX IF NOT EXISTS idx_synced_hotspot_users_router_uid ON synced_hotspot_users(router_uid)',),
            'synced_hotspot_meta': ('CREATE INDEX IF NOT EXISTS idx_synced_hotspot_meta_router_uid ON synced_hotspot_meta(router_uid)',),
            'synced_um_users': ('CREATE INDEX IF NOT EXISTS idx_synced_um_users_router_uid ON synced_um_users(router_uid)',),
            'synced_um_add_usernames': ('CREATE INDEX IF NOT EXISTS idx_synced_um_add_usernames_router_uid_username ON synced_um_add_usernames(router_uid, username)',),
            'synced_um_sessions': ('CREATE INDEX IF NOT EXISTS idx_synced_um_sessions_router_uid ON synced_um_sessions(router_uid)',),
            'synced_um_meta': ('CREATE INDEX IF NOT EXISTS idx_synced_um_meta_router_uid ON synced_um_meta(router_uid)',),
            'um_activation_tasks': ('CREATE INDEX IF NOT EXISTS idx_um_activation_tasks_router_uid ON um_activation_tasks(router_uid)',),
            'um_cards_ledger': ('CREATE INDEX IF NOT EXISTS idx_um_cards_ledger_router_uid ON um_cards_ledger(router_uid)',) }
        conn = self._engine.begin()
    # WARNING: Decompyle incomplete

    
    def _backfill_batch_numbers(self = None):
        '''تعبئة رقم دفعة ظاهر ومتسلسل لكل راوتر في قواعد البيانات القديمة.'''
        inspector = inspect(self._engine)
        if 'batches' not in set(inspector.get_table_names()):
            return None
    # WARNING: Decompyle incomplete

    
    def _apply_light_migrations(self = None):
        '''ترحيلات خفيفة بدون Alembic (إضافة أعمدة جديدة عند غيابها).'''
        inspector = inspect(self._engine)
        tables = set(inspector.get_table_names())
        conn = self._engine.begin()
        if 'batches' in tables:
            conn.execute(text('CREATE INDEX IF NOT EXISTS idx_batches_router_id ON batches(router_id)'))
            conn.execute(text('CREATE INDEX IF NOT EXISTS idx_batches_plan_id ON batches(plan_id)'))
        if 'vouchers' in tables:
            conn.execute(text('CREATE INDEX IF NOT EXISTS idx_vouchers_batch_id ON vouchers(batch_id)'))
        None(None, None)
        if 'plans' not in tables and 'routers' not in tables:
            return None
    # WARNING: Decompyle incomplete


