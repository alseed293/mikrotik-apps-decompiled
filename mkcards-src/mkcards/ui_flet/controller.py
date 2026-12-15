# Source Generated with Decompyle++
# File: controller.pyc (Python 3.12)

'''
المتحكم الرئيسي لواجهة Flet (AppController).

هذا الملف يجمع بين:
- تحميل الإعدادات + إنشاء قاعدة البيانات
- استدعاء حالات الاستخدام (CreateBatch/ProvisionBatch/RenderBatchPdf)
- إدارة حالة الواجهة (AppState) والتنقل والثيم واللغة

كيف تُبنى الواجهات في هذا المشروع؟
- ملفات الواجهات موجودة في `mkcards/ui_flet/views/` وكل شاشة تُبنى بدالة `build_*` تُرجع `ft.Control`.
- الـ Controller يُمرَّر لتلك الدوال حتى تستطيع:
  - قراءة البيانات (`list_routers/list_plans/...`)
  - تنفيذ الأوامر (`create_batch/render_batch_pdf/...`)
  - التحكم بالانتقال والثيم واللغة عبر تعديل `self.state` ثم استدعاء `rebuild()`.
- دالة `rebuild()` هي نقطة التجميع: تضبط إعدادات الصفحة (Theme/RTL/AppBar) ثم تستبدل `page.controls`
  بالجذر المناسب حسب `state.screen` (splash/login/main) وأخيراً `page.update()`.
'''
from __future__ import annotations
import asyncio
import base64
import copy
import hashlib
import ipaddress
import importlib.util as importlib
import inspect
import json
import logging
import math
import os
import re
import secrets
import shutil
import socket
import ssl
import sqlite3
import sys
import threading
import time
import traceback
import unicodedata
import urllib.parse as urllib
import zipfile
from contextlib import contextmanager, nullcontext, suppress
from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Callable, Mapping, TypeVar
import flet as ft
from routeros_api import exceptions as ros_exceptions
from sqlalchemy import Float, String, Text, and_, case, cast, delete, exists, func, or_, select, update
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from sqlalchemy.exc import OperationalError
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.android_security_bridge import request_close_android_application
from mkcards.application.change_batch_passwords import BatchPasswordMode, DEFAULT_PASSWORD_ALPHABET, build_batch_password_values, infer_batch_password_mode, normalize_batch_password_mode
from mkcards.application.change_batch_username_edges import BatchUsernameEdge, build_batch_username_edge_values, normalize_batch_username_edge, normalize_replacement_digits
from mkcards.application.create_batch import CreateBatch, CreateBatchRequest, CreateBatchResult
from mkcards.application.import_vouchers_excel import ExcelCardType, ImportVoucherBatch, ImportVoucherBatchRequest, ImportVoucherBatchResult, MAX_CARDS_PER_IMPORTED_BATCH, MAX_AUTO_REPAIR_DUPLICATES, ParsedVoucherExcel, VoucherExcelAnalysis, analyze_external_um_repair_excel, analyze_voucher_excel, parse_external_um_repair_excel, parse_voucher_excel, repair_voucher_excel_duplicates
from mkcards.application.expired_um_delete import merge_expired_um_missing_ids, partition_expired_um_saved_ids
from mkcards.application.platform_device_service import PlatformDeviceService
from mkcards.application.platform_document_service import PlatformDocumentService
from mkcards.application.platform_link_service import PlatformLinkService
from mkcards.application.platform_security_service import PlatformSecurityService
from mkcards.application.provision_batch import ProvisionBatch, ProvisionBatchRequest
from mkcards.application.render_batch_pdf import RenderBatchPdf, RenderBatchPdfRequest
from mkcards.config import AppConfig
from mkcards.client_integration.mikrocards_client_api import MikroCardsClientAPI, clear_active_request_proof, client_api_transport_security_error, configure_active_request_proof
from mkcards.client_integration.client_file_transport import is_local_client_api_base_url
from mkcards.client_integration.cloud_file_transport import CloudFileTransport
from mkcards.domain.entities import Batch, Plan, Router, RouterConnectionProfile, Voucher
from mkcards.domain.enums import AuthMode, VoucherStatus
from mkcards.infra.access_policy import AccessPolicy, AdminContact, CardAddManifest, FEATURE_REGISTRY, FreeModeDisabled, PolicyDenied, PolicyUnavailable, QuotaExceeded, UsageReportQuotaRecord
from mkcards.infra.free_quota_ledger import FreeQuotaLedger, FreeQuotaOperationConflict
from mkcards.infra.client_api_access import ClientApiAdminContact, ClientApiAccountProfile, ClientApiAccessError, ClientApiAccessGate, ClientApiCloudRouterDetails, ClientApiFeedbackItem, ClientApiHeartbeatTemporaryError, ClientApiPurchaseRequestItem, ClientApiRenewalInvoiceItem, ClientApiSession, ClientApiSessionExpiredError, ClientApiSettings
from mkcards.infra.mikrotik.usermanager_incremental import enrich_v7_user_rows, fetch_counted_user_rows, normalize_user_remote_id, validated_user_ids
from mkcards.infra.mikrotik.cloud_router_config import CloudRouterConfigurationError, CloudRouterServicePorts, CloudRouterServicePortsRequired, CloudRouterTunnelPendingError, CloudRouterTunnelSettings, configure_mkcards_cloud_router, discover_mkcards_cloud_router_service_ports, verify_mkcards_cloud_endpoint
from mkcards.infra.app_updates import AppUpdateInfo, compare_versions, current_version_code, evaluate_app_update, normalize_platform
from mkcards.infra.android_app_updater import AndroidAppUpdateDownloadError, AndroidAppUpdateError, AndroidAppUpdateIntegrityError, android_update_cache_dir, download_android_update_apk, launch_android_apk_installer
from mkcards.infra.android_background_operation import ANDROID_OPERATION_NOTIFICATIONS_SETTING_KEY, android_background_protected, begin_android_background_operation, configure_android_operation_notifications
from mkcards.infra.windows_app_updater import WindowsAppUpdateError, WindowsAppUpdateIntegrityError, download_windows_update_installer, launch_windows_update_installer, windows_update_cache_dir

try:
    from mkcards.infra.client_api_access import is_client_api_profile_access_denied, is_client_api_profile_account_missing
    from mkcards.infra.mikrotik.backends.hotspot_local import HotspotLocalBackend
    from mkcards.infra.mikrotik.backends.usermanager import UserManagerBackend, UserManagerStorageLowError
    from mkcards.infra.mikrotik.hotspot_mac_block import HotspotMacBlockResult, HotspotIpBindingRow, HotspotSessionServerNotFoundError, add_hotspot_ip_binding as _add_hotspot_ip_binding, block_hotspot_session_mac, list_hotspot_ip_bindings, list_hotspot_server_names, remove_hotspot_ip_binding as _remove_hotspot_ip_binding, set_hotspot_ip_binding_enabled as _set_hotspot_ip_binding_enabled, update_hotspot_ip_binding as _update_hotspot_ip_binding
    from mkcards.infra.mikrotik.hotspot_plan_sync import delete_hotspot_plan_profile, fetch_hotspot_plan_profiles, sync_hotspot_plan_profile
    from mkcards.infra.mikrotik.hotspot_login import normalize_hotspot_login_url, resolve_hotspot_login_address
    from mkcards.infra.mikrotik.hotspot_user_sync import fetch_hotspot_users
    from mkcards.infra.mikrotik.hotspot_maintenance import HotspotMaintenancePreflightError, build_hotspot_disable_plan
    from mkcards.infra.mikrotik.radius_config import ensure_hotspot_radius
    from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions, build_routeros_status_wrapped_source, cleanup_mkcards_expired_rebuild_runtime, extract_routeros_add_result_id, is_routeros_connection_error, run_routeros_script_with_scheduler_fallback
    from mkcards.infra.mikrotik.routeros_version import detect_routeros_version, parse_routeros_version
    from mkcards.infra.mikrotik.usermanager_strategies import ROUTEROS_6_48_STRATEGY, ROUTEROS_6_49_STRATEGY, ROUTEROS_7_20_7_STRATEGY, run_change_plan_route, tune_cycle_env, tune_delete_env, tune_safe_activation_env
    from mkcards.infra.mikrotik.usermanager_compat import UM_BASE_CANDIDATES, is_no_such_command_error, is_root_usermanager_base, preferred_um_base_candidates, resolve_usermanager_base, try_get_rows as _try_get_rows, um_path
    from mkcards.infra.mikrotik.usermanager_profile_config import ensure_usermanager_profile_settings
    from mkcards.infra.mikrotik.usermanager_profile_config import _format_interval_seconds, _plan_time_seconds, _plan_validity_seconds
    from mkcards.infra.mikrotik.usermanager_profiles import _parse_bytes, _parse_routeros_interval_seconds, fetch_usermanager_profiles
    from mkcards.infra.mikrotik.usermanager_v6_snapshot import load_v6_snapshot_created_by_username, load_v6_snapshot_selected_session_usage, load_v6_snapshot_userprofile_created_by_username
    from mkcards.infra.mikrotik.usermanager_v7_snapshot import local_snapshot_acquired_at, load_local_snapshot_source, load_local_snapshot_sessions_page, list_local_snapshot_session_address_prefixes, list_local_snapshot_session_device_ids, sum_local_snapshot_sessions_bytes, load_local_snapshot_sync_data, load_local_snapshot_user_count, load_local_snapshot_users_page, is_local_snapshot_unreadable, load_snapshot_sync_data_from_source, resolve_usermanager_database_path, resolve_snapshot_source
    from mkcards.infra.platform_device import build_platform_device_service
    from mkcards.infra.platform_document import build_platform_document_service
    from mkcards.infra.platform_link import build_platform_link_service
    from mkcards.infra.platform_security import AndroidPlatformSecurityAdapter
    from mkcards.infra.rendering.pdf_output_preferences import DEFAULT_PDF_FONT_FAMILY, PDF_OUTPUT_SETTINGS_KEY, downloaded_pdf_font_path, get_pdf_font_definition, is_pdf_font_available, normalize_pdf_output_preferences
    from mkcards.infra.rendering.reportlab_renderer import ReportlabCardRenderer
    from mkcards.infra.storage.db import Database
    from mkcards.infra.storage.cloud_router_profiles import find_cloud_router_profile_by_endpoint, get_cloud_router_profile, save_cloud_router_profile
    from mkcards.infra.storage.cloud_router_service_ports import get_cloud_router_service_ports, save_cloud_router_service_ports
    from mkcards.infra.storage.local_backup import BACKUP_EXTENSION
    from mkcards.infra.storage.models import BatchORM, CloudRouterProfileORM, DeletedUmUserTombstoneORM, PlanORM, RouterConnectionProfileORM, RouterORM, SyncedHotspotMetaORM, SyncedHotspotUserORM, SyncedUmAddUsernameORM, PendingUmApiSnapshotORM, SyncedUmSessionORM, SyncedUmMetaORM, SyncedUmUserORM, UmActivationTaskORM, UmCardLedgerORM, VoucherORM
    from mkcards.infra.storage.secret_store import SecretStore
    from mkcards.infra.storage.token_store import TokenStore
    from mkcards.infra.storage.um_accounting_ledger import UmAccountingNormalizationContext, build_synced_um_user_row, build_um_accounting_ledger_row, build_um_session_activity_index, decode_um_text, detach_um_accounting_ledger_rows, extract_accounting_profile_key, make_um_json_safe_mapping, normalize_um_accounting_user_row, rebind_um_accounting_ledger_rows, upsert_um_accounting_ledger_rows
    from mkcards.infra.storage.uow import SqlAlchemyUnitOfWork
    from mkcards.ports.voucher_backend import DeletionError, DeletionReport, ProvisioningError, ProvisioningReport
    from mkcards.ui_flet.i18n import t as tr, translated_notification_parameters
    from mkcards.ui_flet.country_dialing import COUNTRY_DIALING_CODE_SET, COUNTRY_DIALING_OPTIONS
    from mkcards.logging_setup import set_remote_error_reporter, setup_logging
    from mkcards.startup_diagnostics import mark_startup_stage
    from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ
    from mkcards.security.crypto import is_sealed_value, open_sealed_text
    from mkcards.security_runtime import RuntimeSecurityReport
    from mkcards.security_guard import SecurityGuardReport, SecurityIndicator, build_security_report, notify_admin as notify_security_guard_admin
    from mkcards.trust.action_guard import ActionGuard, GuardedAction, TrustViolation, router_operation, router_operation_state
    from mkcards.trust.module_gate import ModuleGate, ProtectedModuleSpec
    from mkcards.trust.orchestrator import TrustOrchestrator
    from mkcards.ui_flet.accounting_snapshot import AccountingSnapshot, accounting_snapshot_key, build_accounting_snapshot
    from mkcards.ui_flet.business_feature_controls import business_feature_button_binding
    from mkcards.ui_flet.layout_diagnostics import describe_flet_page_layout
    from mkcards.ui_flet.dashboard_snapshot import DashboardSnapshot, build_dashboard_snapshot, dashboard_snapshot_key
    from mkcards.ui_flet.navigation import NAV_ITEMS
    from mkcards.ui_flet.navigation_logger import compact_stack, nav_log_event, nav_log_exception, nav_log_perf, nav_logs_enabled, nav_monotonic_ms
    from mkcards.ui_flet.page_update_batch import PendingPageUpdates
    from mkcards.ui_flet.controller_pages import BackupsControllerMixin, CardDesignsControllerMixin, CustomerAuthControllerMixin, ExpenseEntry, ExpensesControllerMixin, FileActionsControllerMixin, HotspotControllerMixin, LoginControllerMixin, NavigationControllerMixin, NetwatchMonitoringControllerMixin, NetwatchTelegramControllerMixin, ProfileControllerMixin, UrgentCardsControllerMixin, UserManagerControllerMixin
    from mkcards.ui_flet.settings_store import load_settings, save_settings
    from mkcards.ui_flet.state import AppState
    from mkcards.ui_flet.startup_bootstrap import STARTUP_BG
    from mkcards.ui_flet.wallet_theme import WALLET_BG, WALLET_BG_ALT, WALLET_BLUE, WALLET_BLUE_DARK, WALLET_BORDER, WALLET_DARK_BG, WALLET_DARK_BORDER, WALLET_DARK_SURFACE, WALLET_DARK_SURFACE_HIGH, WALLET_DARK_SURFACE_SOFT, WALLET_GREEN, WALLET_MUTED, WALLET_NAVY, WALLET_PRIMARY, WALLET_READABLE_FONT_ASSET, WALLET_READABLE_FONT_FAMILY, WALLET_SURFACE, WALLET_SURFACE_SOFT, WALLET_TEXT_LINE_HEIGHT, readable_text_on, wallet_accent_blue, wallet_color_scheme, wallet_color_tokens, wallet_glow_shadow, wallet_primary_gradient, wallet_soft_shadow, wallet_text_style, wallet_text_theme
    T = TypeVar('T')
    if not ROUTEROS_6_48_STRATEGY.change_plan_snapshot:
        ROUTEROS_6_48_STRATEGY.change_plan_snapshot
    _LEGACY_V6_CHANGE_PLAN_SPEED_STAGE_SNAPSHOT = str('')
    _LEGACY_CHANGE_PLAN_CONTROLLER_UNSET = object()
    _LEGACY_CHANGE_PLAN_CONTROLLER_CLASSES: 'dict[str, object]' = { }
    _APP_UPDATE_CHECK_INTERVAL_S = 21600
    _APP_UPDATE_REMIND_LATER_S = 43200
    _GOOGLE_PLAY_APP_URL = 'https://play.google.com/store/apps/details?id=com.alqursan.mkcards'
    _VOUCHER_PASSWORD_UNREADABLE = '[unreadable]'
    _VOUCHER_PASSWORD_PURPOSE = 'db/voucher/password'
    _VOUCHER_PASSWORD_AAD = 'vouchers.password'
    _PROTECTED_RENDER_PAYLOAD_SPEC = ProtectedModuleSpec(module_id = 'r01', module_name = 'mkcards._protected.r1', fallback_module_name = 'mkcards.infra.rendering._r1_core', action = 'render.remote', scopes = ('render.remote',), require_session = True)
    
    def _decode_voucher_password_for_listing(raw_value = None, *, voucher_id):
        pass
    # WARNING: Decompyle incomplete

    _CLIENT_API_COUNTRY_CODES = COUNTRY_DIALING_OPTIONS
    _CLIENT_API_COUNTRY_CODE_SET = COUNTRY_DIALING_CODE_SET
    _CLIENT_API_ACCESS_DENIED_REASONS = {
        'trial_expired',
        'license_expired',
        'customer_inactive',
        'license_suspended',
        'system_maintenance',
        'app_update_required',
        'license_not_started',
        'client_build_missing',
        'client_build_untrusted',
        'client_build_id_missing',
        'client_api_access_denied',
        'customer_account_expired',
        'client_build_hash_missing',
        'customer_account_inactive',
        'customer_account_suspended',
        'client_build_signer_missing',
        'client_build_version_too_old',
        'client_build_signer_untrusted',
        'customer_multi_portal_required',
        'security_issue_untrusted_android_release',
        'security_issue_client_permanently_blocked',
        'security_issue_client_temporarily_blocked'}
    _CLIENT_API_SECURITY_BLOCK_REASONS = frozenset({
        'security_issue_client_permanently_blocked',
        'security_issue_client_temporarily_blocked'})
    _DEFAULT_UM_CARDS_PER_CYCLE = 24
    _UM_CYCLE_SETTINGS_ENABLED = False
    
    def _utcnow_naive():
        return datetime.now(timezone.utc).replace(tzinfo = None)

    
    def _load_bound_login_snapshot(*, snapshot_dir, db_path, include_sessions):
        '''Read the exact source captured by login without resolving a latest path.'''
        return load_snapshot_sync_data_from_source(snapshot_dir = snapshot_dir, db_path = db_path, include_sessions = include_sessions)

    
    def _allow_um_user_activity_session_fallback(version_info = None):
        '''يمنع fallback الخاطئ في RouterOS 6.48 حيث صفوف user قد تبدو كأنها جلسات.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _router_host_uses_domain_name(host = None):
        if not host:
            host
        text = str('').strip()
        if not text:
            return False
        if text.startswith('[') and text.endswith(']'):
            text = text[1:-1].strip()
        
        try:
            ipaddress.ip_address(text)
            return False
        except Exception:
            return True


    
    def _router_host_is_ip(host = None):
        if not host:
            host
        text = str('').strip()
        if not text:
            return False
        if text.startswith('[') and text.endswith(']'):
            text = text[1:-1].strip()
        
        try:
            ipaddress.ip_address(text)
            return True
        except Exception:
            return False


    
    def _load_legacy_change_plan_controller_class(snapshot_name = None):
        if not snapshot_name:
            snapshot_name
        snapshot_name_s = str('').strip()
        if not snapshot_name_s:
            return None
        cached = _LEGACY_CHANGE_PLAN_CONTROLLER_CLASSES.get(snapshot_name_s, _LEGACY_CHANGE_PLAN_CONTROLLER_UNSET)
        if cached is not _LEGACY_CHANGE_PLAN_CONTROLLER_UNSET:
            if isinstance(cached, type):
                return cached
            return None
        snapshot_path = None(__file__).resolve().parents[3] / 'snapshots' / snapshot_name_s / 'controller.py'
        if not snapshot_path.is_file():
            _LEGACY_CHANGE_PLAN_CONTROLLER_CLASSES[snapshot_name_s] = None
            return None
    # WARNING: Decompyle incomplete

    
    def _load_legacy_v6_change_plan_controller_class():
        return _load_legacy_change_plan_controller_class(_LEGACY_V6_CHANGE_PLAN_SPEED_STAGE_SNAPSHOT)

    _ConnectingDialog = <NODE:12>()
    _SyncDialog = <NODE:12>()
    _BackgroundSyncNotice = <NODE:12>()
    _PostLoginDataRefreshNotice = <NODE:12>()
    _PickedLocalFile = <NODE:12>()
    _BatchesPageData = <NODE:12>()
    UmSelectedProfileClassification = <NODE:12>()
    UmSelectedProfileReport = <NODE:12>()
    AccountingGroup = <NODE:12>()
    UmActivationTrackingRow = <NODE:12>()
    BatchProvisionReconcileSummary = <NODE:12>()
    _FreeQuotaOperationContext = <NODE:12>()
    _FreeQuotaUsageContext = <NODE:12>()
    RouterOverview = <NODE:12>()
    UmSecondarySyncJob = <NODE:12>()
    UmSyncResult = <NODE:12>()
    RouterVlanReportRow = <NODE:12>()
    RouterSaveResult = <NODE:12>()
    RouterVersionTransition = <NODE:12>()
    ImportUserManagerPlansResult = <NODE:12>()
    ImportHotspotPlansResult = <NODE:12>()
    AutoUserManagerSetupResult = <NODE:12>()
    UmBatchDeleteInspection = <NODE:12>()
    
    class AppController(UserManagerControllerMixin, HotspotControllerMixin, UrgentCardsControllerMixin, NetwatchTelegramControllerMixin, NetwatchMonitoringControllerMixin, NavigationControllerMixin, LoginControllerMixin, FileActionsControllerMixin, CardDesignsControllerMixin, BackupsControllerMixin, ProfileControllerMixin, ExpensesControllerMixin, CustomerAuthControllerMixin):
        '''منسق الواجهة: يربط Flet مع طبقات التطبيق/التخزين/الميكروتك.

    مبدأ العمل:
    - الواجهات (Views) تبقى بسيطة قدر الإمكان: تبني عناصر Flet وتستدعي هذا الـ controller عند الحاجة.
    - هذا الكلاس يحتفظ بالحالة (`AppState`) ويطبقها على `ft.Page` عبر `rebuild()`.
    - أي تغيير في الحالة يجب أن يتبعه `rebuild()` ليظهر للمستخدم.
    '''
        
        def __init__(self = None, page = None):
            pass
        # WARNING: Decompyle incomplete

        
        def t(self = None, key = None):
            '''ترجمة مفتاح نصي حسب اللغة الحالية في الحالة.'''
            return tr(self.state.lang, key)

        
        def _sanitize_user_notification_text(self = None, message = None, *, error):
            '''Keep implementation details and internal identifiers out of the UI.'''
            pass
        # WARNING: Decompyle incomplete

        
        def provision_error_message(self = None, error = None):
            '''Return a user-facing provisioning error without raw RouterOS trace noise.'''
            if isinstance(error, BaseException) and is_routeros_connection_error(error):
                return self.t('err_routeros_connection_failed')
            if not error:
                error
            text = None('').strip()
            if not text:
                return self.t('provision_failed_sync_required_action')
            translated = None.t(text)
            if not translated:
                translated
            return self._sanitize_user_notification_text(text, error = True)

        _business_policy_error_from_exception = (lambda error = None: if not isinstance(error, BaseException):
Nonechain = []pending = [
error]seen = set()if pending and len(chain) < 24:
current = pending.pop(0)marker = id(current)if marker in seen:
continueseen.add(marker)chain.append(current)cause = getattr(current, '__cause__', None)context = getattr(current, '__context__', None)if isinstance(cause, BaseException):
pending.append(cause)if isinstance(context, BaseException) and context is not cause:
pending.append(context)if pending and len(chain) < 24:
continueif (lambda .0: pass# WARNING: Decompyle incomplete
)(chain()):
                return None
            for item in chain:
                if not isinstance(item, ClientApiAccessError):
                    continue
                if not getattr(item, 'payload', None):
                    getattr(item, 'payload', None)
                payload = dict({ })
                detail = payload.get('detail')
                if isinstance(detail, dict):
                    payload = detail
                if not payload.get('reason'):
                    payload.get('reason')
                    if not detail:
                        detail
                if str('').strip() != 'free_mode_disabled':
                    continue
                contact = AdminContact()
                policy_payload = payload.get('access_policy')
                if isinstance(policy_payload, dict):
                    suppress(PolicyUnavailable)
                    contact = AdminContact.from_payload(policy_payload.get('contact'))
                    None(None, None)
                
                return chain, FreeModeDisabled(contact = contact)
            return (lambda .0: pass# WARNING: Decompyle incomplete
)(chain(), None)
            with None:
                if not next:
                    pass
            continue
)()
        _trusted_business_policy_contact = (lambda value = None: pass# WARNING: Decompyle incomplete
)()
        
        def _business_policy_contact(self = None, error = None, *, include_cached):
            direct = self._trusted_business_policy_contact(getattr(error, 'contact', None))
            if direct.lines():
                return direct
            session = None(self, '_client_api_session', None)
            policy = getattr(session, 'access_policy', None)
            policy_contact = self._trusted_business_policy_contact(getattr(policy, 'contact', None))
            if policy_contact.lines():
                return policy_contact
            if not None:
                return AdminContact()
            cached = None(self, '_client_api_admin_contact', None)
            trusted_cached = self._trusted_business_policy_contact(cached)
            if trusted_cached.lines():
                return trusted_cached
            loader = None(self, '_load_cached_client_api_admin_contact', None)
            if callable(loader):
                suppress(Exception)
                trusted_cached = self._trusted_business_policy_contact(loader())
                if trusted_cached.lines():
                    None(None, None)
                    return 
                None(None, None)
                return AdminContact()
            return None()
            with None:
                if not None:
                    pass
            return AdminContact()

        
        def _show_business_policy_dialog(self = None, error = None, *, contact):
            pass
        # WARNING: Decompyle incomplete

        
        def present_business_policy_error(self = None, error = None):
            '''Present a subscription/quota denial and leave the active session intact.'''
            pass
        # WARNING: Decompyle incomplete

        
        def batches_search_context_key(self = None, *, selected_tab, search_data_mode, is_usermanager_view):
            system = 'um' if is_usermanager_view else 'hotspot'
            if not selected_tab:
                selected_tab
            if not search_data_mode:
                search_data_mode
            return f'''{system}:{str('').strip().lower()}:{str('').strip().lower()}'''

        
        def get_batches_search_field(self = None, *, context_key, field_options):
            log = logging.getLogger('mkcards')
            stored = self._batches_search_fields_by_context.get(context_key)
            if not stored:
                stored
                if not self.state.batches_search_field:
                    self.state.batches_search_field
            candidate = str('username').strip().lower()
            if candidate not in field_options:
                log.info('batches_search_field_restore: context=%s stored=%s state=%s fallback=username', context_key, stored, getattr(self.state, 'batches_search_field', None))
                candidate = 'username'
            self._batches_search_fields_by_context[context_key] = candidate
            self.state.batches_search_field = candidate
            return candidate

        
        def set_batches_search_field(self = None, *, context_key, value, field_options):
            log = logging.getLogger('mkcards')
            if not value:
                value
            raw = str('').strip()
            if not raw:
                log.info('batches_search_field_set: context=%s raw=<empty> ignored', context_key)
                return None
            candidate = raw.lower()
        # WARNING: Decompyle incomplete

        
        def selected_router_uid_for_cache(self = None):
            '''Router UID جاهز من الكاش فقط، حتى لا يفتح build() استعلام قاعدة بيانات.'''
            rid = self.state.selected_router_id
        # WARNING: Decompyle incomplete

        _coerce_auth_mode_enum = (lambda value = None: if isinstance(value, AuthMode):
valueif not value:
valuetext = None('').strip()if not text:
Nonetry:
AuthMode(text)except Exception:
None)()
        
        def _plan_auth_mode(self = None, plan_id = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _batch_auth_mode(self = None, batch_id = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _voucher_ids_include_usermanager(self = None, voucher_ids = None):
            normalized = []
            seen = set()
            for raw_id in voucher_ids:
                voucher_id = int(raw_id)
                if voucher_id <= 0 or voucher_id in seen:
                    continue
                seen.add(voucher_id)
                normalized.append(voucher_id)
            if not normalized:
                return False
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _require_um_card_mutation_allowed(self = None, *, auth_mode, feature):
            self._require_router_mutation_authorization(feature = feature)
            if auth_mode == AuthMode.RADIUS_USERMANAGER and self.is_um_card_mutation_blocked():
                raise ValueError(self._um_card_mutation_block_message())
            if auth_mode == AuthMode.HOTSPOT_LOCAL:
                if self.is_hotspot_card_mutation_blocked():
                    raise ValueError(self._hotspot_card_mutation_block_message())
                return None

        
        def save_settings(self = None):
            '''حفظ الإعدادات العامة (لغة/ثيم/تنقل) إلى ملف الإعدادات.'''
            if self.state.nav_index in (1, 2):
                self.state.last_system_nav_index = self.state.nav_index
            self.settings['lang'] = self.state.lang
            self.settings['theme'] = self.state.theme
            self.settings['nav_index'] = 0
            self.settings['last_system_nav_index'] = self.state.last_system_nav_index
            self.settings['nav_expanded'] = self.state.nav_expanded
            self.settings['settings_tab'] = self.state.settings_tab
            self.settings['hotspot_tab'] = self.state.hotspot_tab
            if not getattr(self.state, 'hotspot_accounting_strategy', 'first_use'):
                getattr(self.state, 'hotspot_accounting_strategy', 'first_use')
            self.settings['hotspot_accounting_strategy'] = str('first_use')
            self.settings['usermanager_tab'] = self.state.usermanager_tab
            if not getattr(self.state, 'usermanager_batches_page_size', 50):
                getattr(self.state, 'usermanager_batches_page_size', 50)
            if not getattr(self.state, 'hotspot_batches_page_size', 100):
                getattr(self.state, 'hotspot_batches_page_size', 100)
            if not getattr(self.state, 'batches_tab', 'card_batches'):
                getattr(self.state, 'batches_tab', 'card_batches')
            if not getattr(self.state, 'batches_search_term', ''):
                getattr(self.state, 'batches_search_term', '')
            if not getattr(self.state, 'batches_search_field', 'username'):
                getattr(self.state, 'batches_search_field', 'username')
            self.settings['manage_cards_table'] = {
                'usermanager_page_size': int(50),
                'hotspot_page_size': int(100),
                'tab': str('card_batches'),
                'search_term': str('')[:200],
                'search_field': str('username'),
                'compact_mode': bool(getattr(self.state, 'batches_compact_mode', True)) }
            save_settings(self.settings_path, self.settings)

        
        def get_pdf_output_preferences(self = None):
            '''Return validated PDF font and raster-resolution settings.'''
            return normalize_pdf_output_preferences(self.settings.get(PDF_OUTPUT_SETTINGS_KEY))

        
        def save_pdf_output_preferences(self = None, *, font_family, image_dpi):
            preferences = normalize_pdf_output_preferences({
                'font_family': font_family,
                'image_dpi': image_dpi })
            selected_font = str(preferences['font_family'])
            if not is_pdf_font_available(self.config.data_dir, selected_font):
                raise ValueError('err_pdf_font_download_required')
            self.settings[PDF_OUTPUT_SETTINGS_KEY] = preferences
            self.configure_pdf_renderer(self.renderer)
            self.save_settings()
            return preferences

        
        def configure_pdf_renderer(self = None, renderer = None):
            '''Configure one renderer from the saved global PDF preferences.'''
            preferences = self.get_pdf_output_preferences()
            font_key = str(preferences['font_family'])
            if not is_pdf_font_available(self.config.data_dir, font_key):
                font_key = DEFAULT_PDF_FONT_FAMILY
            definition = get_pdf_font_definition(font_key)
        # WARNING: Decompyle incomplete

        
        def schedule_save_settings(self = None, *, delay_s):
            '''حفظ إعدادات الواجهة بعد النقر بدون حبس حدث التنقل على كتابة الملف.'''
            pass
        # WARNING: Decompyle incomplete

        
        def preferred_downloads_dir(self = None):
            '''Return the user-visible Downloads folder for the current platform.'''
            pass
        # WARNING: Decompyle incomplete

        
        def get_last_pdf_save_dir(self = None, *, initial_dir):
            '''Return the selected PDF folder, defaulting to the Downloads folder.'''
            raw_saved = self.settings.get('last_pdf_save_dir')
            normalized = self.normalize_path(raw_saved)
        # WARNING: Decompyle incomplete

        
        def remember_last_pdf_save_dir(self = None, raw = None):
            '''حفظ آخر مجلد PDF اختاره المستخدم ليظهر تلقائياً في المرة التالية.'''
            if not self.normalize_path(raw):
                self.normalize_path(raw)
            resolved = self.preferred_downloads_dir()
            normalized_text = self.normalized_path_text(resolved)
            if not normalized_text:
                return None
            if not self.settings.get('last_pdf_save_dir'):
                self.settings.get('last_pdf_save_dir')
            if str('').strip() == normalized_text:
                return None
            self.settings['last_pdf_save_dir'] = normalized_text
            self.save_settings()

        _coerce_flag = (lambda value = None, default = None: pass# WARNING: Decompyle incomplete
)()
        _coerce_positive_int = (lambda value = None, default = None: try:
parsed = int(str(value).strip())if parsed > 0:
parsedNoneexcept Exception:
)()
        _coerce_positive_float = (lambda value = None, default = None: try:
parsed = float(str(value).strip())if parsed > 0:
parsedNoneexcept Exception:
)()
        _coerce_tls_pins = (lambda value = None: raw_values = []# WARNING: Decompyle incomplete
)()
        _coerce_tls_ca_cert_pem = (lambda value = None: if not value:
valuetext = str('').replace('\r\n', '\n').strip()if not text:
text)()
        
        def _apply_desktop_runtime_profile(self = None):
            apply_runtime_profile_to_environ()
            if os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
                return None
            if self.is_android_platform():
                logging.getLogger(__name__).info('client_api: android runtime detected; desktop runtime profile skipped')
                return None
            if not os.environ.get('MKCARDS_RUNTIME_PROFILE_PATH'):
                os.environ.get('MKCARDS_RUNTIME_PROFILE_PATH')
            explicit_runtime_profile = str('').strip()
            if explicit_runtime_profile:
                apply_runtime_profile_to_environ()
                return None
            project_root = Path(__file__).resolve().parents[3]
            candidates = (Path.cwd() / '.secrets' / 'runtime_profile.production.json', project_root / '.secrets' / 'runtime_profile.production.json')
            for candidate in candidates:
                if not candidate.is_file():
                    continue
                os.environ['MKCARDS_RUNTIME_PROFILE_PATH'] = str(candidate)
                applied = apply_runtime_profile_to_environ()
                if applied:
                    logging.getLogger(__name__).info('client_api: applied desktop runtime profile path=%s keys=%s', candidate, ','.join(sorted(applied.keys())))
                candidates
                return None

        
        def _load_client_api_settings(self = None):
            payload = self.settings.get('client_api') if isinstance(self.settings.get('client_api'), dict) else { }
            if not os.environ.get('MKCARDS_CLIENT_API_BASE_URL'):
                os.environ.get('MKCARDS_CLIENT_API_BASE_URL')
                if not os.environ.get('MKCARDS_API_BASE_URL'):
                    os.environ.get('MKCARDS_API_BASE_URL')
            env_base_url = None
            if not os.environ.get('MKCARDS_CLIENT_API_DEFAULT_BASE_URL'):
                os.environ.get('MKCARDS_CLIENT_API_DEFAULT_BASE_URL')
                if not os.environ.get('MKCARDS_API_DEFAULT_BASE_URL'):
                    os.environ.get('MKCARDS_API_DEFAULT_BASE_URL')
            default_env_base_url = None
            env_auto_trial = os.environ.get('MKCARDS_CLIENT_API_AUTO_TRIAL')
            default_env_auto_trial = os.environ.get('MKCARDS_CLIENT_API_DEFAULT_AUTO_TRIAL')
            env_customer_name = os.environ.get('MKCARDS_CLIENT_API_CUSTOMER_NAME')
            env_customer_phone = os.environ.get('MKCARDS_CLIENT_API_CUSTOMER_PHONE')
            env_heartbeat = os.environ.get('MKCARDS_CLIENT_API_HEARTBEAT_SEC')
            env_request_timeout = os.environ.get('MKCARDS_CLIENT_API_REQUEST_TIMEOUT_SEC')
            env_remote_pdf_rendering = os.environ.get('MKCARDS_CLIENT_API_REMOTE_PDF_RENDERING')
            default_env_remote_pdf_rendering = os.environ.get('MKCARDS_CLIENT_API_DEFAULT_REMOTE_PDF_RENDERING')
            env_remote_pdf_rendering_required = os.environ.get('MKCARDS_CLIENT_API_REMOTE_PDF_RENDERING_REQUIRED')
            default_env_remote_pdf_rendering_required = os.environ.get('MKCARDS_CLIENT_API_DEFAULT_REMOTE_PDF_RENDERING_REQUIRED')
            default_env_request_timeout = os.environ.get('MKCARDS_CLIENT_API_DEFAULT_REQUEST_TIMEOUT_SEC')
            env_tls_pins = os.environ.get('MKCARDS_CLIENT_API_TLS_PINS')
            if not os.environ.get('MKCARDS_CLIENT_API_DEFAULT_TLS_PINS'):
                os.environ.get('MKCARDS_CLIENT_API_DEFAULT_TLS_PINS')
            default_env_tls_pins = os.environ.get('MKCARDS_API_DEFAULT_TLS_PINS')
            env_tls_spki_pins = os.environ.get('MKCARDS_CLIENT_API_TLS_SPKI_PINS')
            if not os.environ.get('MKCARDS_CLIENT_API_DEFAULT_TLS_SPKI_PINS'):
                os.environ.get('MKCARDS_CLIENT_API_DEFAULT_TLS_SPKI_PINS')
            default_env_tls_spki_pins = os.environ.get('MKCARDS_API_DEFAULT_TLS_SPKI_PINS')
            if not os.environ.get('MKCARDS_CLIENT_API_TLS_CA_CERT_PEM'):
                os.environ.get('MKCARDS_CLIENT_API_TLS_CA_CERT_PEM')
            env_tls_ca_cert_pem = os.environ.get('MKCARDS_API_TLS_CA_CERT_PEM')
            if not os.environ.get('MKCARDS_CLIENT_API_DEFAULT_TLS_CA_CERT_PEM'):
                os.environ.get('MKCARDS_CLIENT_API_DEFAULT_TLS_CA_CERT_PEM')
            default_env_tls_ca_cert_pem = os.environ.get('MKCARDS_API_DEFAULT_TLS_CA_CERT_PEM')
            if not payload.get('base_url'):
                payload.get('base_url')
            if not str('').strip():
                str('').strip()
            payload_base_url = None
            if not env_base_url:
                env_base_url
                if not payload_base_url:
                    payload_base_url
                    if not default_env_base_url:
                        default_env_base_url
            if not str('').strip():
                str('').strip()
            base_url = None
            if not default_env_base_url:
                default_env_base_url
            if not str('').strip():
                str('').strip()
            default_base_url_text = None
            if env_base_url and default_base_url_text and is_local_client_api_base_url(payload_base_url):
                if not default_base_url_text:
                    default_base_url_text
                base_url = base_url
        # WARNING: Decompyle incomplete

        
        def _refresh_client_api_gate(self = None):
            self._client_api_gate = ClientApiAccessGate(self._load_client_api_settings())
            customer_auth = getattr(self, '_customer_auth_coordinator', None)
        # WARNING: Decompyle incomplete

        
        def is_client_api_enabled(self = None):
            if getattr(self, '_client_api_gate', None):
                getattr(self, '_client_api_gate', None)
            return bool(self._client_api_gate.enabled)

        
        def _require_client_api_configured(self = None):
            '''Missing server configuration never grants a local login.'''
            if not self.is_client_api_enabled():
                raise ClientApiAccessError('client_api_control_server_unreachable')

        
        def get_client_api_settings(self = None):
            settings = self._client_api_gate.settings
            session = self._client_api_session
            security_error = client_api_transport_security_error(settings.base_url, tls_sha256_pins = settings.tls_sha256_pins, tls_spki_sha256_pins = settings.tls_spki_sha256_pins)
            if not settings.base_url:
                settings.base_url
        # WARNING: Decompyle incomplete

        _coerce_optional_text = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
text)()
        _normalize_external_url = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
Nonelowered = text.lower()if lowered.startswith(('mailto:', 'tel:')):
textif None.match('^[a-z][a-z0-9+.-]*://', text, flags = re.IGNORECASE):
textif None.startswith('@') and len(text) > 1:
f'''https://t.me/{text[1:]}'''if None.startswith(('wa.me/', 'api.whatsapp.com/', 't.me/', 'telegram.me/', 'instagram.com/', 'www.instagram.com/', 'facebook.com/', 'www.facebook.com/', 'm.facebook.com/', 'www.')):
f'''https://{text.lstrip('/')}'''head = None.split('/', 1)[0]if '.' in head and ' ' not in head:
f'''https://{text.lstrip('/')}''')()
        
        def _client_api_payload_from_value(self = None, value = None):
            
            def _flatten(payload = None):
                result = dict(payload)
            # WARNING: Decompyle incomplete

            if isinstance(value, dict):
                return _flatten(value)
            payload = None._client_api_error_payload(value if isinstance(value, BaseException) else None)
            if payload:
                return _flatten(payload)
            if None(value, ClientApiAccountProfile):
                payload = dict(value.response)
                if value.reason and 'reason' not in payload:
                    payload['reason'] = value.reason
                if value.app_update_url and 'app_update_url' not in payload:
                    payload['app_update_url'] = value.app_update_url
                return _flatten(payload)
            response = None(value, 'response', None)
            if isinstance(response, dict):
                return _flatten(response)
            direct_payload = None(value, 'payload', None)
            if isinstance(direct_payload, dict):
                return _flatten(direct_payload)

        
        def _client_api_payload_update_url(self = None, payload = None):
            data = self._client_api_payload_from_value(payload)
            for key in ('app_update_url', 'update_url', 'download_url', 'client_update_url'):
                text = self._normalize_external_url(data.get(key))
                if not text:
                    continue
                
                return ('app_update_url', 'update_url', 'download_url', 'client_update_url'), text
            for data.get(nested_key) in ('app', 'client_app', 'client', 'links'):
                if not isinstance(nested, dict):
                    continue
                for key in ('update_url', 'app_update_url', 'download_url', 'url'):
                    text = self._normalize_external_url(nested.get(key))
                    if not text:
                        continue
                    
                    
                    return ('app', 'client_app', 'client', 'links'), ('update_url', 'app_update_url', 'download_url', 'url'), text

        
        def _build_client_api_admin_contact_from_payload(self = None, payload = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _merge_client_api_admin_contacts(self = None, primary = None, secondary = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _remember_client_api_admin_contact(self = None, contact = None):
            if not self._client_api_admin_contact_has_links(contact):
                return self._client_api_admin_contact
            self._client_api_admin_contact = None
            self._save_cached_client_api_admin_contact(contact)
            return contact

        
        def _load_cached_client_api_admin_contact(self = None):
            return self._build_client_api_admin_contact_from_payload(self.settings.get('client_api_admin_contact'))

        
        def _save_cached_client_api_admin_contact(self = None, contact = None):
            existing_payload = self.settings.get('client_api_admin_contact')
            next_payload = None
        # WARNING: Decompyle incomplete

        
        def _clear_client_api_profile_state(self = None):
            self._client_api_profile = None
            self._client_api_profile_error = None
            self._client_api_profile_loading = False

        
        def _clear_client_api_feedback_state(self = None):
            self._client_api_feedback_items = []
            self._client_api_feedback_error = None
            self._client_api_feedback_loading = False
            self._client_api_feedback_submitting = False
            self._client_api_feedback_loaded_account_id_hash = None

        
        def _clear_client_api_purchase_request_state(self = None):
            self._client_api_purchase_request_items = []
            self._client_api_purchase_request_error = None
            self._client_api_purchase_request_loading = False
            self._client_api_purchase_request_submitting = False
            self._client_api_purchase_request_loaded_account_id_hash = None
            self._client_api_purchase_request_refreshed_monotonic = None
            None = self, self._client_api_purchase_request_refresh_token += 1, ._client_api_purchase_request_refresh_token
            self._client_purchase_deposit_image_picking = False

        
        def _clear_client_api_renewal_invoice_state(self = None):
            self._client_api_renewal_invoice_items = []
            self._client_api_renewal_invoice_error = None
            self._client_api_renewal_invoice_loading = False
            self._client_api_renewal_invoice_loaded_account_id_hash = None
            self._client_api_renewal_invoice_refreshed_monotonic = None

        _client_api_cache_text = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
text)()
        
        def _restore_client_api_history_cache_for_current_context(self = None):
            '''Restore the last account snapshot before refreshing it from the server.'''
            (raw_identifier, account_id_hash, _) = self._resolve_client_api_profile_context()
            if not raw_identifier or account_id_hash:
                return None
            purchase_payload = self.settings.get('client_api_purchase_request_cache')
            if isinstance(purchase_payload, Mapping):
                if not purchase_payload.get('account_id_hash'):
                    purchase_payload.get('account_id_hash')
                if str('').strip() == account_id_hash and isinstance(purchase_payload.get('items'), list):
                    restored_requests = []
                    for raw_item in purchase_payload.get('items', [])[:100]:
                        if not isinstance(raw_item, Mapping):
                            continue
                        suppress(Exception)
                        if not raw_item.get('id'):
                            raw_item.get('id')
                        if not raw_item.get('customer_name'):
                            raw_item.get('customer_name')
                        if not raw_item.get('customer_phone'):
                            raw_item.get('customer_phone')
                        if not raw_item.get('status'):
                            raw_item.get('status')
                        if not str('pending').strip():
                            str('pending').strip()
                        restored_requests.append(ClientApiPurchaseRequestItem(id = int(0), raw_identifier = raw_identifier, account_id_hash = account_id_hash, customer_name = str('').strip(), customer_phone = str('').strip(), status = 'pending', completion_source = self._client_api_cache_text(raw_item.get('completion_source')), admin_note = self._client_api_cache_text(raw_item.get('admin_note')), completed_at = self._client_api_cache_text(raw_item.get('completed_at')), rejected_at = self._client_api_cache_text(raw_item.get('rejected_at')), created_at = self._client_api_cache_text(raw_item.get('created_at')), updated_at = self._client_api_cache_text(raw_item.get('updated_at')), response = dict(raw_item)))
                        None(None, None)
                    self._client_api_purchase_request_items = restored_requests
                    self._client_api_purchase_request_loaded_account_id_hash = account_id_hash
                    self._client_api_purchase_request_error = None
            invoice_payload = self.settings.get('client_api_renewal_invoice_cache')
            if isinstance(invoice_payload, Mapping):
                if not invoice_payload.get('account_id_hash'):
                    invoice_payload.get('account_id_hash')
                if str('').strip() == account_id_hash:
                    if isinstance(invoice_payload.get('items'), list):
                        restored_invoices = []
                        for raw_item in invoice_payload.get('items', [])[:100]:
                            if not isinstance(raw_item, Mapping):
                                continue
                            suppress(Exception)
                            if not raw_item.get('id'):
                                raw_item.get('id')
                            if not raw_item.get('customer_name'):
                                raw_item.get('customer_name')
                            if not raw_item.get('sale_channel'):
                                raw_item.get('sale_channel')
                            if not raw_item.get('description'):
                                raw_item.get('description')
                            if not raw_item.get('amount'):
                                raw_item.get('amount')
                            if not raw_item.get('currency_code'):
                                raw_item.get('currency_code')
                            if not raw_item.get('status'):
                                raw_item.get('status')
                            if not str('paid').strip():
                                str('paid').strip()
                            restored_invoices.append(ClientApiRenewalInvoiceItem(id = int(0), raw_identifier = raw_identifier, account_id_hash = account_id_hash, customer_name = str('').strip(), sale_channel = str('').strip(), description = str('').strip(), amount = str('0'), currency_code = str('').strip(), status = 'paid', period_starts_at = self._client_api_cache_text(raw_item.get('period_starts_at')), period_ends_at = self._client_api_cache_text(raw_item.get('period_ends_at')), issued_at = self._client_api_cache_text(raw_item.get('issued_at')), created_at = self._client_api_cache_text(raw_item.get('created_at')), response = dict(raw_item)))
                            None(None, None)
                        self._client_api_renewal_invoice_items = restored_invoices
                        self._client_api_renewal_invoice_loaded_account_id_hash = account_id_hash
                        self._client_api_renewal_invoice_error = None
                        return None
                    return None
                return None
            return None
            with None:
                if not None:
                    pass
            continue
            with None:
                if not None:
                    pass
            continue

        
        def _save_client_api_purchase_request_cache(self = None, account_id_hash = None, items = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _save_client_api_renewal_invoice_cache(self = None, account_id_hash = None, items = None):
            pass
        # WARNING: Decompyle incomplete

        _normalize_client_feedback_message = (lambda value = None: if not value:
valuetext = str('')text = text.replace('\r\n', '\n').replace('\r', '\n')text = re.sub('[\\x00-\\x08\\x0b\\x0c\\x0e-\\x1f\\x7f]+', ' ', text)text = text.strip()if not text:
raise ValueError('client_feedback_message_required')forbidden_patterns = ('<[^>]+>', '</', '`', '\\$\\{', 'javascript\\s*:', 'data\\s*:\\s*text/html', 'onerror\\s*=', 'onload\\s*=', '<script', '<iframe')for pattern in forbidden_patterns:
if not re.search(pattern, text, flags = re.IGNORECASE):
continueraise ValueError('client_feedback_message_invalid')# WARNING: Decompyle incomplete
)()
        _is_client_api_service_error = (lambda value = None: if not value:
valuetext = str('').strip().lower()if not text:
Falseif text in frozenset({'certificate_pin_missing', 'certificate_pin_mismatch', 'client_api_https_required', 'client_api_base_url_invalid', 'client_api_tls_pins_required', 'client_api_certificate_date_invalid'}):
Falseif not text.startswith('api_connection_failed'):
text.startswith('api_connection_failed')if not text.startswith('connection_error'):
text.startswith('connection_error')if not 'internet_connection_may_be_weak_or_unavailable' in text:
'internet_connection_may_be_weak_or_unavailable' in textif not 'timed out' in text:
'timed out' in textif not 'timeout' in text:
'timeout' in textif not 'connection reset' in text:
'connection reset' in textif not 'connection aborted' in text:
'connection aborted' in textif not 'connection refused' in text:
'connection refused' in textif not 'connection timed out' in text:
'connection timed out' in textif not 'network is unreachable' in text:
'network is unreachable' in textif not 'temporary failure in name resolution' in text:
'temporary failure in name resolution' in textif not 'name or service not known' in text:
'name or service not known' in textif not 'no route to host' in text:
'no route to host' in textif not 'tls' in text:
'tls' in textif not 'ssl' in text:
'ssl' in text'certificate_pin' in text)()
        
        def _set_client_api_service_state(self = None, *, available, error):
            if not error:
                error
            if not str('').strip():
                str('').strip()
            normalized_error = None
            if not self._client_api_service_available is not available:
                self._client_api_service_available is not available
            changed = self._client_api_service_error != normalized_error
            self._client_api_service_available = available
            self._client_api_service_error = normalized_error
            return changed

        
        def _normalize_client_api_user_error(self = None, value = None):
            '''تحويل أخطاء الـ API إلى رسالة مستخدم واضحة مع تمييز أخطاء الاتصال بالسيرفر.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _is_client_api_certificate_date_issue(self = None, value = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _client_api_certificate_date_guidance(self = None, *, now):
            pass
        # WARNING: Decompyle incomplete

        
        def present_client_api_certificate_date_issue(self = None, value = None):
            pass
        # WARNING: Decompyle incomplete

        _client_api_profile_from_session = (lambda session = None: pass# WARNING: Decompyle incomplete
)()
        
        def _merge_client_api_profile_with_session(self = None, *, session, current_profile):
            '''الحفاظ على بيانات `check-account` الكاملة وعدم استبدالها برد جلسة أفقر.'''
            session_profile = self._client_api_profile_from_session(session)
        # WARNING: Decompyle incomplete

        _parse_client_api_datetime = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
Noneif text.endswith('Z'):
text = f'''{text[:-1]}+00:00'''# WARNING: Decompyle incomplete
)()
        
        def _normalize_client_api_access_reason(self = None, value = None):
            if isinstance(value, ClientApiAccountProfile):
                reason = self._coerce_optional_text(value.reason)
                if reason:
                    return reason
                payload = None._client_api_payload_from_value(value)
                for key in ('message', 'reason', 'error_code'):
                    payload_text = self._coerce_optional_text(payload.get(key))
                    if not payload_text:
                        continue
                    
                    return ('message', 'reason', 'error_code'), payload_text
                if not isinstance(detail, (dict, list, tuple, set)):
                    self._coerce_optional_text(detail) = payload.get('detail')
                    if payload_detail:
                        return payload_detail
                    if not value:
                        value
            text = None('').strip()
            if text:
                return text

        
        def _client_api_profile_update_url(self = None, profile = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _client_api_external_update_url(self = None, reason = None):
            if normalize_platform() == 'android':
                if not os.environ.get('MKCARDS_BUILD_CHANNEL'):
                    os.environ.get('MKCARDS_BUILD_CHANNEL')
                if str('').strip().lower() == 'play':
                    return _GOOGLE_PLAY_APP_URL
                if not None._client_api_payload_update_url(reason):
                    None._client_api_payload_update_url(reason)
            return self._client_api_profile_update_url(self._client_api_profile)

        
        def _is_client_api_access_denied_reason(self = None, value = None):
            if not self._client_api_payload_from_value(value).get('reason'):
                self._client_api_payload_from_value(value).get('reason')
            payload_reason = str('').strip().lower()
            if payload_reason in _CLIENT_API_ACCESS_DENIED_REASONS:
                return True
            reason = self._normalize_client_api_access_reason(value)
            if reason.lower() in _CLIENT_API_ACCESS_DENIED_REASONS:
                return True
        # WARNING: Decompyle incomplete

        
        def _is_client_api_security_block_reason(self = None, value = None):
            payload = self._client_api_payload_from_value(value)
        # WARNING: Decompyle incomplete

        
        def _is_client_api_app_update_required_reason(self = None, value = None):
            pass
        # WARNING: Decompyle incomplete

        _latest_allowed_app_version = (lambda payload = None: raw_versions = payload.get('allowed_app_versions')if isinstance(raw_versions, str):
candidates = re.split('[\\n,]+', raw_versions)elif isinstance(raw_versions, (list, tuple, set)):
candidates = list(raw_versions)else:
candidates = []latest = None# WARNING: Decompyle incomplete
)()
        
        def _fallback_required_app_update(self = None, reason = None):
            payload = self._client_api_payload_from_value(reason)
            download_url = self._client_api_payload_update_url(payload)
            latest_version = self._latest_allowed_app_version(payload)
            if not payload.get('latest_version_code'):
                payload.get('latest_version_code')
            latest_code = payload.get('min_supported_version_code')
        # WARNING: Decompyle incomplete

        
        def _resolve_required_app_update_sync(self = None, reason = None):
            if not self._app_updates_enabled() or self._is_client_api_app_update_required_reason(reason):
                return None
        # WARNING: Decompyle incomplete

        
        def _is_client_api_system_maintenance_reason(self = None, value = None):
            payload = self._client_api_payload_from_value(value)
            if not payload.get('reason'):
                payload.get('reason')
            if str('').strip().lower() == 'system_maintenance':
                return True
            return self._normalize_client_api_access_reason(value).strip().lower() == 'system_maintenance'

        
        def _client_api_access_expiry_reason(self = None, value = None):
            expiry_reasons = {
                'trial_expired',
                'license_expired',
                'customer_account_expired'}
            if isinstance(value, ClientApiAccountProfile):
                if not value.reason:
                    value.reason
                profile_reason = str('').strip().lower()
                if profile_reason in expiry_reasons:
                    return profile_reason
                payload = None._client_api_payload_from_value(value)
                for key in ('reason', 'error_code', 'detail'):
                    candidate = payload.get(key)
                    if isinstance(candidate, (dict, list, tuple, set)):
                        continue
                    if not candidate:
                        candidate
                    reason = str('').strip().lower()
                    if not reason in expiry_reasons:
                        continue
                    
                    return ('reason', 'error_code', 'detail'), reason
                if reason.lower() in expiry_reasons:
                    return reason.lower()
                for None in self._normalize_client_api_access_reason(value).strip():
                    if not reason == self.t(expiry_reason):
                        continue
                    
                    return None, expiry_reason
                return None

        
        def _client_api_system_maintenance_message(self = None, value = None):
            payload = self._client_api_payload_from_value(value)
            if not getattr(self.state, 'lang', 'en'):
                getattr(self.state, 'lang', 'en')
            language = str('en').strip().lower()
            preferred_key = 'maintenance_message_ar' if language == 'ar' else 'maintenance_message_en'
            fallback_key = 'maintenance_message_en' if language == 'ar' else 'maintenance_message_ar'
            if not self._coerce_optional_text(payload.get(preferred_key)):
                self._coerce_optional_text(payload.get(preferred_key))
                if not self._coerce_optional_text(payload.get('message')):
                    self._coerce_optional_text(payload.get('message'))
                    if not self._coerce_optional_text(payload.get(fallback_key)):
                        self._coerce_optional_text(payload.get(fallback_key))
            message = self.t('system_maintenance')
            expected_end = self._coerce_optional_text(payload.get('maintenance_expected_end_at'))
            if expected_end:
                message = f'''{message}\n{self.t('client_api_maintenance_expected_end')}: {self.fmt_api_datetime(expected_end)}'''
            return message

        
        def _resolve_client_api_profile_context(self = None):
            raw_identifier = None
            account_id_hash = None
            session = self._client_api_session
        # WARNING: Decompyle incomplete

        
        def get_client_api_profile_state(self = None):
            (raw_identifier, account_id_hash, _) = self._resolve_client_api_profile_context()
            session = self._client_api_session
            profile = self._client_api_profile
        # WARNING: Decompyle incomplete

        
        def refresh_client_api_profile(self = None, *, force):
            pass
        # WARNING: Decompyle incomplete

        
        def refresh_client_api_admin_contact(self = None, *, force):
            pass
        # WARNING: Decompyle incomplete

        
        def _client_api_admin_contact_has_links(self = None, contact = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _feedback_items_for_context(self = None, account_id_hash = None):
            items = self._client_api_feedback_items
        # WARNING: Decompyle incomplete

        
        def _is_client_feedback_daily_limit_reached(self = None, items = None):
            if not items:
                return False
            now_local = datetime.now().astimezone()
            if not now_local.tzinfo:
                now_local.tzinfo
            local_tz = timezone.utc
            today_local = now_local.date()
        # WARNING: Decompyle incomplete

        
        def get_client_feedback_state(self = None):
            (raw_identifier, account_id_hash, _) = self._resolve_client_api_profile_context()
            session = self._client_api_session
            items = self._feedback_items_for_context(account_id_hash)
            if account_id_hash:
                account_id_hash
            loaded_for_context = bool(self._client_api_feedback_loaded_account_id_hash == account_id_hash)
            daily_limit_reached = self._is_client_feedback_daily_limit_reached(items)
            if not self._client_api_feedback_error:
                self._client_api_feedback_error
            if not account_id_hash:
                account_id_hash
            if not raw_identifier:
                raw_identifier
        # WARNING: Decompyle incomplete

        
        def refresh_client_feedback(self = None, *, force):
            pass
        # WARNING: Decompyle incomplete

        
        def submit_client_feedback(self = None, message = None, *, on_success):
            pass
        # WARNING: Decompyle incomplete

        
        def set_client_purchase_deposit_image(self = None, picked_file = None):
            self._client_purchase_deposit_image = picked_file

        
        def set_client_purchase_deposit_image_picking(self = None, value = None):
            self._client_purchase_deposit_image_picking = bool(value)

        
        def get_client_purchase_deposit_image(self = None):
            return self._client_purchase_deposit_image

        
        def _purchase_request_items_for_context(self = None, account_id_hash = None):
            items = self._client_api_purchase_request_items
        # WARNING: Decompyle incomplete

        
        def get_client_purchase_request_state(self = None):
            (raw_identifier, account_id_hash, _) = self._resolve_client_api_profile_context()
            session = self._client_api_session
            profile = self._client_api_profile
            items = self._purchase_request_items_for_context(account_id_hash)
            if account_id_hash:
                account_id_hash
            loaded_for_context = bool(self._client_api_purchase_request_loaded_account_id_hash == account_id_hash)
            pending = (lambda .0: pass# WARNING: Decompyle incomplete
)(items())
            picked_file = self._client_purchase_deposit_image
            if not getattr(picked_file, 'name', ''):
                getattr(picked_file, 'name', '')
            picked_name = str('').strip()
        # WARNING: Decompyle incomplete

        
        def refresh_client_purchase_requests(self = None, *, force):
            pass
        # WARNING: Decompyle incomplete

        
        def submit_client_purchase_request(self = None, *, on_success):
            pass
        # WARNING: Decompyle incomplete

        
        def get_client_renewal_invoice_state(self = None):
            (raw_identifier, account_id_hash, _) = self._resolve_client_api_profile_context()
            session = self._client_api_session
            items = self._client_api_renewal_invoice_items
        # WARNING: Decompyle incomplete

        
        def refresh_client_renewal_invoices(self = None, *, force):
            pass
        # WARNING: Decompyle incomplete

        
        def _get_client_api_admin_contact_sync(self = None, *, force):
            if not self.is_client_api_enabled():
                self._client_api_admin_contact = None
                self._set_client_api_service_state(available = None, error = None)
                return None
        # WARNING: Decompyle incomplete

        
        def get_client_api_admin_contact_links(self = None, *, refresh):
            '''Return cached admin contact links and optionally start a server refresh.'''
            if refresh:
                self.refresh_client_api_admin_contact(force = False)
            admin_contact = self._client_api_admin_contact
        # WARNING: Decompyle incomplete

        
        def _handle_client_api_security_block(self = None, reason = None, *, admin_contact):
            payload = self._client_api_payload_from_value(reason)
            payload_contact = self._build_client_api_admin_contact_from_payload(payload)
            if not admin_contact:
                admin_contact
            effective_contact = self._merge_client_api_admin_contacts(payload_contact, self._client_api_admin_contact)
        # WARNING: Decompyle incomplete

        
        async def _present_client_api_access_denied(self = None, reason = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _present_client_api_access_denied_sync(self = None, reason = None):
            self._invalidate_urgent_entitlement_on_profile_denial(reason)
            business_reason = ClientApiAccessError(str(''), payload = dict(reason.response)) if isinstance(reason, ClientApiAccountProfile) else reason
            if self.present_business_policy_error(business_reason):
                return None
            if self.present_client_api_certificate_date_issue(reason):
                return None
            if self._is_client_api_security_block_reason(reason):
                self._handle_client_api_security_block(reason)
                return None
            update_required = self._is_client_api_app_update_required_reason(reason)
        # WARNING: Decompyle incomplete

        
        async def _present_client_api_service_unavailable(self = None, reason = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _present_client_api_service_unavailable_sync(self = None, reason = None):
            if self.present_client_api_certificate_date_issue(reason):
                return None
            (message, _) = self._normalize_client_api_user_error(reason)
            admin_contact = self._client_api_admin_contact
        # WARNING: Decompyle incomplete

        
        def save_client_api_settings(self = None, *, base_url, auto_trial, customer_name, customer_phone, heartbeat_interval_sec, request_timeout_sec, remote_pdf_rendering_enabled, remote_pdf_rendering_required, tls_sha256_pins, tls_spki_sha256_pins, tls_ca_cert_pem):
            previous_settings = self._client_api_gate.settings
            if not base_url:
                base_url
            normalized_base_url = str('').strip().rstrip('/')
            normalized_tls_pins = self._coerce_tls_pins(tls_sha256_pins)
        # WARNING: Decompyle incomplete

        _coerce_optional_positive_int = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
Nonetry:
parsed = int(text)if parsed > 0:
parsedNoneexcept Exception:
None)()
        _parse_optional_positive_int = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
Nonetry:
parsed = int(text)if parsed <= 0:
raise ValueError('err_um_cycle_size_invalid')parsedexcept Exception:
exc = Noneraise ValueError('err_um_cycle_size_invalid'), excexc = Nonedel exc)()
        _resolve_requested_cycle_size = (lambda configured_value = None, *, requested_count: configured = AppController._coerce_optional_positive_int(configured_value)# WARNING: Decompyle incomplete
)()
        
        def get_usermanager_cycle_settings(self = None):
            if not _UM_CYCLE_SETTINGS_ENABLED:
                return {
                    'cards_per_cycle': _DEFAULT_UM_CARDS_PER_CYCLE,
                    'cards_custom_value': None,
                    'has_custom_values': False }
            payload = self.settings.get('usermanager_cycle_settings') if None(self.settings.get('usermanager_cycle_settings'), dict) else { }
            cards_custom_value = self._coerce_optional_positive_int(payload.get('cards_per_cycle'))
        # WARNING: Decompyle incomplete

        
        def save_usermanager_cycle_settings(self = None, *, cards_per_cycle):
            if not _UM_CYCLE_SETTINGS_ENABLED:
                self.settings.pop('usermanager_cycle_settings', None)
                self.save_settings()
                return None
            cards_value = self._parse_optional_positive_int(cards_per_cycle)
            payload = { }
        # WARNING: Decompyle incomplete

        
        def _usermanager_cycle_env_overrides(self = None, *, requested_count, profile_change, router, include_default_cycle):
            if not _UM_CYCLE_SETTINGS_ENABLED:
                return { }
            settings = None.get_usermanager_cycle_settings()
            cards_per_cycle = self._resolve_requested_cycle_size(settings.get('cards_per_cycle') if include_default_cycle else settings.get('cards_custom_value'), requested_count = requested_count)
        # WARNING: Decompyle incomplete

        
        def _usermanager_delete_cycle_env_overrides(self = None, *, requested_count, router):
            strategy = self._resolve_usermanager_strategy(router)
        # WARNING: Decompyle incomplete

        
        def _usermanager_delete_batch_env_overrides(self = None, *, requested_count, router):
            '''إعدادات مخصّصة لحذف دفعة كاملة من واجهة الدفعات.

        هنا المستخدم اختار دفعة بعينها، لذلك نخفض عتبة batch حتى لا نهبط لمسار
        الحذف الفردي بدون داعٍ.
        '''
            strategy = self._resolve_usermanager_strategy(router)
            if not requested_count:
                requested_count
            requested = max(0, int(0))
            overrides = dict(self._usermanager_delete_cycle_env_overrides(requested_count = requested_count, router = router))
            if requested <= 1:
                return overrides
            delete_batch_size = None(max(4, requested), 32)
            v7_delete_batch_size = min(max(4, requested), 16)
            overrides.update({
                'MKCARDS_UM_DELETE_DIRECT_BATCH': '1',
                'MKCARDS_UM_DELETE_DIRECT_BATCH_THRESHOLD': '2',
                'MKCARDS_UM_DELETE_DIRECT_BATCH_SIZE': str(delete_batch_size),
                'MKCARDS_UM_DELETE_NUMERIC_TARGETED_LOOKUP_LIMIT': str(min(max(12, requested), 96)),
                'MKCARDS_UM_DELETE_USE_ROUTER_IDMAP': '0',
                'MKCARDS_UM_DELETE_IDMAP_THRESHOLD': str(max(32, requested)),
                'MKCARDS_UM_V7_DELETE_DIRECT_BATCH_THRESHOLD': '2',
                'MKCARDS_UM_V7_DELETE_DIRECT_BATCH_SIZE': str(v7_delete_batch_size),
                'MKCARDS_UM_V7_DELETE_PROBE_BEFORE_REMOVE': '0',
                'MKCARDS_UM_DELETE_PRECLOSE_RESOURCES': '0',
                'MKCARDS_UM_DELETE_VERIFY_AFTER_REMOVE': '0',
                'MKCARDS_UM_DELETE_BATCH_VERIFY': '0' })
        # WARNING: Decompyle incomplete

        _run_with_env_overrides = (lambda env_overrides = None, fn = None: pass# WARNING: Decompyle incomplete
)()
        
        def _usermanager_provision_script_activation_env_overrides(self = None, *, router, requested_count):
            strategy = self._resolve_usermanager_strategy(router)
            if not requested_count:
                requested_count
            requested = max(1, int(0))
            
            def _ros6_strategy_chunk(total = None):
                if total <= 49:
                    return max(1, total)
                if None <= 400:
                    return 48
                return min(max(128, int(math.ceil(total / 3))), 256)

            v6_fast_activation_batch = max(32, min(requested, 768))
            v6_fast_activation_threshold = min(v6_fast_activation_batch, max(12, requested // 2))
        # WARNING: Decompyle incomplete

        
        def _usermanager_domain_provision_env_overrides(self = None, *, requested_count, router):
            if not requested_count:
                requested_count
            requested = max(1, int(0))
            script_chunk_size = min(200, max(64, requested))
            direct_batch_size = max(4, requested)
        # WARNING: Decompyle incomplete

        
        def _usermanager_v7_provision_progress_env_overrides(self = None, *, router, requested_count):
            strategy = self._resolve_usermanager_strategy(router)
        # WARNING: Decompyle incomplete

        
        def _usermanager_cloud_latency_env_overrides(self = None, *, router, requested_count, operation):
            '''Reduce redundant RouterOS round-trips on the high-latency Cloud path.

        Successful temporary scripts remove their own exact runtime objects,
        while the controller performs a broad cleanup after operation errors
        and on logout.  Repeating that broad scan before every Cloud mutation
        adds several WAN round-trips without improving the normal success path.
        '''
            if not self._router_uses_cloud_connection(router):
                return { }
            if not requested_count:
                requested_count
            count = None(1, int(0))
            if not operation:
                operation
            normalized_operation = str('provision').strip().casefold()
            progress_step = max(1, int(math.ceil(count / 12)))
            overrides = {
                'MKCARDS_UM_SKIP_RUNTIME_CLEANUP': '1',
                'MKCARDS_UM_REOPEN_BEFORE_ACTIVATE': '0',
                'MKCARDS_UM_PROGRESS_TARGET_STEPS': '1',
                'MKCARDS_UM_ADD_PROGRESS_BATCH_THRESHOLD': '2',
                'MKCARDS_UM_ADD_PROGRESS_BATCH_SIZE': str(progress_step),
                'MKCARDS_UM_ACTIVATE_PROGRESS_BATCH_THRESHOLD': '2',
                'MKCARDS_UM_ACTIVATE_PROGRESS_BATCH_SIZE': str(progress_step) }
            if normalized_operation == 'provision':
                cloud_chunk = min(max(64, count), 256)
                overrides.update({
                    'MKCARDS_UM_ADD_SCRIPT_CHUNK_SIZE': str(cloud_chunk),
                    'MKCARDS_UM_SCRIPT_CHUNK_SIZE': str(cloud_chunk),
                    'MKCARDS_UM_ADD_SCRIPT_ITEM_DELAY_MS': '2',
                    'MKCARDS_UM_ADD_SCRIPT_BURST_EVERY': '32',
                    'MKCARDS_UM_ADD_SCRIPT_BURST_DELAY_MS': '30',
                    'MKCARDS_UM_CURRENT_V6_SCRIPT_ITEM_DELAY_MS': '2',
                    'MKCARDS_UM_CURRENT_V6_SCRIPT_BURST_EVERY': '32',
                    'MKCARDS_UM_CURRENT_V6_SCRIPT_BURST_DELAY_MS': '30',
                    'MKCARDS_UM_CURRENT_V6_ACTIVATE_STAGE_COOLDOWN_MS': '0',
                    'MKCARDS_UM_SCRIPT_TARGET_CPU_PERCENT': '0',
                    'MKCARDS_UM_ADD_SCRIPT_TARGET_CPU_PERCENT': '0' })
                return overrides
            if None == 'delete':
                overrides.update({
                    'MKCARDS_UM_DELETE_SCRIPT_CHUNK_SIZE': str(min(max(64, count), 192)),
                    'MKCARDS_UM_DELETE_SCRIPT_ITEM_DELAY_MS': '10',
                    'MKCARDS_UM_DELETE_SCRIPT_BURST_EVERY': '32',
                    'MKCARDS_UM_DELETE_SCRIPT_BURST_DELAY_MS': '80',
                    'MKCARDS_UM_DELETE_CPU_TARGET_PERCENT': '0' })
                return overrides
            if None == 'profile_change':
                overrides.update({
                    'MKCARDS_UM_CHANGE_PROFILE_DIRECT_BATCH': '1',
                    'MKCARDS_UM_CHANGE_PROFILE_DIRECT_BATCH_THRESHOLD': '2',
                    'MKCARDS_UM_CHANGE_PROFILE_DIRECT_BATCH_SIZE': '64',
                    'MKCARDS_UM_CHANGE_PROFILE_BATCH_DELAY_MS': '0',
                    'MKCARDS_UM_CHANGE_PROFILE_ITEM_DELAY_MS': '0',
                    'MKCARDS_UM_CHANGE_PROFILE_BURST_EVERY': '0',
                    'MKCARDS_UM_CHANGE_PROFILE_BURST_DELAY_MS': '0' })
            return overrides

        
        def _usermanager_safe_activation_env_overrides(self = None, *, profile_change, router):
            '''إعدادات تهدئة افتراضية لمسارات User Manager الثقيلة.

        نستخدم القيم نفسها في التفعيل العادي، ومع تغيير الباقة على v7 نسمح
        بمسار batch أسرع لأن الأوامر الرسمية المدعومة تتعامل جيداً مع هذا النمط.
        '''
            strategy = self._resolve_usermanager_strategy(router)
        # WARNING: Decompyle incomplete

        
        def _resolve_usermanager_strategy(self = None, router = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _change_plan_with_legacy_v6_speed_stage(self = None, *, router, router_id, plan_id, batch_id, progress):
            pass
        # WARNING: Decompyle incomplete

        _add_cards_plan_range_key = (lambda plan_id = None: try:
normalized = int(plan_id)if normalized > 0:
str(normalized)Noneexcept (TypeError, ValueError):
None)()
        
        def _add_cards_plan_ranges(self = None, options_key = None):
            options = self.settings.get(options_key)
            raw_ranges = options.get('plan_card_ranges') if isinstance(options, dict) else None
            if not isinstance(raw_ranges, dict):
                return { }
            ranges = None
        # WARNING: Decompyle incomplete

        
        def _get_add_cards_plan_range(self = None, *, options_key, plan_id):
            key = self._add_cards_plan_range_key(plan_id)
        # WARNING: Decompyle incomplete

        
        def get_usermanager_add_card_range(self = None, plan_id = None):
            return self._get_add_cards_plan_range(options_key = 'usermanager_add_options', plan_id = plan_id)

        
        def get_hotspot_add_card_range(self = None, plan_id = None):
            return self._get_add_cards_plan_range(options_key = 'hotspot_add_options', plan_id = plan_id)

        
        def persist_usermanager_add_options(self = None):
            '''حفظ آخر اختيارات نموذج إضافة كروت اليوزرمنجر.'''
            plan_ranges = self._add_cards_plan_ranges('usermanager_add_options')
            range_key = self._add_cards_plan_range_key(self.state.usermanager_selected_plan_id)
        # WARNING: Decompyle incomplete

        
        def _schedule_usermanager_add_options_save(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def persist_hotspot_add_options(self = None):
            '''حفظ آخر اختيارات نموذج إضافة كروت الهوستبوت.'''
            plan_ranges = self._add_cards_plan_ranges('hotspot_add_options')
            range_key = self._add_cards_plan_range_key(self.state.hotspot_selected_plan_id)
        # WARNING: Decompyle incomplete

        
        def _schedule_hotspot_add_options_save(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_card_designs_store_save(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_plan_card_design_map_save(self = None):
            pass
        # WARNING: Decompyle incomplete

        _is_destroyed_flet_session_error = (lambda error = None: if isinstance(error, RuntimeError):
isinstance(error, RuntimeError)bool(str(error).strip().casefold().rstrip('.') == 'an attempt to fetch destroyed session'))()
        
        def _track_async_handle(self = None, handle = None):
            '''الاحتفاظ بمقبض المهمة حتى تنتهي بدلاً من تركها عرضة لجمع القمامة مبكراً.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _safe_run_task(self = None, coro_fn = None, *args):
            '''تشغيل coroutine بشكل آمن ومضمون على حلقة أحداث Flet من أي خيط.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _focus_app_window_for_file_picker(self = None):
            '''Best-effort focus nudge before opening native/Flet file dialogs on Windows.'''
            if os.name != 'nt':
                return None
            window = getattr(self.page, 'window', None)
        # WARNING: Decompyle incomplete

        
        async def _focus_app_window_for_file_picker_async(self = None):
            '''Async focus nudge for Flet window methods that may return coroutines.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def _prepare_native_external_window_async(self = None):
            '''Let native PDF/FilePicker windows take focus instead of opening behind Flet.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _get_um_secondary_sync_lock(self = None, *, router_id):
            rid = int(router_id)
            lock = self._um_secondary_sync_locks.get(rid)
        # WARNING: Decompyle incomplete

        
        def _next_um_secondary_sync_generation(self = None, *, router_id):
            rid = int(router_id)
            if not self._um_secondary_sync_generations.get(rid, 0):
                self._um_secondary_sync_generations.get(rid, 0)
            generation = int(0) + 1
            self._um_secondary_sync_generations[rid] = generation
            return generation

        
        def _current_um_secondary_sync_generation(self = None, *, router_id):
            if not self._um_secondary_sync_generations.get(int(router_id), 0):
                self._um_secondary_sync_generations.get(int(router_id), 0)
            return int(0)

        _um_card_mutation_priority = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        
        def _is_um_card_mutation_active(self = None, *, router_id):
            self._um_card_mutation_lock
            if not self._um_card_mutation_active_by_router.get(int(router_id), 0):
                self._um_card_mutation_active_by_router.get(int(router_id), 0)
            None(None, None)
            return 
            with None:
                if not None, int(0) > 0:
                    pass

        
        async def _wait_for_um_card_mutation_idle(self = None, *, router_id, reason):
            pass
        # WARNING: Decompyle incomplete

        
        def _run_um_secondary_sync_job(self = None, *, generation, job):
            rid = int(job.router_id)
            log = logging.getLogger('mkcards')
            lock = self._get_um_secondary_sync_lock(router_id = rid)
            lock
            current_generation = self._current_um_secondary_sync_generation(router_id = rid)
            if generation != current_generation:
                log.info('um_sync: secondary job skipped stale router_id=%s generation=%s current=%s', rid, generation, current_generation)
                None(None, None)
                return False
        # WARNING: Decompyle incomplete

        
        def _schedule_um_secondary_sync_job(self = None, *, job):
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_um_deferred_snapshot_persist(self = None, *, router, router_id, initial_um_base, include_sessions, low_cpu, save_snapshot_backup, after_persist):
            '''Deprecated compatibility hook; deferred snapshot persistence is disabled.'''
            rid = int(router_id)
            _ = (router, initial_um_base, include_sessions, low_cpu, save_snapshot_backup, after_persist)
            logging.getLogger('mkcards').info('um_sync: deferred snapshot persist disabled; using inline desktop path router_id=%s', rid)

        
        def _finalize_um_primary_sync(self = None, *, result, refresh_manage_cards, refresh_views, refresh_router_overview):
            self._schedule_um_secondary_sync_job(job = result.secondary_job)
        # WARNING: Decompyle incomplete

        
        async def _persist_deferred_um_api_users(self = None, *, result, router, router_id):
            '''Commit the name index and raw response; details remain lazy.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _finalize_fast_um_users_table_sync(self = None, *, result, router_id):
            '''إنهاء مزامنة المستخدمين دون إطلاق قراءات محلية تابعة.'''
            rid = int(router_id)
        # WARNING: Decompyle incomplete

        
        def _mark_um_interface_data_loading(self = None, *, router_id):
            pass
        # WARNING: Decompyle incomplete

        
        def _maybe_clear_um_interface_data_loading(self = None):
            selected_router_id = getattr(self.state, 'selected_router_id', None)
        # WARNING: Decompyle incomplete

        
        def is_um_interface_data_loading(self = None, *, router_id):
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_main_content_reveal(self = None):
            '''إظهار محتوى الصفحة بسلاسة بعد إعادة البناء أو تبديل القسم.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _nav_log_route(self = None):
            suppress(Exception)
            if not self._route_for_current_state():
                self._route_for_current_state()
            if not str('').strip():
                str('').strip()
            None(None, None)
            return 
            with None:
                if not None, '-':
                    pass
            return '-'

        
        def _nav_log_stack(self = None):
            suppress(Exception)
            None(None, None)
            return 
            with None:
                if not None, compact_stack(self._route_stack_for_current_state()):
                    pass
            return []

        
        def _nav_log_history(self = None):
            suppress(Exception)
            None(None, None)
            return 
            with None:
                if not None, compact_stack(self._current_navigation_history()):
                    pass
            return []

        
        def _nav_log_start_transition(self = None, *, trigger, target, extra):
            if not nav_logs_enabled():
                return None
            now_ms = nav_monotonic_ms()
            current = self._nav_log_route()
            if not target:
                target
            if not str('-').strip():
                str('-').strip()
            target_text = '-'
            (last_ms, count) = self._nav_log_recent_clicks.get(target_text, (0, 0))
            count = count + 1 if now_ms - last_ms <= 900 else 1
            self._nav_log_recent_clicks[target_text] = (now_ms, count)
            if not getattr(self, '_nav_log_sequence', 0):
                getattr(self, '_nav_log_sequence', 0)
            self._nav_log_sequence = int(0) + 1
            trace = {
                'id': self._nav_log_sequence,
                'trigger': trigger,
                'target': target_text,
                'source': current,
                'started_ms': now_ms,
                'click_count': count,
                'update_count': 0,
                'build_started_ms': 0,
                'build_finished_ms': 0,
                'update_started_ms': 0,
                'done': False }
            self._nav_log_active = trace
            if not extra:
                extra
            fields = dict({ })
        # WARNING: Decompyle incomplete

        
        def _nav_log_set_target(self = None, target = None):
            trace = getattr(self, '_nav_log_active', None)
            if not isinstance(trace, dict):
                return None
            if not target:
                target
            if not str('-').strip():
                str('-').strip()
            target_text = '-'
            trace['target'] = target_text
            nav_log_event('NAV_TARGET_RESOLVED', id = trace.get('id'), target = target_text)

        
        def _nav_log_ignored(self = None, *, reason, target):
            trace = getattr(self, '_nav_log_active', None)
            if not target:
                target
            nav_log_event('NAV_CLICK_IGNORED', logging.WARNING, id = trace.get('id') if isinstance(trace, dict) else None, reason = reason, target = trace.get('target') if isinstance(trace, dict) else None, page = self._nav_log_route())
            if isinstance(trace, dict):
                trace['done'] = True
            self._nav_log_active = None

        
        def _nav_log_build_start(self = None, *, source):
            trace = getattr(self, '_nav_log_active', None)
            if not isinstance(trace, dict) or nav_logs_enabled():
                return None
            now_ms = nav_monotonic_ms()
            if not trace.get('build_started_ms', 0):
                trace.get('build_started_ms', 0)
            if not float(0):
                trace['build_started_ms'] = now_ms
                nav_log_event('NAV_BUILD_START', id = trace.get('id'), source = source, target = trace.get('target'), page = self._nav_log_route())
                return None

        
        def _nav_log_build_end_if_needed(self = None, *, source):
            trace = getattr(self, '_nav_log_active', None)
            if not isinstance(trace, dict) or nav_logs_enabled():
                return None
            if not trace.get('build_started_ms', 0):
                trace.get('build_started_ms', 0)
            started = float(0)
            if started:
                if not trace.get('build_finished_ms', 0):
                    trace.get('build_finished_ms', 0)
                if float(0):
                    return None
            now_ms = nav_monotonic_ms()
            duration = max(0, now_ms - started)
            trace['build_finished_ms'] = now_ms
            nav_log_event('NAV_BUILD_END', id = trace.get('id'), source = source, target = trace.get('target'), duration_ms = duration)
            if not trace.get('target'):
                trace.get('target')
            nav_log_perf('PERF', target = str(''), duration_ms = duration, phase = 'build')

        
        def _nav_log_update_start(self = None, *, source):
            pass
        # WARNING: Decompyle incomplete

        
        def _nav_log_update_end(self = None, update_trace = None):
            if not isinstance(update_trace, dict) or nav_logs_enabled():
                return None
            if not update_trace.get('started_ms', 0):
                update_trace.get('started_ms', 0)
            duration = max(0, nav_monotonic_ms() - float(0))
            trace = getattr(self, '_nav_log_active', None)
            if bool(update_trace.get('active')) or duration >= 300:
                nav_log_event('NAV_UPDATE_END', logging.WARNING if duration >= 300 else logging.INFO, id = update_trace.get('trace_id'), source = update_trace.get('source'), page = update_trace.get('route'), duration_ms = duration)
            if not update_trace.get('route'):
                update_trace.get('route')
            nav_log_perf('PERF', target = str(''), duration_ms = duration, phase = 'update', source = update_trace.get('source'))
            if isinstance(trace, dict):
                if not bool(trace.get('done', False)):
                    self._nav_log_finish_transition(status = 'done')
                    return None
                return None

        
        def _nav_log_update_error(self = None, update_trace = None, exc = None):
            if not update_trace:
                update_trace
            if not { }.get('source'):
                { }.get('source')
            if not update_trace:
                update_trace
            nav_log_exception('NAV_EXCEPTION', exc, function = str('page.update'), page = self._nav_log_route(), id = { }.get('trace_id'))
            trace = getattr(self, '_nav_log_active', None)
            if isinstance(trace, dict):
                self._nav_log_finish_transition(status = 'error')
                return None

        
        def _nav_log_finish_transition(self = None, *, status):
            trace = getattr(self, '_nav_log_active', None)
            if isinstance(trace, dict) or bool(trace.get('done', False)):
                return None
            now_ms = nav_monotonic_ms()
            if not trace.get('started_ms', now_ms):
                trace.get('started_ms', now_ms)
            total = max(0, now_ms - float(now_ms))
            if not trace.get('target'):
                trace.get('target')
            target = str('')
            trace['done'] = True
            nav_log_event('NAV_DONE' if status == 'done' else 'NAV_ERROR', logging.ERROR if status == 'error' else logging.INFO, id = trace.get('id'), target = target, current = self._nav_log_route(), total_ms = total, update_count = trace.get('update_count'), stack = self._nav_log_stack())
            nav_log_perf('PERF', target = target, duration_ms = total, phase = 'navigation')
            self._nav_log_last_completed_route = self._nav_log_route()
            self._nav_log_active = None

        
        def _iter_local_interface_names(self = None):
            '''جمع أسماء الواجهات محليًا بدون الاعتماد على مكتبات أندرويد اختيارية.'''
            names = set()
            
            try:
                for _index, name in socket.if_nameindex():
                    if not name:
                        name
                    normalized = str('').strip().lower()
                    if not normalized:
                        continue
                        
                        try:
                            names.add(normalized)
                            continue
                            
                            try:
                                for name in os.listdir('/sys/class/net'):
                                    if not name:
                                        name
                                    normalized = str('').strip().lower()
                                    if not normalized:
                                        continue
                                        
                                        try:
                                            names.add(normalized)
                                            continue
                                            
                                            try:
                                                fh = open('/proc/net/dev', 'r', encoding = 'utf-8', errors = 'ignore')
                                                for raw_line in fh:
                                                    if ':' not in raw_line:
                                                        continue
                                                    name = raw_line.split(':', 1)[0].strip().lower()
                                                    if not name:
                                                        continue
                                                    if not name not in frozenset({'inter-|', 'face'}):
                                                        continue
                                                    names.add(name)
                                                
                                                try:
                                                    None(None, None)
                                                    return sorted(names)
                                                    except Exception:
                                                        ex = None
                                                        logging.getLogger('mkcards').info('vpn_detect: socket.if_nameindex probe failed (%s)', ex)
                                                        ex = None
                                                        del ex
                                                        continue
                                                        ex = None
                                                        del ex
                                                    except Exception:
                                                        ex = None
                                                        logging.getLogger('mkcards').info('vpn_detect: /sys/class/net probe failed (%s)', ex)
                                                        ex = None
                                                        del ex
                                                        continue
                                                        ex = None
                                                        del ex
                                                    with None:
                                                        if not None:
                                                            pass
                                                    
                                                    try:
                                                        continue
                                                    except Exception:
                                                        ex = None
                                                        logging.getLogger('mkcards').info('vpn_detect: /proc/net/dev probe failed (%s)', ex)
                                                        ex = None
                                                        del ex
                                                        return sorted(names)
                                                        ex = None
                                                        del ex








        
        def _is_vpn_connection_active(self = None):
            '''التحقق من وجود VPN فعّال على أندرويد الأصلي قبل محاولة الاتصال بالراوتر.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _close_vpn_blocked_dialog(self = None, _e = None):
            dialog = self._vpn_blocked_dialog
            self._vpn_blocked_dialog_open = False
            self._vpn_blocked_dialog = None
            suppress(Exception)
        # WARNING: Decompyle incomplete

        
        def _show_vpn_blocked_dialog(self = None):
            if self._vpn_blocked_dialog_open:
                return None
            self._vpn_blocked_dialog_open = True
            dialog = ft.AlertDialog(modal = True, on_dismiss = self._close_vpn_blocked_dialog, title = ft.Row(controls = [
                ft.Icon(getattr(ft.Icons, 'VPN_LOCK_ROUNDED', ft.Icons.SHIELD_OUTLINED), size = 22, color = ft.Colors.RED_400),
                ft.Text(self.t('vpn_blocked_title'))], spacing = 10, tight = True), content = ft.Container(width = min(520, self.bounded_width(620, horizontal_margin = 44)), content = ft.Text(self.t('err_vpn_active_blocked'), size = 13, color = ft.Colors.ON_SURFACE, text_align = ft.TextAlign.RIGHT if self.page.rtl else ft.TextAlign.LEFT)), actions = [
                ft.FilledButton(content = ft.Text(self.t('close')), on_click = self._close_vpn_blocked_dialog)], actions_alignment = ft.MainAxisAlignment.END)
            self._vpn_blocked_dialog = dialog
            self.show_dialog(dialog)
            suppress(Exception)
            self.page.update()
            None(None, None)
            return None
            with None:
                if not None:
                    pass

        
        def _router_allows_vpn_connection(self = None, router = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _router_uses_domain_mode(self = None, router = None):
            '''Return whether the active connection was opened in domain mode.

        A domain-mode login can intentionally contain an IP address (for
        example, a tunnel endpoint), so inspecting ``router.host`` alone is
        not sufficient.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        def is_usermanager_domain_mode(self = None, *, router_id):
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def _assert_vpn_not_active(self = None, router = None):
            if not self._is_vpn_connection_active():
                return None
            if self._router_allows_vpn_connection(router):
                return None
            raise ValueError(self.t('err_vpn_active_blocked'))

        
        def _ensure_vpn_not_active_for_login(self = None, router = None):
            '''منع بدء الدخول عند وجود VPN مع إظهار الرسالة الصريحة للمستخدم.'''
            if not self._is_vpn_connection_active():
                return True
            if self._router_allows_vpn_connection(router):
                return True
            self._show_vpn_blocked_dialog()
            return False

        
        def _sync_android_views_in_place(self = None):
            '''تحديث route stack الحالي دون إعادة تهيئة كل واجهات أندرويد من الصفر.'''
            if not self.is_android_platform():
                return False
            
            try:
                if not getattr(self.page, 'views', None):
                    getattr(self.page, 'views', None)
                existing_views = list([])
                if not existing_views:
                    return False
                    
                    try:
                        target_stack = self._route_stack_for_current_state()
                        active_view = existing_views[-1]
                        active_view.route = target_stack[-1]
                        active_view.padding = 0
                        active_view.spacing = 0
                        self._configure_android_active_view_back_guard(active_view)
                        self.page.views = [
                            active_view]
                        target_route = target_stack[-1]
                        self._android_synced_route = target_route
                        suppress(Exception)
                        self.page.route = target_route
                        
                        try:
                            None(None, None)
                            return True
                            with None:
                                if not None:
                                    pass
                            
                            try:
                                return True
                                
                                try:
                                    pass
                                except Exception:
                                    ex = None
                                    self.log_exception(ex, context = 'android_views_in_place')
                                    ex = None
                                    del ex
                                    return False
                                    ex = None
                                    del ex






        
        def _sync_android_views_for_current_state(self = None):
            '''مزامنة Android views بعد تغيّر الحالة، مع fallback عند تغيّر طول الـ stack.'''
            if not self.is_android_platform():
                return None
            if self._sync_android_views_in_place():
                return None
            if not getattr(self.page, 'views', None):
                getattr(self.page, 'views', None)
            existing_views = list([])
            active_view_source = existing_views[-1] if existing_views else None
            self._finalize_android_views(active_view_source = active_view_source)

        
        def _ensure_overlay_control(self = None, control = None):
            '''تثبيت عنصر غير مرئي داخل `page.overlay` عند الحاجة.

        بعض عناصر Flet غير المرئية مثل FilePicker و PermissionHandler تحتاج أن
        تكون مرتبطة بالصفحة قبل استدعاء دوالها، خصوصاً على الهاتف.
        '''
            service_cls = None
            suppress(Exception)
            _FletService = Service
            import flet.controls.services.service
            service_cls = _FletService
            None(None, None)
        # WARNING: Decompyle incomplete

        _normalize_connectivity_types = (lambda values = None: normalized = []if not values:
valuesfor value in []:
raw = getattr(value, 'value', value)if not raw:
rawtext = str('').strip().lower()if not text:
continueif not text not in normalized:
continuenormalized.append(text)tuple(normalized))()
        
        def _is_confirmed_network_disconnected(self = None):
            types = self._normalize_connectivity_types(getattr(self, '_connectivity_types', ()))
            if getattr(self, '_connectivity_state_initialized', False):
                getattr(self, '_connectivity_state_initialized', False)
                if types:
                    types
            return bool(set(types).issubset({
                'none',
                'connectivitytype.none'}))

        
        def _update_connectivity_types(self = None, values = None):
            normalized = self._normalize_connectivity_types(values)
            was_initialized = self._connectivity_state_initialized
            was_connected = self._connectivity_connected
        # WARNING: Decompyle incomplete

        
        def _show_connectivity_change_notice(self = None, *, connected):
            '''Show a small independent network toast without replacing operation notices.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _ensure_connectivity_service(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _on_connectivity_change(self = None, e = None):
            values = getattr(e, 'connectivity', None)
            self._update_connectivity_types(values)

        
        def _refresh_connectivity_state(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _remove_overlay_control(self = None, control = None):
            '''إزالة عنصر غير مرئي من `page.overlay` عند الحاجة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _reset_picker_control(self = None, attr_name = None):
            '''تحرير FilePicker مسجّل على الصفحة لإعادة إنشائه نظيفاً عند الحاجة.'''
            picker = getattr(self, attr_name, None)
        # WARNING: Decompyle incomplete

        
        def _picker_resume_guard_active(self = None):
            if not getattr(self, '_picker_resume_guard_until', 0):
                getattr(self, '_picker_resume_guard_until', 0)
            deadline = float(0)
            return time.monotonic() < deadline

        
        def _arm_picker_resume_guard(self = None, cooldown_s = None):
            self._picker_resume_guard_until = time.monotonic() + max(0, float(cooldown_s))

        
        async def _settle_mobile_picker(self = None, attr_name = None):
            '''تهدئة قصيرة بعد الرجوع من منتقي النظام لتجنب ghost taps على Android.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _normalize_picker_files_result(self = None, value = None):
            '''تطبيع نتيجة `FilePicker.pick_files()` عند رجوع حقول إضافية غير مدعومة.

        بعض إصدارات عميل Flet على الهاتف تُرجع كائنات ملفات تحتوي حقولاً إضافية
        مثل `bytes`. بعض إصدارات مكتبة Python لا تعرف هذا الحقل داخل
        `FilePickerFile` فتفشل قبل أن تصل النتيجة إلى التطبيق.
        '''
            if not isinstance(value, list):
                return value
            normalized = None
        # WARNING: Decompyle incomplete

        
        async def _picker_pick_files_compat(self = None, picker = None, **kwargs):
            '''استدعاء متوافق لـ `pick_files()` عبر إصدارات Flet المختلفة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _upload_storage_dir(self = None):
            if not os.environ.get('MKCARDS_UPLOAD_DIR', ''):
                os.environ.get('MKCARDS_UPLOAD_DIR', '')
            raw = str('').strip()
            if raw:
                path = Path(raw)
            else:
                path = self.config.data_dir / 'uploads'
            path.mkdir(parents = True, exist_ok = True)
            return path

        
        async def _upload_picked_file_via_picker(self = None, picker = None, file_obj = None, *, subdir, default_name):
            '''رفع الملف المختار من العميل إلى upload_dir ثم قراءته محلياً.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def pick_local_file_async(self = None, *, dialog_title, allowed_extensions):
            '''اختيار ملف عام من النظام مع دعم Android/iOS عبر FilePicker.'''
            pass
        # WARNING: Decompyle incomplete

        
        def show_snack(self = None, message = None, *, error, success, force_snackbar, duration_s, action_label, on_action):
            '''عرض إشعار سريع أعلى الشاشة لكل رسائل التطبيق.'''
            pass
        # WARNING: Decompyle incomplete

        
        def show_dialog(self = None, dialog = None):
            '''عرض نافذة مع تحسينات شكلية واستجابة مناسبة للشاشات الصغيرة.'''
            self.prepare_dialog(dialog)
            self.page.show_dialog(dialog)

        
        def update_controls(self = None, *, page_fallback, *controls):
            '''تحديث جزء محدد من الشجرة أولاً بدل إعادة رسم الصفحة كاملة كل مرة.'''
            updated = False
            seen = set()
        # WARNING: Decompyle incomplete

        
        def prepare_dialog(self = None, dialog = None):
            '''تطبيق تحسينات شكلية/تجاوبية موحدة على الحوارات قبل عرضها.'''
            self.apply_dark_label_styles(dialog)
            if not isinstance(dialog, ft.AlertDialog) and bool(getattr(dialog, '_mkcards_skip_dialog_chrome', False)):
                self._style_alert_dialog(dialog)
            return dialog

        
        def _dialog_has_scrollable_content(self = None, root = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _fit_dialog_controls(self = None, root = None, *, max_width, max_height):
            pass
        # WARNING: Decompyle incomplete

        
        def _style_alert_dialog(self = None, dialog = None):
            if not self.is_mobile_platform():
                self.is_mobile_platform()
            compact = self.is_compact_view(1040)
            surface_color = ft.Colors.SURFACE_CONTAINER_HIGH if self.state.theme == 'dark' else WALLET_SURFACE
            border_color = ft.Colors.with_opacity(0.12, ft.Colors.WHITE) if self.state.theme == 'dark' else ft.Colors.with_opacity(0.62, WALLET_BORDER)
            dialog.inset_padding = ft.Padding.symmetric(horizontal = 12 if compact else 24, vertical = 16 if compact else 24)
        # WARNING: Decompyle incomplete

        
        def show_banner(self = None, message = None, *, error, duration_s):
            '''عرض إشعار بنمط Banner أعلى الصفحة مع إغلاق تلقائي.'''
            pass
        # WARNING: Decompyle incomplete

        _format_sync_elapsed = (lambda seconds = None: total_seconds = max(0, int(seconds))(hours, rem) = divmod(total_seconds, 3600)(minutes, secs) = divmod(rem, 60)if hours > 0:
f'''{hours}:{minutes:02d}:{secs:02d}'''f'''{None:02d}:{secs:02d}''')()
        
        async def _animate_sync_dialog_in(self = None, ui = None):
            '''رسم إطار البداية أولاً ثم إدخال طبقة المزامنة بدون قفزة بصرية.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def _animate_sync_dialog_out(self = None, dialog = None, card = None, icon_wrap = ('dialog', 'ft.Control', 'card', 'ft.Container', 'icon_wrap', 'ft.Container', 'return', 'None')):
            '''إخفاء طبقة المزامنة تدريجياً قبل فصلها من overlay.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _show_um_background_sync_notice(self = None, title = None):
            '''إظهار دايلوق مزامنة فوق الصفحة بعد الدخول أثناء مزامنة User Manager الخلفية.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _client_api_sync_expiry_warning(self = None, session = None, *, now):
            '''Return the active account warning displayed inside the sync dialog.

        The already verified session is the source, so showing this warning
        never adds another control-server request to the login path.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        async def _wait_for_um_background_sync_notice_first_paint(self = None, notice = None):
            '''Give Flutter one visible frame before the RouterOS API sync starts.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _update_um_background_sync_notice(self, notice, done, total = None, bytes_done = None, bytes_total = None, message = ('notice', '_BackgroundSyncNotice | None', 'done', 'int', 'total', 'int', 'bytes_done', 'int', 'bytes_total', 'int', 'message', 'str | None', 'return', 'None')):
            if not notice:
                notice
            active = self._um_background_sync_notice
        # WARNING: Decompyle incomplete

        
        def _show_post_login_data_refresh_notice(self = None):
            '''إظهار مؤشر تحميل خفيف مستقل بعد اكتمال مزامنة تسجيل الدخول.'''
            dark_theme = bool(self.state.theme == 'dark')
            accent = wallet_accent_blue(dark_theme)
            surface = '#172033' if dark_theme else '#FFFFFF'
            text_color = '#F8FAFC' if dark_theme else '#172033'
            outline = ft.Colors.with_opacity(0.3 if dark_theme else 0.18, accent)
            ring = ft.ProgressRing(width = 28, height = 28, stroke_width = 3, color = accent)
            label = ft.Text(self.t('post_login_updating_data'), size = 14, weight = ft.FontWeight.W_700, color = text_color, text_align = ft.TextAlign.CENTER)
            row_controls = [
                ring,
                label]
            if bool(getattr(self.page, 'rtl', False)):
                row_controls.reverse()
            card = ft.Container(padding = ft.Padding.symmetric(horizontal = 20, vertical = 15), border_radius = 18, bgcolor = surface, border = ft.Border.all(1, outline), shadow = wallet_soft_shadow(0.12 if dark_theme else 0.08, blur = 20, y = 7), content = ft.Row(controls = row_controls, spacing = 12, tight = True, vertical_alignment = ft.CrossAxisAlignment.CENTER))
            overlay = ft.Container(expand = True, visible = True, alignment = ft.Alignment.CENTER, bgcolor = ft.Colors.with_opacity(0.1 if dark_theme else 0.06, ft.Colors.BLACK), content = card)
            notice = _PostLoginDataRefreshNotice(overlay = overlay, ring = ring, label = label)
            self._post_login_data_refresh_notice = notice
            
            try:
                self._ensure_overlay_control(overlay)
                self.page.update()
                return notice
            except Exception:
                self._post_login_data_refresh_notice = None
                return None


        
        async def _wait_for_post_login_data_refresh(self = None, *, router_id, wait_for_um_users_table, minimum_visible_s, timeout_s):
            '''إبقاء انيميشن التحديث ظاهراً حتى تجهز البيانات وتُرسم الواجهة.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def _wait_for_post_login_um_users_table(self = None, *, router_id):
            '''انتظار اكتمال جدول مستخدمي UM قبل تحديث الواجهات وفك حارس الإضافة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _dismiss_post_login_data_refresh_notice(self = None, notice = None):
            '''إغلاق مؤشر تحديث البيانات الخفيف.'''
            if not notice:
                notice
            active = self._post_login_data_refresh_notice
        # WARNING: Decompyle incomplete

        
        async def _finish_sync_notice_then_show_post_login_data_refresh(self = None, notice = None, message = None):
            '''عرض نجاح المزامنة لثانية، ثم فتح تحميل تحديث البيانات كإشعار مستقل.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _finish_um_background_sync_notice(self = None, notice = None, message = None, *, error, auto_close_s):
            pass
        # WARNING: Decompyle incomplete

        
        def show_popup(self = None, message = None, *, error, duration_s):
            '''عرض إشعار منبثق سريع (AlertDialog غير معطّل) مع إغلاق تلقائي.'''
            pass
        # WARNING: Decompyle incomplete

        
        def show_message_dialog(self = None, message = None, *, title, error, action_label, on_action, action_icon):
            '''عرض رسالة واضحة داخل حوار مباشر عندما لا يكفي الإشعار العابر.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _security_guard_context(self = None, *, reason):
            session = getattr(self, '_client_api_session', None)
            profile = getattr(self, '_client_api_profile', None)
            gate = getattr(self, '_client_api_gate', None)
            settings = getattr(gate, 'settings', None)
            state = getattr(self, 'state', None)
            selected_router_id = getattr(state, 'selected_router_id', None)
            router = None
        # WARNING: Decompyle incomplete

        
        def _notify_security_guard_admin(self = None, report = None):
            '''Queue telemetry without blocking the UI or retaining a local log.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _show_security_guard_observation_dialog(self = None, report = None):
            '''Show a terminal warning for a locally observed security indicator.

        The dialog is deliberately independent from telemetry delivery. A local
        observation can stop this process, but only the control server may make
        a persistent account/device restriction decision.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        def _activate_security_lock(self = None, report = None, *, rebuild):
            self._security_guard_report = report
            self._security_guard_terminal_close_required = True
            self.state.screen = 'security_lock'
            queued = False
            suppress(Exception)
            queued = self._notify_security_guard_admin(report)
            None(None, None)
            self._stop_client_api_session(logout_remote = not queued)
            customer_session = getattr(self, '_customer_auth_session', None)
            self._customer_auth_session = None
        # WARNING: Decompyle incomplete

        
        def _revoke_security_customer_session(self = None, session = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _collect_security_guard_in_worker(self = None, context = None):
            pass
        # WARNING: Decompyle incomplete

        
        async def _check_security_guard_now(self = None, reason = None, *, force, rebuild):
            pass
        # WARNING: Decompyle incomplete

        
        async def _periodic_security_guard(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _start_periodic_security_guard_after_login(self = None):
            '''Start recurring checks only after a completed login.'''
            if self._security_guard_closed or self._security_guard_periodic_started:
                return None
        # WARNING: Decompyle incomplete

        
        def _enforce_security_guard(self = None, reason = None, *, throttle, rebuild):
            '''Render/navigation uses cached evidence; probes run on a worker.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _require_security_guard_action(self = None):
            '''Local risk gate only; no new subscription, permit or network checks.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _remember_urgent_cards_after_login_scan(self = None):
            """Finish only the synchronous login's existing, successful scan hook."""
            pending = getattr(self, '_urgent_card_entitlement_login_scan', None)
            if not isinstance(pending, dict):
                return None
            self._urgent_card_entitlement_login_scan = None
            session = getattr(self, '_client_api_session', None)
        # WARNING: Decompyle incomplete

        
        def _invalidate_urgent_entitlement_on_profile_denial(self = None, profile = None):
            if isinstance(profile, ClientApiAccountProfile) or profile.allowed:
                return None
            if profile.reason not in frozenset({'trial_expired', 'license_expired', 'customer_inactive', 'license_suspended', 'free_mode_disabled', 'license_not_started', 'customer_account_expired', 'customer_account_inactive', 'customer_account_suspended', 'security_issue_client_permanently_blocked', 'security_issue_client_temporarily_blocked'}):
                return None
            invalidate = getattr(self, '_invalidate_urgent_cards_entitlement', None)
            if callable(invalidate):
                invalidate(profile.account_id_hash)
            policy = profile.access_policy
            remember = getattr(self, '_remember_urgent_cards_session_entitlement', None)
        # WARNING: Decompyle incomplete

        
        def _invalidate_urgent_entitlement_on_session_rejection(self = None, error = None, *, generation, session_token):
            pass
        # WARNING: Decompyle incomplete

        
        def _require_global_free_access(self = None):
            '''Enforce a verified free-mode closure without contacting the server.'''
            session = getattr(self, '_client_api_session', None)
            policy = getattr(session, 'access_policy', None)
            pending = getattr(self, '_free_mode_closure', None)
            generation = getattr(self, '_client_api_heartbeat_generation', 0)
            if not getattr(session, 'session_token', ''):
                getattr(session, 'session_token', '')
            token = str('').strip()
            if isinstance(pending, dict) and pending.get('generation') == generation and pending.get('session_token') == token:
                if router_operation_state(self).is_current_operation_admitted(generation):
                    return None
                raise pending['error']
            if not getattr(policy, 'plan', ''):
                getattr(policy, 'plan', '')
            if str('').lower() == 'free':
                if not getattr(policy, 'free_mode_enabled', True):
                    raise FreeModeDisabled(contact = policy.contact)
                return None

        
        def _stage_free_mode_closure(self = None, error = None, *, generation, session_token, refreshed_session, verified_free_transition):
            '''Close admission now; defer policy replacement until admitted work exits.'''
            current = getattr(self, '_client_api_session', None)
        # WARNING: Decompyle incomplete

        
        async def _finish_free_mode_closure(self = None, pending = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _stage_bound_free_mode_error(self = None, error = None):
            '''Apply an operational 403 only when it belongs to the current subject.'''
            policy_error = self._business_policy_error_from_exception(error)
            if not isinstance(policy_error, FreeModeDisabled):
                return False
            current = getattr(self, '_client_api_session', None)
            policy = getattr(current, 'access_policy', None)
            payload = self._client_api_payload_from_value(error)
            detail = payload.get('detail')
            payload = detail if isinstance(detail, dict) else payload
            raw_policy = payload.get('access_policy')
        # WARNING: Decompyle incomplete

        
        def _accept_free_mode_closed_response(self = None, error = None, *, generation, session_token):
            '''Handle a request-bound heartbeat denial without retiring its session.'''
            if not getattr(error, 'payload', None):
                getattr(error, 'payload', None)
            payload = dict({ })
            detail = payload.get('detail')
            payload = detail if isinstance(detail, dict) else payload
            if payload.get('reason') != 'free_mode_disabled':
                return False
            current = getattr(self, '_client_api_session', None)
        # WARNING: Decompyle incomplete

        
        def _require_business_feature_authorization(self = None, feature = None):
            '''Enforce only the authenticated business policy for one feature.'''
            self._require_global_free_access()
            if not feature:
                feature
            normalized_feature = str('').strip().lower()
            if normalized_feature not in FEATURE_REGISTRY:
                raise PolicyUnavailable('unknown_access_policy_feature')
            session = getattr(self, '_client_api_session', None)
            policy = getattr(session, 'access_policy', None)
            if not getattr(session, 'plan_type', ''):
                getattr(session, 'plan_type', '')
            if not str('').strip().lower():
                str('').strip().lower()
            known_plan = None
        # WARNING: Decompyle incomplete

        
        def business_feature_access_state(self = None, feature = None):
            '''Return the current UI state for one signed-policy feature.

        This is intentionally a read-only projection of the same authorization
        check used by the operation itself.  It must never replace the final
        controller-side authorization performed before a router mutation.
        '''
            
            try:
                self._require_business_feature_authorization(feature)
                return 'allowed'
            except PolicyDenied:
                return 'denied'
                except (QuotaExceeded, PolicyUnavailable):
                    return 'unavailable'


        
        def ensure_business_feature_allowed_ui(self = None, feature = None):
            '''Preflight one feature and present its existing upgrade/contact UI.'''
            
            try:
                self._require_business_feature_authorization(feature)
                return True
            except (PolicyDenied, QuotaExceeded, PolicyUnavailable):
                ex = None
                self.present_business_policy_error(ex)
                ex = None
                del ex
                return False
                ex = None
                del ex


        
        def _require_router_mutation_authorization(self = None, *, feature):
            '''Apply free-plan policy, then preserve the 1.0.35 router admission.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _collect_runtime_security_report(self = None):
            report = self._runtime_security_report
        # WARNING: Decompyle incomplete

        
        def _clear_runtime_security_report(self = None):
            self._runtime_security_report = None

        
        async def _refresh_runtime_security_gate(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _require_sensitive_action(self = None, *, action, scopes, require_client_session):
            pass
        # WARNING: Decompyle incomplete

        
        def _load_protected_render_payload_module(self):
            session = self._client_api_session
            if not getattr(session, 'session_token', ''):
                getattr(session, 'session_token', '')
            if not str('').strip():
                str('').strip()
            session_token = None
            if not getattr(session, 'account_id_hash', ''):
                getattr(session, 'account_id_hash', '')
            if not str('').strip():
                str('').strip()
            account_id_hash = None
            return self._module_gate.ensure_loaded(_PROTECTED_RENDER_PAYLOAD_SPEC, session_token = session_token, account_id_hash = account_id_hash)

        
        def _close_runtime_security_dialog(self = None):
            self._runtime_security_dialog_open = False
            suppress(Exception)
        # WARNING: Decompyle incomplete

        
        def close_application(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _confirm_window_close_if_needed(self = None, *, on_confirm):
            pass
        # WARNING: Decompyle incomplete

        
        def _cleanup_selected_router_scripts_on_application_close(self = None):
            router_id = getattr(self.state, 'selected_router_id', None)
        # WARNING: Decompyle incomplete

        
        def _cleanup_router_owned_scripts(self = None, *, router, stage, notify, socket_timeout):
            log = logging.getLogger('mkcards')
        # WARNING: Decompyle incomplete

        
        def _cleanup_current_router_scripts_on_application_close(self = None):
            if getattr(self, '_application_close_script_cleanup_done', False):
                return None
            self._application_close_script_cleanup_done = True
            return self._cleanup_selected_router_scripts_on_application_close()

        
        def _handle_page_closed(self = None, _e = None):
            '''Handle a real application close without treating Android suspension as logout.'''
            if not self.is_mobile_platform() and bool(getattr(self, '_window_force_close_requested', False)):
                logging.getLogger('mkcards').info('client_api: implicit mobile page close ignored; session remains active until explicit logout or server idle timeout')
                return None
            self._security_guard_closed = True
            self._cleanup_current_router_scripts_on_application_close()
            self._stop_client_api_session(logout_remote = True)

        
        def _schedule_selected_router_scripts_cleanup_on_logout(self = None):
            '''Clean the current router without blocking transition to login.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _cleanup_selected_router_scripts_after_operation_error(self = None):
            router_id = getattr(self.state, 'selected_router_id', None)
        # WARNING: Decompyle incomplete

        
        def _finalize_application_close(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _can_open_runtime_security_settings(self = None, issues = None):
            return self._platform_security.can_open_runtime_security_settings(issues)

        
        def _open_runtime_security_settings(self = None, issues = None):
            return self._platform_security.open_runtime_security_settings(issues)

        
        def _describe_runtime_security_dialog_issue(self = None, issue = None):
            if not issue:
                issue
            normalized_issue = str('').strip()
            if bool(getattr(self.page, 'rtl', False)):
                mapping = {
                    'developer_options_enabled': 'خيارات المطور ما زالت مفعلة.',
                    'wireless_debugging_enabled': 'ميزة Wireless debugging ما زالت مفعلة.',
                    'mock_location_enabled': 'تم تفعيل Mock Location أو اختيار تطبيق لتزييف الموقع.',
                    'oem_unlocking_enabled': 'خيار OEM unlocking ما زال مفعلاً.',
                    'bug_report_shortcut_enabled': 'خيار Bug report أو اختصاره ما زال مفعلاً.',
                    'verbose_vendor_logging_enabled': 'خيار Verbose vendor logging ما زال مفعلاً.',
                    'usb_debugging_enabled': 'ميزة USB debugging ما زالت مفعلة.',
                    'debugger_detected': 'هناك جلسة Debugger أو تتبع مباشرة متصلة بالتطبيق.',
                    'emulator_detected': 'التطبيق يعمل داخل Emulator أو بيئة افتراضية غير مسموح بها.',
                    'runtime_profile_signature_invalid': 'ملف إعدادات التشغيل لا يحمل توقيعًا موثوقًا لهذا الإصدار.',
                    'windows_executable_hash_mismatch': 'ملف التشغيل الحالي لا يطابق البصمة الموثوقة لهذه النسخة.',
                    'windows_executable_hash_unavailable': 'تعذر التحقق من سلامة ملف التشغيل الحالي.',
                    'root_detected': 'تم اكتشاف آثار Root أو تصعيد صلاحيات على الجهاز.',
                    'frida_detected': 'تم اكتشاف آثار Frida أو أدوات حقن وتحليل مشابهة.',
                    'hooking_detected': 'تم اكتشاف أدوات Hooking أو تعديل أثناء التشغيل.' }
                return mapping.get(normalized_issue, 'تعذر إكمال فحص أمان التشغيل بشكل صحيح.')
            mapping = {
                'developer_options_enabled': None,
                'wireless_debugging_enabled': 'Wireless debugging is still enabled.',
                'mock_location_enabled': 'Mock Location is enabled or a mock-location app is selected.',
                'oem_unlocking_enabled': 'OEM unlocking is still enabled.',
                'bug_report_shortcut_enabled': 'Bug report or its shortcut is still enabled.',
                'verbose_vendor_logging_enabled': 'Verbose vendor logging is still enabled.',
                'usb_debugging_enabled': 'USB debugging is still enabled.',
                'debugger_detected': 'A debugger or live tracing session is still attached to the app.',
                'emulator_detected': 'The app is running inside an unsupported emulator or virtual device.',
                'runtime_profile_signature_invalid': 'The runtime profile is not signed by a trusted release key.',
                'windows_executable_hash_mismatch': 'The current executable does not match the trusted hash for this release.',
                'windows_executable_hash_unavailable': 'The app could not verify the integrity of the current executable.',
                'root_detected': 'Root or privilege-escalation artifacts were detected on the device.',
                'frida_detected': 'Frida or similar instrumentation artifacts were detected.',
                'hooking_detected': 'Hooking or runtime modification tools were detected.' }
            return mapping.get(normalized_issue, 'The runtime security check could not complete correctly.')

        
        def _build_runtime_security_dialog_steps(self = None, issues = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _build_runtime_security_dialog_message(self = None, issues = None):
            del issues
            if bool(getattr(self.page, 'rtl', False)):
                return 'تم إيقاف تشغيل التطبيق مؤقتًا لحماية بياناتك.\n\nتحذير أمني شديد: تم رصد نشاط غير آمن يخالف سياسة استخدام التطبيق.\n\nاستخدم النسخة الرسمية فقط، وتوقف عن أي محاولة غير مصرح بها. قد يؤدي تكرار المخالفة إلى حظر الحساب أو الجهاز.\n\nأغلق التطبيق وحاول تشغيل النسخة الرسمية مجددًا، أو تواصل مع الدعم إذا ظهر التحذير بالخطأ.'
            return 'The app was stopped temporarily to protect your data.\n\nSevere security warning: unsafe activity that violates the app usage policy was detected.\n\nUse only the official version and stop any unauthorized attempt. Repeated violations may result in the account or device being blocked.\n\nClose the app and try the official version again, or contact support if this warning appeared in error.'

        
        def _handle_runtime_security_open_settings(self = None, issues = None):
            if self._open_runtime_security_settings(issues):
                self._clear_runtime_security_report()
                self._close_runtime_security_dialog()
                return None
            self.show_snack(self.t('runtime_security_open_settings_failed'), error = True)

        
        def _show_runtime_security_dialog(self = None, report = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _selected_router_for_error_report(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _report_logging_record_to_server(self = None, record = None):
            error = record.exc_info[1] if record.exc_info and isinstance(record.exc_info[1], BaseException) else None
            if not record.getMessage():
                record.getMessage()
            message = str('').strip()
        # WARNING: Decompyle incomplete

        
        def _log_flet_page_error(self = None, raw = None):
            '''Report a page error once per minute while an identical error repeats.'''
            if not raw:
                raw
            if not str('').strip().replace('\x00', '')[:4000]:
                str('').strip().replace('\x00', '')[:4000]
            message = 'unknown_client_error'
            now = time.monotonic()
            if not getattr(self, '_last_flet_page_error_message', ''):
                getattr(self, '_last_flet_page_error_message', '')
            previous_message = str('')
            if not getattr(self, '_last_flet_page_error_logged_at', 0):
                getattr(self, '_last_flet_page_error_logged_at', 0)
            previous_at = float(0)
            if message == previous_message and now - previous_at < 60:
                if not getattr(self, '_suppressed_flet_page_errors', 0):
                    getattr(self, '_suppressed_flet_page_errors', 0)
                self._suppressed_flet_page_errors = int(0) + 1
                return None
            suppressed = int(0) if message == previous_message else 0
            self._last_flet_page_error_message = message
            self._last_flet_page_error_logged_at = now
            self._suppressed_flet_page_errors = 0
            suffix = f''' [suppressed_duplicates={suppressed}]''' if suppressed else ''
            layout_context = describe_flet_page_layout(getattr(self, 'page', None), getattr(self, 'state', None))
            if layout_context:
                suffix += f''' {layout_context}'''
            logging.getLogger('mkcards.ui_flet.runtime').error('flet_page_error: %s%s', message, suffix)

        
        def log_exception(self = None, ex = None, *, context, report_settings, report_identity):
            '''Report caught errors through the server diagnostics path.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _busy_dialog(self = None):
            '''نافذة انتظار صغيرة تُستخدم أثناء العمليات الطويلة.'''
            dialog = ft.AlertDialog(modal = True, content = ft.Row(controls = [
                ft.ProgressRing(),
                ft.Text(self.t('working'))], tight = True, spacing = 12))
            setattr(dialog, '_mkcards_skip_dialog_chrome', True)
            return dialog

        
        def run_busy(self = None, fn = None):
            '''تشغيل دالة مع عرض نافذة انتظار وإغلاقها تلقائياً.'''
            dlg = self._busy_dialog()
            self.show_dialog(dlg)
            
            try:
                self.page.pop_dialog()
                return fn()
            except:
                self.page.pop_dialog()


        
        def _connecting_dialog(self = None, *, subtitle, headline_text, on_close, modal):
            '''نافذة اتصال منبثقة مع أيقونة وايفاي متحركة + مساحة لنتيجة الاتصال.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def run_connecting(self = None, fn = None, *, subtitle, loading_message, success_message, failure_message, auto_close_success_ms, show_error_details, show_error_dialog, modal, pass_progress):
            '''تشغيل عملية اتصال مع نافذة وايفاي متحركة + عرض نتيجة (نجاح/فشل) داخل نفس النافذة.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def test_connection_ui(self = None, router = None):
            '''اختبار اتصال مع نافذة منبثقة تُظهر عملية الاتصال ونتيجته.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _sync_dialog(self = None, *, on_close):
            '''طبقة مزامنة ثابتة فوق الصفحة تمنع الإغلاق العرضي بزر الرجوع.'''
            pass
        # WARNING: Decompyle incomplete

        _as_bool = (lambda v = None: pass# WARNING: Decompyle incomplete
)()
        _pick_str = (lambda row = None: pass# WARNING: Decompyle incomplete
)()
        _parse_routeros_datetime = (lambda value = None: pass# WARNING: Decompyle incomplete
)()
        _resource_rows = (lambda session = None, path = None, *, detail, proplist: pass# WARNING: Decompyle incomplete
)()
        _load_synced_um_row_data = (lambda raw_json = None: if not isinstance(raw_json, str) or raw_json.strip():
{ }try:
loaded = json.loads(raw_json)if isinstance(loaded, dict):
loadedNoneexcept Exception:
)()
        _pick_created_from_comment = (lambda cls = None, value = None: pass# WARNING: Decompyle incomplete
)()
        _extract_synced_um_created_text = (lambda cls = None, data = None: pass# WARNING: Decompyle incomplete
)()
        _extract_synced_um_created_at = (lambda cls = None, data = None: cls._parse_routeros_datetime(cls._extract_synced_um_created_text(data)))()
        
        def _locate_um_sqlite_db(self = None, *, router_id):
            '''محاولة العثور على ملف قاعدة بيانات User Manager محلياً للراوتر الحالي.'''
            env_path = os.environ.get('MKCARDS_UM_DB_PATH')
            candidates = []
        # WARNING: Decompyle incomplete

        
        def _list_um_usernames_created_in_range_db(self = None, *, start, end, db_path):
            '''قراءة تاريخ الإنشاء من قاعدة User Manager SQLite بأقل كلفة ممكنة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _list_um_usernames_created_in_range_local(self = None, *, router_id, start, end):
            '''Fallback: استخدام تاريخ إنشاء الكروت في نظامنا المحلي عند غياب تاريخ UM.'''
            rid = int(router_id)
            (start_q, end_q) = self._to_utc_naive_range(start, end)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _synced_um_user_created_cache_stats(self = None, *, router_id):
            rid = int(router_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _list_synced_um_usernames_created_in_range_cached(self = None, *, router_id, start, end):
            rid = int(router_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _backfill_synced_um_user_created_at(self = None, *, router_id, chunk_size):
            rid = int(router_id)
            updated = 0
            pending = []
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _fetch_um_user_profiles(self = None, session = None, *, um_base):
            '''محاولة جلب خريطة username -> profiles (Best-effort، تختلف المسارات حسب إصدار UM).'''
            alt_base = '/user-manager' if str(um_base).startswith('/tool/') else '/tool/user-manager'
            bases = (um_base, alt_base) if alt_base != um_base else (um_base,)
            candidates = []
            for base in bases:
                candidates.extend([
                    um_path(base, 'user/profile'),
                    um_path(base, 'user-profile'),
                    um_path(base, 'user/profile/active')])
            rows = []
            for path in candidates:
                rows = self._resource_rows(session, path)
                if not rows:
                    continue
                candidates
            profiles = { }
            for row in rows:
                user = self._pick_str(row, 'user', 'username', 'name')
                profile = self._pick_str(row, 'profile', 'profile-name', 'profile-id')
                if not user or profile:
                    continue
                items = profiles.setdefault(user, [])
                if not profile not in items:
                    continue
                items.append(profile)
        # WARNING: Decompyle incomplete

        
        def sync_usermanager_snapshot(self = None, *, router, router_id, initial_um_base, progress, include_sessions, low_cpu, save_snapshot_backup, defer_secondary_sync, reuse_recent_snapshot, fast_return_after_snapshot, fast_return_after_download, local_snapshot_only, local_snapshot_source, accounting_only, update_accounting_ledger, force_snapshot_sync, force_api_users_sync, defer_api_user_persist, full_accounting_sync):
            '''مزامنة نسخة محلية من بيانات User Manager (users + sessions).

        ``update_accounting_ledger=False`` keeps login/card synchronization
        independent from the financial ledger. Accounting can then apply the
        downloaded local snapshot only when its own view requests a refresh.

        Returns:
            تقرير المزامنة الأساسية مع أي أعمال محلية مؤجلة.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        async def sync_usermanager_snapshot_ui(self = None, *, router, router_id, initial_um_base, include_sessions, low_cpu, save_snapshot_backup, defer_secondary_sync, reuse_recent_snapshot, fast_return_after_snapshot, local_snapshot_only, force_snapshot_sync, force_api_users_sync, fast_return_after_download, refresh_router_overview, update_accounting_ledger, full_accounting_sync):
            '''واجهة مزامنة (UI): تعرض نافذة تقدم أثناء مزامنة بيانات User Manager.'''
            pass
        # WARNING: Decompyle incomplete

        
        def get_router_overview(self = None, router_id = None):
            '''إرجاع آخر معلومات تم جلبها لراوتر محدد (إن وجدت).'''
            return self._router_overview_cache.get(router_id)

        
        def get_router_overview_error(self = None, router_id = None):
            '''إرجاع آخر خطأ حدث عند جلب معلومات الراوتر (إن وجد).'''
            return self._router_overview_error.get(router_id)

        fmt_bytes = (lambda n = None: pass# WARNING: Decompyle incomplete
)()
        _as_int = (lambda v = None: pass# WARNING: Decompyle incomplete
)()
        _as_float = (lambda v = None: pass# WARNING: Decompyle incomplete
)()
        _first_row = (lambda rows = None: if isinstance(rows, list) and rows and isinstance(rows[0], dict):
rows[0]if None(rows, dict):
rows)()
        _extract_temperature = (lambda health_rows = None: if not isinstance(health_rows, list):
None# WARNING: Decompyle incomplete
)()
        _normalize_router_neighbor_rows = (lambda rows = None: if not isinstance(rows, list):
()normalized_rows = []for raw_row in rows:
if not isinstance(raw_row, dict):
continuenormalized_row = { }for raw_key, raw_value in raw_row.items():
if not decode_um_text(raw_key):
decode_um_text(raw_key)key = str('').strip()if key or key.startswith('.'):
continuevalue = decode_um_text(raw_value, strip = False)if not value:
valuenormalized_row[key] = str('').strip()normalized_rows.append(normalized_row)tuple(normalized_rows))()
        _normalize_uid_part = (lambda value = None: pass# WARNING: Decompyle incomplete
)()
        
        def _normalize_router_uid_records(self = None):
            '''ترحيل سجلات `router_uid` القديمة إلى شكل سيريال مكرر موحّد عند التشغيل.'''
            grouped = { }
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        _extract_router_serial_from_uid = (lambda value = None: pass# WARNING: Decompyle incomplete
)()
        _normalize_router_uid_for_storage = (lambda cls = None, value = None: normalized = cls._normalize_router_uid(value)if not normalized:
Noneserial = cls._extract_router_serial_from_uid(normalized)if serial:
serial)()
        _router_uid_lookup_values = (lambda cls = None, value = None: normalized = cls._normalize_router_uid(value)if not normalized:
()serial = cls._extract_router_serial_from_uid(normalized)if serial:
values = [
serial,
normalized]rb_variant = f'''rb:{serial}'''if rb_variant != normalized:
values.append(rb_variant)uniq = []seen = set()for value_item in values:
if value_item in seen:
continueseen.add(value_item)uniq.append(value_item)tuple(uniq)(None,))()
        
        def _resolve_client_api_identifier_from_router_uid(self = None, router_uid = None):
            normalized = self._normalize_router_uid_for_storage(router_uid)
            if normalized:
                return normalized
            return None._normalize_router_uid(router_uid)

        
        def _resolve_client_api_identifier(self = None, overview = None):
            return self._resolve_client_api_identifier_from_router_uid(overview.router_uid)

        
        def build_account_identifier(self = None, router_uid = None):
            raw_identifier = self._resolve_client_api_identifier_from_router_uid(router_uid)
            if not raw_identifier:
                return None
            return MikroCardsClientAPI.build_account_id_hash(raw_identifier)

        
        def _resolve_client_api_customer_name(self = None, *, router, overview, raw_identifier):
            if not router.name:
                router.name
            if not overview.identity:
                overview.identity
            if not self.state.login_router_name:
                self.state.login_router_name
            candidates = [
                self._client_api_gate.settings.customer_name,
                str('').strip(),
                str('').strip(),
                str('').strip(),
                f'''MKCards-{raw_identifier[-6:]}''']
            for candidate in candidates:
                if not candidate:
                    candidate
                text = str('').strip()
                if not text:
                    continue
                
                return candidates, text
            return raw_identifier

        
        def _resolve_client_api_device_name(self = None, *, router, overview):
            if not router.name:
                router.name
            if not str('').strip():
                str('').strip()
                if not overview.identity:
                    overview.identity
                if not str('').strip():
                    str('').strip()
                    if not router.host:
                        router.host
                    if not str('').strip():
                        str('').strip()
            return 'MKCards'

        
        def _resolve_client_api_error_identity(self = None, *, router, overview):
            raw_identifier = None
        # WARNING: Decompyle incomplete

        
        def _resolve_client_api_error_device_name(self = None, *, router, overview):
            pass
        # WARNING: Decompyle incomplete

        
        def _resolve_client_mobile_metadata(self = None):
            return self._platform_device.resolve_client_device_metadata().as_tuple()

        _format_exception_stack_trace = (lambda error = None: pass# WARNING: Decompyle incomplete
)()
        _redact_server_error_text = (lambda value = None, *, limit: if not value:
valuetext = str('').replace('\x00', '').strip()if not text:
Nonetext = re.sub('(?i)\\b(authorization|proxy-authorization)\\s*:\\s*[^\\r\\n]+', '\\1: <redacted>', text)text = re.sub('(?i)\\b(session[_-]?token|access[_-]?token|refresh[_-]?token|password|passwd|secret|api[_-]?key)\\b(\\s*[:=]\\s*)([^\\s,;}\\]]+)', '\\1\\2<redacted>', text)text = re.sub('(?i)\\bbearer\\s+[a-z0-9._~+/=-]+', 'Bearer <redacted>', text)text[:max(1, int(limit))])()
        _client_api_error_payload = (lambda error = None: pass# WARNING: Decompyle incomplete
)()
        
        def _resolve_client_api_error_code(self = None, error = None, *, fallback):
            payload = self._client_api_error_payload(error)
            for key in ('reason', 'detail', 'error_code'):
                if not payload.get(key):
                    payload.get(key)
                value = str('').strip()
                if not value:
                    continue
                
                return ('reason', 'detail', 'error_code'), value
            if not error:
                error
            self.t('err_router_connection_timeout').split('{', 1)[0].strip() = str('').strip()
            if timeout_prefix and text.startswith(timeout_prefix):
                return 'router_connection_timeout'
            if text == self.t('client_api_control_server_unreachable'):
                return 'api_connection_failed'
            normalized = text.lower()
            known_codes = {
                'trial_expired',
                'license_expired',
                'account_not_found',
                'customer_inactive',
                'license_suspended',
                'app_update_required',
                'license_not_started',
                'client_build_missing',
                'api_connection_failed',
                'client_build_untrusted',
                'client_build_id_missing',
                'client_api_access_denied',
                'client_build_hash_missing',
                'client_api_session_missing',
                'client_build_signer_missing',
                'client_build_version_too_old',
                'client_build_signer_untrusted',
                'client_api_identifier_required',
                'customer_multi_portal_required'}
            if normalized in known_codes:
                return normalized

        
        def _build_client_api_error_details(self = None, error = None, *, router, overview):
            lines = []
        # WARNING: Decompyle incomplete

        
        def _spawn_client_api_error_report(self = None, *, context, message, error_code, router, overview, error, include_router_details, log_delivery_failure, report_settings, report_identity):
            pass
        # WARNING: Decompyle incomplete

        
        def _resolve_client_api_usage_identity(self = None, *, router):
            raw_identifier = self._resolve_client_api_identifier_from_router_uid(getattr(router, 'router_uid', None))
            session = self._client_api_session
            profile = self._client_api_profile
            settings = self._client_api_gate.settings if self.is_client_api_enabled() else None
            if not getattr(session, 'raw_identifier', ''):
                getattr(session, 'raw_identifier', '')
            if not str('').strip():
                str('').strip()
            session_raw_identifier = None
            if not getattr(session, 'session_token', ''):
                getattr(session, 'session_token', '')
            if not str('').strip():
                str('').strip()
            session_token = None
        # WARNING: Decompyle incomplete

        
        def _current_free_quota_policy(self = None):
            session = getattr(self, '_client_api_session', None)
            policy = getattr(session, 'access_policy', None)
            if isinstance(policy, AccessPolicy):
                if policy.requires_card_quota:
                    return policy
                return None
            if not getattr(session, 'plan_type', ''):
                getattr(session, 'plan_type', '')
            known_plan = None('').strip().lower()
            if known_plan == 'free':
                raise PolicyUnavailable('free_access_policy_missing')

        
        def _free_quota_installation_namespace(self = None):
            '''Return a non-secret digest for the durable app installation.'''
            coordinator = getattr(self, '_customer_auth_coordinator', None)
            
            try:
                if not getattr(coordinator, 'device_identifier', ''):
                    getattr(coordinator, 'device_identifier', '')
                device_identifier = str('').strip()
                if device_identifier or len(device_identifier) > 512:
                    raise PolicyUnavailable('free_quota_installation_identity_unavailable')
                return hashlib.sha256(f'''mkcards-free-quota-installation-v1\x00{device_identifier}'''.encode('utf-8')).hexdigest()
            except Exception:
                ex = None
                raise PolicyUnavailable('free_quota_installation_identity_unavailable'), ex
                ex = None
                del ex


        
        def _free_quota_database_namespace(self = None):
            '''Return installation/database digests without exposing a raw path.'''
            db_path = getattr(getattr(self, 'config', None), 'db_path', None)
        # WARNING: Decompyle incomplete

        
        def _free_quota_batch_identity(self = None, batch = None):
            '''Namespace local ids by installation and immutable batch creation data.'''
            batch_id = getattr(batch, 'id', None)
            created_at = getattr(batch, 'created_at', None)
        # WARNING: Decompyle incomplete

        
        def _free_quota_batch_inputs(self = None, *, batch, vouchers):
            if not vouchers:
                return None
            batch_id = getattr(batch, 'id', None)
        # WARNING: Decompyle incomplete

        _free_quota_plan_name = (lambda plan_name = None: if not plan_name:
plan_nameresolved = str('').strip()if resolved or len(resolved) > 512:
raise PolicyUnavailable('free_quota_report_plan_invalid')resolved)()
        
        def _free_quota_context_lock_for_use(self = None):
            lock = getattr(self, '_free_quota_context_lock', None)
            if not isinstance(lock, type(threading.RLock())):
                lock = threading.RLock()
                self._free_quota_context_lock = lock
            return lock

        
        def _remember_free_quota_context(self = None, context = None):
            self._free_quota_context_lock_for_use()
            contexts = getattr(self, '_free_quota_batch_contexts', None)
            if not isinstance(contexts, dict):
                contexts = { }
                self._free_quota_batch_contexts = contexts
            contexts[context.batch_key] = context
            None(None, None)
            return None
            with None:
                if not None:
                    pass

        
        def _remembered_free_quota_context(self = None, batch_key = None):
            self._free_quota_context_lock_for_use()
            contexts = getattr(self, '_free_quota_batch_contexts', None)
            if not isinstance(contexts, dict):
                None(None, None)
                return None
            context = contexts.get(batch_key)
            None(None, None)
            return 
            with None:
                if not None, context if isinstance(context, _FreeQuotaOperationContext) else None:
                    pass

        
        def _forget_free_quota_context(self = None, usage = None):
            if not usage.batch_key:
                return None
            if not usage.payload.get('operation_id'):
                usage.payload.get('operation_id')
            operation_id = str('')
            if not usage.payload.get('manifest_sha256'):
                usage.payload.get('manifest_sha256')
            manifest_sha256 = str('')
            self._free_quota_context_lock_for_use()
            contexts = getattr(self, '_free_quota_batch_contexts', None)
            if not isinstance(contexts, dict):
                None(None, None)
                return None
            context = contexts.get(usage.batch_key)
            if isinstance(context, _FreeQuotaOperationContext) and context.manifest.operation_id == operation_id and context.manifest.manifest_sha256 == manifest_sha256:
                contexts.pop(usage.batch_key, None)
            None(None, None)
            return None
            with None:
                if not None:
                    pass

        
        def _reserve_free_quota_for_batch(self = None, *, batch, vouchers, plan_name):
            policy = self._current_free_quota_policy()
        # WARNING: Decompyle incomplete

        
        def _continue_free_quota_for_batch(self = None, *, batch, vouchers, plan_name):
            '''Resume one existing aggregate batch reservation without recharging it.'''
            policy = self._current_free_quota_policy()
        # WARNING: Decompyle incomplete

        
        def _continue_or_reserve_free_quota_for_batch_recovery(self = None, *, batch, vouchers, plan_name):
            '''Continue a full-batch charge, or establish it once for a legacy job.

        Batches first attempted while paid/trial or by a legacy client have no
        local reservation. Once such an account is free, recovery must not
        bypass the current quota: reserve the complete original manifest once.
        Every later retry explicitly continues that operation without another
        charge. Manifest conflicts never fall back to a new reservation.
        '''
            policy = self._current_free_quota_policy()
        # WARNING: Decompyle incomplete

        
        def _reserve_deferred_batch_free_quota_once(self = None, *, batch, vouchers, plan_name):
            '''Reserve a pending deferred batch, reusing a crash-window attempt.'''
            return self._continue_or_reserve_free_quota_for_batch_recovery(batch = batch, vouchers = vouchers, plan_name = plan_name)

        
        def _record_free_quota_counts(self = None, context = None, *, succeeded_count, unknown_count):
            manifest = context.manifest
            attempted = manifest.card_count
            
            try:
                succeeded = int(succeeded_count)
                unknown = int(unknown_count)
                if succeeded < 0 and unknown < 0 or succeeded + unknown > attempted:
                    raise PolicyUnavailable('invalid_free_quota_outcome')
                record = UsageReportQuotaRecord.from_manifest(manifest, policy = context.policy, attempted_count = attempted, succeeded_count = succeeded, unknown_count = unknown)
                ledger = getattr(self, '_free_quota_ledger', None)
                if not isinstance(ledger, FreeQuotaLedger):
                    raise PolicyUnavailable('free_quota_ledger_unavailable')
                ledger.record_outcome(context.policy, manifest, record, release_known_failures = False, plan_name = context.plan_name)
                return record.to_payload()
            except (TypeError, ValueError):
                ex = None
                raise PolicyUnavailable('invalid_free_quota_outcome'), ex
                ex = None
                del ex


        
        def _record_free_quota_outcome(self = None, context = None, *, report):
            pass
        # WARNING: Decompyle incomplete

        
        def _pending_free_quota_usage_for_batch(self = None, *, batch, vouchers):
            current_policy = self._current_free_quota_policy()
            remembered_contexts = getattr(self, '_free_quota_batch_contexts', None)
        # WARNING: Decompyle incomplete

        _free_quota_usage_payload = (lambda usage = None: payload = dict(usage.payload)required = {
'operation_id',
'unknown_count',
'usage_protocol',
'attempted_count',
'manifest_sha256',
'succeeded_count'}if set(payload) not in (required, required | {
'plan_name'}) or payload.get('usage_protocol') != 1:
raise PolicyUnavailable('invalid_pending_free_quota_report')# WARNING: Decompyle incomplete
)()
        _free_quota_report_plan_name = (lambda usage = None: plan_name = usage.payload.get('plan_name')if not isinstance(plan_name, str):
raise PolicyUnavailable('pending_free_quota_plan_name_missing')resolved = plan_name.strip()if resolved and resolved != plan_name or len(resolved) > 512:
raise PolicyUnavailable('invalid_pending_free_quota_plan_name')resolved)()
        _client_api_usage_report_settings = (lambda settings = None: if not settings.request_timeout_sec:
settings.request_timeout_secClientApiSettings(base_url = settings.base_url, auto_trial = settings.auto_trial, customer_name = settings.customer_name, customer_phone = settings.customer_phone, heartbeat_interval_sec = settings.heartbeat_interval_sec, device_type = settings.device_type, request_timeout_sec = min(float(12), 3.5), tls_sha256_pins = settings.tls_sha256_pins, tls_spki_sha256_pins = settings.tls_spki_sha256_pins, tls_ca_cert_pem = settings.tls_ca_cert_pem).normalized())()
        
        def _submit_client_api_usage_report_with_retry(self = None, *, report_settings, request, quota_usage):
            '''Submit one combined statistics request; quota retries are idempotent.'''
            log = logging.getLogger('mkcards')
        # WARNING: Decompyle incomplete

        
        def _spawn_client_api_usage_report(self = None, *, batch, plan, vouchers, router, note, attempted_count, succeeded_count, unknown_count, quota_usage):
            pass
        # WARNING: Decompyle incomplete

        
        def _spawn_current_free_quota_pending_reports(self = None, session = None):
            """Retry only the authenticated session's current quota day after login."""
            pass
        # WARNING: Decompyle incomplete

        _client_usage_card_category_from_vouchers = (lambda vouchers = None: if not vouchers:
vouchers# WARNING: Decompyle incomplete
)()
        _client_usage_name_pattern_from_vouchers = (lambda vouchers = None: if not vouchers:
vouchers# WARNING: Decompyle incomplete
)()
        
        def spawn_client_api_usage_report_for_batch_result(self = None, *, router_id, plan_id, batch_id, failed_count, attempted_count, succeeded_count, unknown_count, note, free_quota_only):
            '''Send the RouterOS outcome independently of optional PDF output.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        _sanitize_client_api_registration_name = (lambda value = None: if not value:
valuetext = str('')text = re.sub('[\\x00-\\x1f\\x7f]+', ' ', text)cleaned_chars = []for ch in text:
if ch in frozenset({' ', '-', '.'}):
cleaned_chars.append(ch)continueif ch.isalpha():
cleaned_chars.append(ch)continueif not unicodedata.category(ch).startswith('M'):
continuecleaned_chars.append(ch)text = ''.join(cleaned_chars)text = ' '.join(text.split())text = text.strip(' .-')text[:80])()
        _sanitize_client_api_registration_phone_digits = (lambda value = None: if not value:
valuere.sub('\\D+', '', str('')))()
        _normalize_client_api_country_code = (lambda value = None: if not value:
valuedigits = re.sub('\\D+', '', str(''))if not digits:
Nonecode = f'''+{digits}'''if code in _CLIENT_API_COUNTRY_CODE_SET:
code)()
        
        def _prefetch_client_api_account_profile(self = None, *, router, overview, keep_session):
            if not self.is_client_api_enabled():
                raise ValueError(self.t('client_api_disabled'))
            raw_identifier = self._resolve_client_api_identifier(overview)
            if not raw_identifier:
                raise ValueError(self.t('err_client_api_identifier_required'))
        # WARNING: Decompyle incomplete

        _client_api_session_from_profile = (lambda profile = None: if not getattr(profile, 'session_token', ''):
getattr(profile, 'session_token', '')token = str('').strip()if not token:
None# WARNING: Decompyle incomplete
)()
        _apply_client_api_request_proof = (lambda session = None: pass# WARNING: Decompyle incomplete
)()
        
        async def _complete_client_api_login_flow(self = None, *, router, overview, account_profile):
            pass
        # WARNING: Decompyle incomplete

        
        async def _prompt_client_api_registration_info(self = None, *, router, overview, raw_identifier):
            pass
        # WARNING: Decompyle incomplete

        
        async def _run_post_login_um_sync(self = None, *, router, router_id, overview, force_v7_reconcile, notice, manage_navigation_lock):
            pass
        # WARNING: Decompyle incomplete

        
        def _preload_add_cards_reference_lists(self = None, *, router_id):
            '''تسخين بيانات تبويب إضافة الكروت بعد الدخول حتى لا يظهر loading عند أول فتح.'''
            
            try:
                self.start_load_routers()
                self.start_load_plans()
                return None
            except Exception:
                ex = None
                self.log_exception(ex, context = 'preload_add_cards_reference_lists')
                ex = None
                del ex
                return None
                ex = None
                del ex


        
        def _schedule_post_login_auto_um_setup(self = None, *, router, router_id):
            '''تشغيل تحضير الخطط والتصاميم بعد إنهاء إشعار المزامنة، بدون حبس تسجيل الدخول.'''
            pass
        # WARNING: Decompyle incomplete

        
        def mark_post_login_card_data_sync_pending(self = None, *, router_id):
            self._post_login_card_data_sync_running.add(int(router_id))

        
        def bind_post_login_accounting_snapshot(self = None, *, router_id, snapshot_dir, snapshot_db_path):
            rid = int(router_id)
            getattr(self, '_um_snapshot_users_page_unavailable', set()).discard(rid)
        # WARNING: Decompyle incomplete

        _um_accounting_source_signature = (lambda db_path = None: pass# WARNING: Decompyle incomplete
)()
        
        def _mark_um_accounting_source_signature(self = None, *, router_id, signature):
            pass
        # WARNING: Decompyle incomplete

        
        def _um_accounting_source_signatures_match(self = None, *, router_id, signature):
            if signature is not None:
                signature is not None
            return bool(self._um_accounting_local_source_signatures.get(int(router_id)) == signature)

        
        async def _wait_for_um_accounting_source_pending(self = None, *, router_id, signature):
            pass
        # WARNING: Decompyle incomplete

        
        def has_post_login_accounting_snapshot_binding(self = None, *, router_id):
            return int(router_id) in self._post_login_accounting_snapshot_source

        
        def post_login_accounting_snapshot_source(self = None, *, router_id):
            source = self._post_login_accounting_snapshot_source.get(int(router_id))
        # WARNING: Decompyle incomplete

        
        def finish_post_login_card_data_sync(self = None, *, router_id):
            self._post_login_card_data_sync_running.discard(int(router_id))

        
        def is_post_login_card_data_sync_running(self = None, *, router_id):
            return int(router_id) in self._post_login_card_data_sync_running

        
        async def wait_for_post_login_card_data_sync(self = None, *, router_id):
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_post_login_deferred_primary_sync(self = None, *, router, router_id, initial_um_base, force_v7_reconcile, save_snapshot_backup):
            '''حفظ بيانات الكروت بعد الدخول محلياً دون تحديث السجل المالي.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_router_overview_refresh(self = None, *, router):
            '''تحديث خلفي لمعلومات الراوتر بعد المزامنة بدون نافذة اتصال.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _refresh_post_login_dashboard_view_now(self = None, *, router_id):
            '''إعادة تركيب Dashboard بعد مزامنة الدخول لضمان رسم معلومات الراوتر الجديدة.'''
            pass
        # WARNING: Decompyle incomplete

        _synced_um_session_identity = (lambda item = None: pass# WARNING: Decompyle incomplete
)()
        
        def _sync_usermanager_sessions_from_local_snapshot(self = None, *, router, router_id):
            '''تحديث جلسات User Manager من آخر snapshot محلي بدون تحميل كل الجلسات في الذاكرة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_post_login_um_sessions_sync(self = None, *, router, router_id, overview, force_v7_reconcile, delay_s):
            '''تحميل جلسات User Manager عند فتح تبويب الجلسات فقط، بدون مؤقت مؤجل.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _has_synced_um_sessions_for_view(self = None, *, router_id):
            pass
        # WARNING: Decompyle incomplete

        
        def ensure_um_sessions_sync_for_view(self = None, *, router_id):
            '''Start/wake post-login UM sessions sync when a sessions view is opened.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _authorize_client_api_access(self = None, *, router, overview, customer_name, customer_phone):
            if not self.is_client_api_enabled():
                return None
            raw_identifier = self._resolve_client_api_identifier(overview)
            if not raw_identifier:
                raise ValueError(self.t('err_client_api_identifier_required'))
            if not customer_name:
                customer_name
            if not str('').strip():
                str('').strip()
            resolved_customer_name = self._resolve_client_api_customer_name(router = router, overview = overview, raw_identifier = raw_identifier)
            if not customer_phone:
                customer_phone
            if not str('').strip():
                str('').strip()
            resolved_customer_phone = self._client_api_gate.settings.customer_phone
            client_device_name = self._resolve_client_api_device_name(router = router, overview = overview)
        # WARNING: Decompyle incomplete

        
        def _register_client_api_trial_access(self = None, *, router, overview, customer_name, customer_phone):
            if not self.is_client_api_enabled():
                return None
            raw_identifier = self._resolve_client_api_identifier(overview)
            if not raw_identifier:
                raise ValueError(self.t('err_client_api_identifier_required'))
            if not customer_name:
                customer_name
            if not str('').strip():
                str('').strip()
            resolved_customer_name = self._resolve_client_api_customer_name(router = router, overview = overview, raw_identifier = raw_identifier)
            if not customer_phone:
                customer_phone
            if not str('').strip():
                str('').strip()
            resolved_customer_phone = self._client_api_gate.settings.customer_phone
            client_device_name = self._resolve_client_api_device_name(router = router, overview = overview)
        # WARNING: Decompyle incomplete

        
        def _register_client_api_identifier_trial_access(self = None, *, router, overview):
            '''Create a single-router trial from its stable identifier only.'''
            if not self.is_client_api_enabled():
                return None
            raw_identifier = self._resolve_client_api_identifier(overview)
            if not raw_identifier:
                raise ValueError(self.t('err_client_api_identifier_required'))
        # WARNING: Decompyle incomplete

        
        def _spawn_client_api_logout(self = None, settings = None, session_token = None, *, session):
            pass
        # WARNING: Decompyle incomplete

        
        def _cancel_client_api_heartbeat(self = None):
            task = self._client_api_heartbeat_task
            self._client_api_heartbeat_task = None
        # WARNING: Decompyle incomplete

        
        def _cancel_client_api_expiry_guard(self = None):
            task = self._client_api_expiry_task
            self._client_api_expiry_task = None
        # WARNING: Decompyle incomplete

        
        def _reconcile_free_quota_session_policy(self = None, session = None, *, login_bind):
            '''Bind login usage once; heartbeat refreshes metadata, never usage.'''
            policy = getattr(session, 'access_policy', None)
        # WARNING: Decompyle incomplete

        
        def _schedule_client_api_expiry_guard(self = None, session = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _stop_client_api_session(self = None, *, logout_remote):
            session = self._client_api_session
            settings = self._client_api_session_settings
            self._client_api_session = None
            self._client_api_session_settings = None
            self._cloud_router_details_cache.clear()
            self._cloud_router_details_not_found.clear()
            self._cloud_router_details_errors.clear()
            self._cloud_router_details_loading_uid = ''
            self._trust_orchestrator.bind_session(None)
            clear_active_request_proof()
            self._clear_client_api_profile_state()
            self._clear_client_api_feedback_state()
            self._clear_client_api_purchase_request_state()
            self._clear_client_api_renewal_invoice_state()
            self._cancel_client_api_heartbeat()
            self._cancel_client_api_expiry_guard()
        # WARNING: Decompyle incomplete

        
        def _bind_client_api_session(self = None, session = None):
            pass
        # WARNING: Decompyle incomplete

        
        async def _wait_for_router_operations_before_session_end(self = None, generation = None):
            '''Reject new jobs immediately, but let admitted router work finish.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def _client_api_heartbeat_loop(self = None, generation = None, session_token = None):
            pass
        # WARNING: Decompyle incomplete

        _app_updates_enabled = (lambda : if not os.environ.get('MKCARDS_APP_UPDATES_ENABLED'):
os.environ.get('MKCARDS_APP_UPDATES_ENABLED')raw = str('').strip().lower()if not raw:
Trueraw in frozenset({'1', 'on', 'yes', 'true'}))()
        _app_update_manifest_path = (lambda : if not os.environ.get('MKCARDS_UPDATE_MANIFEST_PATH'):
os.environ.get('MKCARDS_UPDATE_MANIFEST_PATH')str('/updates/stable.json').strip())()
        
        def get_dashboard_announcement_payload(self = None):
            payload = self._dashboard_announcement_payload
            if isinstance(payload, Mapping):
                return dict(payload)

        
        def _apply_dashboard_announcement_from_manifest(self = None, manifest = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _is_app_update_deferred(self = None, update = None):
            if update.mandatory:
                return False
            preferences = self.settings.get('app_updates')
            if not isinstance(preferences, dict):
                return False
            if not preferences.get('deferred_identity'):
                preferences.get('deferred_identity')
            if str('').strip() != update.identity:
                return False
            if not preferences.get('deferred_until'):
                preferences.get('deferred_until')
            until_text = str('').strip()
            if not until_text:
                return False
            if until_text.endswith('Z'):
                until_text = f'''{until_text[:-1]}+00:00'''
        # WARNING: Decompyle incomplete

        
        def get_deferred_app_update(self = None):
            '''Keep a dismissed release available without reopening its prompt.'''
            update = self._available_app_update
        # WARNING: Decompyle incomplete

        
        def open_deferred_app_update(self = None):
            if self._app_update_download_running:
                return None
            update = self.get_deferred_app_update()
        # WARNING: Decompyle incomplete

        
        def _refresh_login_app_update_notice(self = None):
            notice = self._login_app_update_notice
        # WARNING: Decompyle incomplete

        
        def _defer_app_update(self = None, update = None):
            if update.mandatory:
                return None
            existing = self.settings.get('app_updates')
            preferences = dict(existing) if isinstance(existing, dict) else { }
            preferences.update({
                'deferred_identity': update.identity,
                'deferred_until': (datetime.now(timezone.utc) + timedelta(seconds = _APP_UPDATE_REMIND_LATER_S)).isoformat() })
            self.settings['app_updates'] = preferences
            self.schedule_save_settings(delay_s = 0)
            self._refresh_login_app_update_notice()

        
        def _close_app_update_dialog(self = None):
            self._app_update_dialog_open = False
            suppress(Exception)
            self.page.pop_dialog()
            None(None, None)
            suppress(Exception)
            self.page.update()
            None(None, None)
            return None
            with None:
                if not None:
                    pass
            continue
            with None:
                if not None:
                    pass

        
        def _show_app_update_download_progress(self = None, update = None):
            build_app_update_progress_dialog = build_app_update_progress_dialog
            import mkcards.ui_flet.app_update_prompt
            progress_view = build_app_update_progress_dialog(self, update)
            self.show_dialog(progress_view.dialog)
            self._app_update_dialog_open = True
            return progress_view

        
        def _update_app_update_download_progress(self = None, progress_view = None, downloaded_bytes = None, total_bytes = ('progress_view', 'object', 'downloaded_bytes', 'int', 'total_bytes', 'int | None', 'return', 'None')):
            if not downloaded_bytes:
                downloaded_bytes
            downloaded = max(0, int(0))
            if not total_bytes:
                total_bytes
            total = max(0, int(0))
            progress = getattr(progress_view, 'progress', None)
            percent_text = getattr(progress_view, 'percent_text', None)
            bytes_text = getattr(progress_view, 'bytes_text', None)
        # WARNING: Decompyle incomplete

        
        async def _download_and_install_android_update(self = None, update = None):
            pass
        # WARNING: Decompyle incomplete

        
        async def _download_and_install_windows_update(self = None, update = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _show_app_update_dialog(self = None, update = None, *, allow_local_backup):
            pass
        # WARNING: Decompyle incomplete

        
        def schedule_app_update_check(self = None, *, force, respect_deferred, delay_s):
            '''Check the VPS manifest in the background without delaying startup.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _close_client_api_access_dialog(self = None):
            self._client_api_access_dialog_open = False
            suppress(Exception)
            self.page.pop_dialog()
            None(None, None)
            suppress(Exception)
            self.page.update()
            None(None, None)
            return None
            with None:
                if not None:
                    pass
            continue
            with None:
                if not None:
                    pass

        
        def _show_client_api_access_issue_dialog(self = None, *, title_key, subtitle_key, message, admin_contact, update_url, show_local_backup_prompt, close_application_only):
            pass
        # WARNING: Decompyle incomplete

        
        def _show_client_api_session_expired_dialog(self = None, *, message, admin_contact, update_url):
            verification_failed = message == 'msg_client_api_session_verification_failed'
            self._show_client_api_access_issue_dialog(title_key = 'client_api_session_verification_failed_title' if verification_failed else 'client_api_session_expired_title', subtitle_key = 'client_api_session_verification_failed_subtitle' if verification_failed else 'client_api_session_expired_subtitle', message = message, admin_contact = admin_contact, update_url = update_url)

        
        def _show_client_api_access_expired_dialog(self = None, *, message, admin_contact, update_url):
            self._show_client_api_access_issue_dialog(title_key = 'client_api_access_expired_title', subtitle_key = 'client_api_access_expired_subtitle', message = message, admin_contact = admin_contact, update_url = update_url)

        
        def _show_client_api_access_denied_dialog(self = None, *, message, admin_contact, update_url, show_local_backup_prompt, maintenance_mode, security_blocked):
            if security_blocked:
                pass
            elif maintenance_mode:
                pass
            
            if security_blocked:
                pass
            elif maintenance_mode:
                pass
            
            'security_server_block_subtitle'(title_key = 'client_api_maintenance_subtitle', subtitle_key = 'client_api_access_denied_subtitle', message = message, admin_contact = admin_contact, update_url = update_url, show_local_backup_prompt = show_local_backup_prompt, close_application_only = security_blocked)

        
        def _show_client_api_service_unavailable_dialog(self = None, *, message, admin_contact, update_url):
            self._show_client_api_access_issue_dialog(title_key = 'client_api_service_unavailable_title', subtitle_key = 'client_api_service_unavailable_subtitle', message = message, admin_contact = admin_contact, update_url = update_url)

        
        def _show_client_api_session_expired_dialog_later(self = None, *, message, admin_contact, update_url):
            pass
        # WARNING: Decompyle incomplete

        
        def _show_client_api_access_expired_dialog_later(self = None, *, message, admin_contact, update_url):
            pass
        # WARNING: Decompyle incomplete

        
        def _show_client_api_service_unavailable_dialog_later(self = None, *, message, admin_contact, update_url):
            pass
        # WARNING: Decompyle incomplete

        
        def _show_client_api_access_denied_dialog_later(self = None, *, message, admin_contact, update_url, show_local_backup_prompt, maintenance_mode, security_blocked):
            pass
        # WARNING: Decompyle incomplete

        
        def _reset_to_login_screen(self = None):
            self._set_um_card_mutations_blocked(False)
            self._set_hotspot_card_mutations_blocked(False)
            self._post_login_card_data_sync_handled.clear()
            self._hotspot_page_editor_sessions.clear()
            self._hotspot_page_editor_view_cache.clear()
            self._hotspot_page_replacement_sessions.clear()
            self._hotspot_pages_view_cache.clear()
            self._hotspot_pages_selected_tabs.clear()
            self._active_router_connection = None
            self.state.selected_router_id = None
            self.state.selected_plan_id = None
            self.state.selected_batch_id = None
            self.state.nav_index = 0
            self.state.login_tab = 'credentials'
            self.state.screen = 'login'
            self.persist_login_settings()
            self.save_settings()

        
        def logout_to_login(self = None):
            self._schedule_selected_router_scripts_cleanup_on_logout()
            self._stop_client_api_session(logout_remote = True)
            self._reset_to_login_screen()
            self.rebuild()

        
        def confirm_logout_to_login(self = None):
            '''عرض تأكيد قبل إنهاء جلسة العميل والعودة لشاشة الدخول.'''
            pass
        # WARNING: Decompyle incomplete

        
        def confirm_close_application(self = None):
            '''عرض تأكيد الإغلاق ثم تنفيذ مسار تنظيف التطبيق الموحّد.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _handle_client_api_session_expired(self = None, message = None, *, admin_contact):
            if not message:
                message
            session_message = str('').strip()
            normalized_message = session_message.lower()
            if normalized_message in frozenset({'session_expired', 'client_api_session_expired'}):
                session_message = 'msg_client_api_session_expired'
            elif session_message or re.fullmatch('[a-z0-9_]+', normalized_message):
                session_message = 'msg_client_api_session_verification_failed'
            self._stop_client_api_session(logout_remote = False)
            self._reset_to_login_screen()
            self.rebuild()
            if not session_message:
                session_message
            if not admin_contact:
                admin_contact
            self._show_client_api_session_expired_dialog_later(message = 'msg_client_api_session_expired', admin_contact = self._client_api_admin_contact)

        
        def _handle_client_api_access_expired(self = None, message = None, *, admin_contact):
            if not self._client_api_access_expiry_reason(message):
                self._client_api_access_expiry_reason(message)
            expiry_reason = 'license_expired'
            self._stop_client_api_session(logout_remote = False)
            self._reset_to_login_screen()
            self.rebuild()
            if not admin_contact:
                admin_contact
            self._show_client_api_access_expired_dialog_later(message = expiry_reason, admin_contact = self._client_api_admin_contact)

        
        def _handle_client_api_system_maintenance(self = None, reason = None, *, admin_contact):
            self._stop_client_api_session(logout_remote = False)
            self._reset_to_login_screen()
            self.rebuild()
            if not admin_contact:
                admin_contact
            self._show_client_api_access_denied_dialog_later(message = self._client_api_system_maintenance_message(reason), admin_contact = self._client_api_admin_contact, maintenance_mode = True)

        
        def copy_to_clipboard(self = None, value = None):
            pass
        # WARNING: Decompyle incomplete

        
        def fmt_api_datetime(self = None, value = None):
            if not value:
                value
            raw = str('').strip()
            if not raw:
                return '-'
            
            try:
                dt = datetime.fromisoformat(raw.replace('Z', '+00:00'))
                return self.fmt_dt(dt, assume_utc_if_naive = True)
            except Exception:
                return 


        
        def list_subscription_accounts(self = None, *, search):
            '''مصدر الاشتراك أصبح السرفر فقط؛ لا توجد حسابات محلية لإرجاعها.'''
            del search
            raise ValueError(self.t('subscription_managed_by_server'))

        
        def upsert_subscription_account(self = None, *, account_code, router_uid, active, expires_at, notes, account_id):
            '''إنشاء/تعديل الاشتراك لم يعد متاحًا محليًا.'''
            del account_code
            del router_uid
            del active
            del expires_at
            del notes
            del account_id
            raise ValueError(self.t('subscription_managed_by_server'))

        
        def delete_subscription_account(self = None, account_id = None):
            '''حذف الاشتراك لم يعد متاحًا محليًا.'''
            del account_id
            raise ValueError(self.t('subscription_managed_by_server'))

        _format_router_uid = (lambda cls = None, prefix = None, value = classmethod: cleaned = cls._normalize_uid_part(value)if not cleaned:
Nonef'''{prefix}:{cleaned}''')()
        _fallback_router_uid = (lambda cls = None, *, identity: if not cls._normalize_uid_part(identity):
cls._normalize_uid_part(identity)ident_val = '-'if not cls._normalize_uid_part(board_name):
cls._normalize_uid_part(board_name)board_val = '-'if not cls._normalize_uid_part(mac):
cls._normalize_uid_part(mac)mac_val = '-'if ident_val == '-' and board_val == '-' and mac_val == '-':
Nonef'''fp:{ident_val}|{board_val}|{mac_val}''')()
        
        def _fetch_router_uid_from_session(self = None, session = None, *, identity_name, board_name):
            serial_val = None
        # WARNING: Decompyle incomplete

        
        def fetch_router_uid(self = None, router = None):
            '''جلب معرّف ثابت للراوتر (Router UID) من الجهاز مباشرة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _fetch_router_overview_from_session(self = None, session = None, *, router, include_usermanager_base, minimal_for_login, reuse_core_overview, usermanager_users_total_override):
            '''جلب معلومات الراوتر من جلسة مفتوحة مسبقًا.'''
            pass
        # WARNING: Decompyle incomplete

        _count_um_users_from_router_api = (lambda session = None, *, initial_um_base: api = getattr(session, '_api', None)# WARNING: Decompyle incomplete
)()
        
        def _count_um_users_from_local_cache(self = None, *, router):
            '''اعتماد عدد مستخدمي UM من الكاش المحلي بدل استعلام مباشر ثقيل على الراوتر.'''
            router_id = getattr(router, 'id', None)
        # WARNING: Decompyle incomplete

        
        def _count_um_users_from_session(self = None, session = None):
            '''عدّ مستخدمي User Manager مباشرة من الراوتر لاستخدامه في بطاقة الحالة.'''
            candidate_paths = []
            suppress(Exception)
            resolved_base = resolve_usermanager_base(session)
            resolved_path = um_path(resolved_base, 'user')
            if resolved_path and resolved_path not in candidate_paths:
                candidate_paths.append(resolved_path)
            None(None, None)
            for fallback_path in ('/tool/user-manager/user', '/user-manager/user'):
                if not fallback_path not in candidate_paths:
                    continue
                candidate_paths.append(fallback_path)
        # WARNING: Decompyle incomplete

        
        def fetch_router_overview(self = None, router = None, *, include_usermanager_base, minimal_for_login, reuse_core_overview, usermanager_users_total_override):
            '''جلب معلومات عامة عن الراوتر (Resource/Health/Identity/Hotspot actives).'''
            self._assert_vpn_not_active(router)
        # WARNING: Decompyle incomplete

        
        def _fetch_interface_stats_rows(self = None, session = None):
            '''محاولة جلب صفوف الواجهات مع counters إن كانت مدعومة في هذا الإصدار.'''
            pass
        # WARNING: Decompyle incomplete

        _format_winbox_interface_rate = (lambda value = None: pass# WARNING: Decompyle incomplete
)()
        
        def fetch_router_interface_rows(self = None, router = None):
            '''قراءة قائمة Interfaces ومعدلاتها الحالية من RouterOS دون أي تعديل.'''
            pass
        # WARNING: Decompyle incomplete

        
        def start_load_dashboard_winbox_interfaces(self = None, *, force):
            '''تحميل Interfaces عند فتح تبويبه أو تحديثه، ثم إعادة رسم التفاصيل.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _apply_dashboard_winbox_interface_local_change(self = None, *, action, interface_keys, comment):
            '''عكس أمر ناجح على صفوف WinBox محليًا دون إعادة القراءة من الراوتر.'''
            if not action:
                action
            resolved_action = str('').strip().lower()
            if resolved_action not in frozenset({'enable', 'comment', 'disable'}):
                return None
        # WARNING: Decompyle incomplete

        
        def update_router_interfaces_by_id(self = None, router = None, *, interface_keys, action, comment):
            '''تطبيق enable/disable/comment على واجهات الكاش المحددة عبر ID فقط.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def _apply_dashboard_winbox_interface_action(self = None, *, action, interface_keys, comment):
            pass
        # WARNING: Decompyle incomplete

        
        def start_dashboard_winbox_interface_action(self = None, *, action, interface_keys):
            '''فتح تأكيد WinBox أو حوار التعليق للواجهات المحددة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _fetch_interface_monitor_traffic(self = None, session = None, *, interface_name):
            '''جلب سرعة التحميل/الرفع الحالية لواجهة واحدة عند غياب counters التراكمية.'''
            if not interface_name:
                interface_name
            if not str('').strip():
                return (None, None)
        # WARNING: Decompyle incomplete

        
        def fetch_router_vlan_report(self = None, router = None):
            '''جلب واجهات VLAN من MikroTik مع الحالة والتحميل/الرفع.'''
            session = RouterOsApiSession(router = router)
            vlan_rows = session.resource('/interface/vlan').get()
            if not isinstance(vlan_rows, list):
                None(None, None)
                return 
            [] = None._fetch_interface_stats_rows(session)
            live_indexes = []
        # WARNING: Decompyle incomplete

        
        async def fetch_router_overview_ui(self = None, router = None, *, include_usermanager_base, minimal_for_login, reuse_core_overview, usermanager_users_total_override, loading_message, success_message, failure_message, auto_close_success_ms):
            '''جلب معلومات الراوتر مع نافذة اتصال تُظهر النجاح/الفشل.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def refresh_router_overview(self = None, router = None, *, show_dialog, reuse_core_overview, usermanager_users_total_override, view_guard):
            '''تحديث كاش معلومات الراوتر (مع نافذة اتصال اختيارياً).'''
            pass
        # WARNING: Decompyle incomplete

        
        def start_refresh_selected_router_overview(self = None, *, show_dialog):
            '''بدء تحديث معلومات الراوتر المحدد حالياً (Async).'''
            pass
        # WARNING: Decompyle incomplete

        
        async def _settle_selected_router_overview_dashboard_refresh(self = None, *, router_id, view_guard):
            '''Force Dashboard to render a freshly fetched selected-router overview.'''
            pass
        # WARNING: Decompyle incomplete

        
        def set_current_batches_key(self = None, key = None):
            '''تسجيل مفتاح الاستعلام الحالي لشاشة Batches (لمنع تطبيق نتائج قديمة).'''
            self._batches_current_key = key

        
        def get_cached_batches_page(self = None, key = None):
            return self._batches_page_cache.get(key)

        
        def is_batches_page_loading(self = None, key = None):
            timeouts = getattr(self, '_batches_page_loading_timeouts', { })
            if key not in self._batches_page_loading:
                self._batches_page_loading_started.pop(key, None)
                timeouts.pop(key, None)
                return False
            started = self._batches_page_loading_started.get(key)
            timeout_s = timeouts.get(key, self._batches_load_timeout_s)
        # WARNING: Decompyle incomplete

        
        def make_batches_page_data(self = None, *, key, total_count, page_total, page_index, items, footer_used_bytes, voucher_details, missing_um_voucher_ids, row_display_data):
            if not total_count:
                total_count
            if not page_total:
                page_total
            if not page_index:
                page_index
            if not items:
                items
            if not voucher_details:
                voucher_details
            if not missing_um_voucher_ids:
                missing_um_voucher_ids
            if not row_display_data:
                row_display_data
            return _BatchesPageData(key = key, total_count = int(0), page_total = max(1, int(1)), page_index = max(1, int(1)), items = list([]), footer_used_bytes = footer_used_bytes, voucher_details = dict({ }), missing_um_voucher_ids = frozenset(()), row_display_data = dict({ }))

        
        def _touch_batches_cache_key(self = None, key = None, *, max_items):
            
            try:
                self._batches_page_cache_order.remove(key)
                self._batches_page_cache_order.append(key)
                if len(self._batches_page_cache_order) > max_items:
                    old = self._batches_page_cache_order.pop(0)
                    self._batches_page_cache.pop(old, None)
                    if len(self._batches_page_cache_order) > max_items:
                        continue
                    return None
                return None
            except ValueError:
                continue


        
        def invalidate_batches_pages(self = None):
            '''تفريغ صفحات إدارة الكروت عند تغيّر بيانات الدفعات أو snapshot اليوزرمنجر.'''
            self._batches_page_cache.clear()
            self._batches_page_loading.clear()
            self._batches_page_loading_started.clear()
            getattr(self, '_batches_page_loading_timeouts', { }).clear()
            self._batches_page_cache_order.clear()
            self._batches_page_failures.clear()
            for None in list(self._ui_lists_loading):
                if not str(key).startswith('batches:'):
                    continue
                self._ui_lists_loading.discard(key)
                self._ui_lists_loading_started.pop(key, None)

        
        def start_load_batches_page(self = None, key = None, loader = None, *, timeout_s):
            '''بدء تحميل بيانات صفحة الجدول في الخلفية وعرض loading placeholder حتى تكتمل.'''
            pass
        # WARNING: Decompyle incomplete

        
        def is_batches_page_failed_recent(self = None, key = None):
            '''هل فشل تحميل هذه الصفحة مؤخراً؟'''
            ts = self._batches_page_failures.get(key)
        # WARNING: Decompyle incomplete

        
        def is_ui_list_failed_recent(self = None, kind = None):
            '''هل فشل تحميل قائمة مرجعية مؤخراً؟'''
            if not kind:
                kind
            key = str('').strip().lower()
            if not key:
                return False
            ts = self._ui_list_failures.get(key)
        # WARNING: Decompyle incomplete

        
        def clear_batches_load_failures(self = None, *, clear_cache):
            '''مسح سجلات فشل التحميل (والكاش اختياريًا).'''
            self._batches_page_failures.clear()
            self._ui_list_failures.clear()
            if clear_cache:
                self._batches_page_cache.clear()
                self._batches_page_cache_order.clear()
                return None

        
        def _dashboard_snapshot_current_key(self = None):
            selected_router_id = int(self.state.selected_router_id) if self.state.selected_router_id else None
            return dashboard_snapshot_key(selected_router_id = selected_router_id)

        
        def _touch_dashboard_snapshot_key(self = None, key = None, *, max_items):
            
            try:
                self._dashboard_snapshot_cache_order.remove(key)
                self._dashboard_snapshot_cache_order.append(key)
                if len(self._dashboard_snapshot_cache_order) > max_items:
                    old = self._dashboard_snapshot_cache_order.pop(0)
                    self._dashboard_snapshot_cache.pop(old, None)
                    if len(self._dashboard_snapshot_cache_order) > max_items:
                        continue
                    return None
                return None
            except ValueError:
                continue


        
        def invalidate_dashboard_snapshots(self = None):
            '''تفريغ Snapshot الـ Dashboard عند أي تغيير يمس العدادات أو ملخصات الراوتر.'''
            self._dashboard_snapshot_cache.clear()
            self._dashboard_snapshot_cache_order.clear()
            self._dashboard_snapshot_failures.clear()
            self._dashboard_metric_cache.clear()

        
        def invalidate_dashboard_snapshot_views(self = None):
            '''تفريغ عرض Dashboard فقط مع إبقاء كاش العدادات القصير.'''
            self._dashboard_snapshot_cache.clear()
            self._dashboard_snapshot_cache_order.clear()
            self._dashboard_snapshot_failures.clear()

        
        def invalidate_dashboard_snapshot_current_view(self = None):
            '''Invalidate only the active dashboard snapshot key after sync.'''
            key = self._dashboard_snapshot_current_key()
            self._dashboard_snapshot_cache.pop(key, None)
            self._dashboard_snapshot_failures.pop(key, None)
            suppress(ValueError)
            self._dashboard_snapshot_cache_order.remove(key)
            None(None, None)
            self._dashboard_metric_cache.pop(key, None)
            return None
            with None:
                if not None:
                    pass
            continue

        
        def invalidate_dashboard_recent_activity_data(self = None):
            '''Force Dashboard recent-activity snapshots to read fresh batch rows.'''
            self.invalidate_dashboard_snapshot_current_view()
            self._ui_batches_cache.clear()
            self._ui_batches_cache_order.clear()
            self.invalidate_batches_pages()

        
        def invalidate_dashboard_interface_card_data(self = None):
            '''Refresh Dashboard card inputs without blanking the currently rendered snapshot.'''
            key = self._dashboard_snapshot_current_key()
            self._dashboard_metric_cache.pop(key, None)
            self._dashboard_snapshot_failures.pop(key, None)
            self._ui_batches_cache.clear()
            self._ui_batches_cache_order.clear()
            self.invalidate_batches_pages()
            self.invalidate_accounting_snapshot_current_view()

        
        def refresh_cached_dashboard_router_info(self = None):
            '''Update router-status fields in the current Dashboard snapshot without refreshing recent activity.'''
            key = self._dashboard_snapshot_current_key()
            item = self._dashboard_snapshot_cache.get(key)
        # WARNING: Decompyle incomplete

        
        def refresh_main_content_view_now(self = None):
            '''Rebuild the active main content frame without changing navigation state.'''
            if self.state.screen != 'main':
                return False
        # WARNING: Decompyle incomplete

        
        def refresh_dashboard_view_now(self = None):
            '''Render the active Dashboard host immediately after its cached snapshot changes.'''
            if not self.state.screen != 'main':
                if not getattr(self.state, 'nav_index', 0):
                    getattr(self.state, 'nav_index', 0)
                if int(0) != 0:
                    return False
            
            try:
                refresh_cb = getattr(self, '_dashboard_refresh', None)
                if callable(refresh_cb):
                    
                    try:
                        if bool(refresh_cb(update_control = False)):
                            suppress(Exception)
                            self.page.update()
                            
                            try:
                                None(None, None)
                                return True
                                if self.refresh_main_content_view_now():
                                    return True
                                self.request_background_rebuild(delay_s = 0)
                                return False
                                except Exception:
                                    refresh_cb = None
                                    continue
                                with None:
                                    if not None:
                                        pass
                                
                                try:
                                    return True
                                    
                                    try:
                                        pass
                                    except Exception:
                                        ex = None
                                        self.log_exception(ex, context = 'dashboard_refresh_now')
                                        ex = None
                                        del ex
                                        continue
                                        ex = None
                                        del ex






        
        def get_cached_dashboard_snapshot(self = None, *, max_age_s):
            key = self._dashboard_snapshot_current_key()
            item = self._dashboard_snapshot_cache.get(key)
        # WARNING: Decompyle incomplete

        
        def peek_dashboard_snapshot(self = None):
            key = self._dashboard_snapshot_current_key()
            item = self._dashboard_snapshot_cache.get(key)
        # WARNING: Decompyle incomplete

        
        def is_dashboard_snapshot_loading(self = None):
            key = self._dashboard_snapshot_current_key()
            if key not in self._dashboard_snapshot_loading:
                self._dashboard_snapshot_loading_started.pop(key, None)
                return False
            started = self._dashboard_snapshot_loading_started.get(key)
            timeout_s = max(2, float(self._dashboard_snapshot_timeout_s))
        # WARNING: Decompyle incomplete

        
        def is_dashboard_snapshot_failed_recent(self = None):
            key = self._dashboard_snapshot_current_key()
            ts = self._dashboard_snapshot_failures.get(key)
        # WARNING: Decompyle incomplete

        
        def start_load_dashboard_snapshot(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _accounting_snapshot_current_key(self = None):
            selected_router_id = int(self.state.selected_router_id) if self.state.selected_router_id else None
            return accounting_snapshot_key(selected_router_id = selected_router_id, date_from = self.state.accounting_date_from, date_to = self.state.accounting_date_to)

        
        def _touch_accounting_snapshot_key(self = None, key = None, *, max_items):
            
            try:
                self._accounting_snapshot_cache_order.remove(key)
                self._accounting_snapshot_cache_order.append(key)
                if len(self._accounting_snapshot_cache_order) > max_items:
                    old = self._accounting_snapshot_cache_order.pop(0)
                    self._accounting_snapshot_cache.pop(old, None)
                    if len(self._accounting_snapshot_cache_order) > max_items:
                        continue
                    return None
                return None
            except ValueError:
                continue


        
        def invalidate_accounting_snapshots(self = None):
            '''تفريغ Snapshot الحسابات عند أي تغيير يمس الـ Ledger أو الباقات أو الراوترات.'''
            self._accounting_snapshot_cache.clear()
            self._accounting_snapshot_cache_order.clear()
            self._accounting_snapshot_failures.clear()

        
        def invalidate_accounting_snapshot_current_view(self = None):
            '''Invalidate only the active accounting snapshot key after sync.'''
            key = self._accounting_snapshot_current_key()
            self._accounting_snapshot_cache.pop(key, None)
            self._accounting_snapshot_failures.pop(key, None)
            suppress(ValueError)
            self._accounting_snapshot_cache_order.remove(key)
            None(None, None)
            return None
            with None:
                if not None:
                    pass

        
        def get_cached_accounting_snapshot(self = None, *, max_age_s):
            key = self._accounting_snapshot_current_key()
            item = self._accounting_snapshot_cache.get(key)
        # WARNING: Decompyle incomplete

        
        def peek_accounting_snapshot(self = None):
            key = self._accounting_snapshot_current_key()
            item = self._accounting_snapshot_cache.get(key)
        # WARNING: Decompyle incomplete

        
        def is_accounting_snapshot_loading(self = None):
            key = self._accounting_snapshot_current_key()
            if key not in self._accounting_snapshot_loading:
                self._accounting_snapshot_loading_started.pop(key, None)
                return False
            started = self._accounting_snapshot_loading_started.get(key)
            timeout_s = max(2, float(self._accounting_snapshot_timeout_s))
        # WARNING: Decompyle incomplete

        
        def is_accounting_snapshot_failed_recent(self = None):
            key = self._accounting_snapshot_current_key()
            ts = self._accounting_snapshot_failures.get(key)
        # WARNING: Decompyle incomplete

        
        def clear_accounting_snapshot_failure(self = None):
            self._accounting_snapshot_failures.pop(self._accounting_snapshot_current_key(), None)

        
        def reset_accounting_local_sync_session(self = None):
            '''Prepare accounting defaults and its one automatic refresh for a new login.'''
            self._accounting_local_sync_entry_epoch = 0
            self._accounting_local_sync_completed_epoch = -1
            self._accounting_local_sync_running = False
            self._accounting_local_sync_error = ''
            self._accounting_local_sync_progress = (0, 0, '')
            self._accounting_progress_refresh = None
            selected_router_id = getattr(self.state, 'selected_router_id', None)
        # WARNING: Decompyle incomplete

        
        def mark_accounting_local_sync_requested(self = None):
            '''Request another local refresh after the automatic once-per-session run.'''
            if not getattr(self, '_accounting_local_sync_entry_epoch', 0):
                getattr(self, '_accounting_local_sync_entry_epoch', 0)
            self._accounting_local_sync_entry_epoch = max(0, int(0)) + 1
            self._accounting_local_sync_error = ''
            self._accounting_local_sync_progress = (0, 0, self.t('accounting_local_sync_preparing'))
            return self._accounting_local_sync_entry_epoch

        
        def is_accounting_local_sync_running(self = None):
            return bool(getattr(self, '_accounting_local_sync_running', False))

        
        def accounting_local_sync_progress(self = None):
            (done, total, message) = getattr(self, '_accounting_local_sync_progress', (0, 0, ''))
            if not done:
                done
            if not total:
                total
            if not message:
                message
            if not getattr(self, '_accounting_local_sync_error', ''):
                getattr(self, '_accounting_local_sync_error', '')
            return (max(0, int(0)), max(0, int(0)), str(''), str(''))

        
        def request_accounting_local_sync(self = None):
            '''Force another local-only refresh, used by the accounting refresh action.'''
            self.mark_accounting_local_sync_requested()
            return self.start_accounting_local_sync()

        
        def start_accounting_local_sync(self = None):
            '''Refresh accounting from the downloaded UM database without router I/O.'''
            pass
        # WARNING: Decompyle incomplete

        
        def start_load_accounting_snapshot(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _is_ui_list_fresh(self = None, item = None, *, max_age_s):
            pass
        # WARNING: Decompyle incomplete

        
        def set_cached_routers(self = None, routers = None):
            self._ui_routers_cache = (time.monotonic(), list(routers))

        
        def peek_cached_routers(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def is_cached_routers_fresh(self = None, *, max_age_s):
            return self._is_ui_list_fresh(self._ui_routers_cache, max_age_s = max_age_s)

        
        def get_cached_routers(self = None, *, max_age_s):
            if not self._is_ui_list_fresh(self._ui_routers_cache, max_age_s = max_age_s):
                return None
            return list(self._ui_routers_cache[1])

        
        def is_routers_loading(self = None):
            key = 'routers'
            if key not in self._ui_lists_loading:
                self._ui_lists_loading_started.pop(key, None)
                return False
            started = self._ui_lists_loading_started.get(key)
        # WARNING: Decompyle incomplete

        
        def start_load_routers(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def set_cached_plans(self = None, plans = None):
            self._ui_plans_cache = (time.monotonic(), list(plans))

        
        def _upsert_cached_plan(self = None, plan = None):
            '''تحديث كاش الباقات محلياً بعد إضافة/تعديل ناجح بدون انتظار إعادة تحميل القائمة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _remove_cached_plan(self = None, plan_id = None):
            '''إزالة باقة محذوفة من الكاش الحالي إن كان محملاً.'''
            pass
        # WARNING: Decompyle incomplete

        
        def peek_cached_plans(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def is_cached_plans_fresh(self = None, *, max_age_s):
            return self._is_ui_list_fresh(self._ui_plans_cache, max_age_s = max_age_s)

        
        def get_cached_plans(self = None, *, max_age_s):
            if not self._is_ui_list_fresh(self._ui_plans_cache, max_age_s = max_age_s):
                return None
            return list(self._ui_plans_cache[1])

        
        def is_plans_loading(self = None):
            key = 'plans'
            if key not in self._ui_lists_loading:
                self._ui_lists_loading_started.pop(key, None)
                return False
            started = self._ui_lists_loading_started.get(key)
        # WARNING: Decompyle incomplete

        
        def start_load_plans(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _batches_cache_key(self = None, *, limit, router_id):
            pass
        # WARNING: Decompyle incomplete

        
        def _default_batches_router_id(self = None, router_id = None):
            pass
        # WARNING: Decompyle incomplete

        
        def set_cached_batches(self = None, batches = None, *, limit, router_id):
            rid = self._default_batches_router_id(router_id)
            key = self._batches_cache_key(limit = limit, router_id = rid)
            self._ui_batches_cache[key] = (time.monotonic(), list(batches))
            self._touch_ui_batches_cache_key(key)

        
        def invalidate_cached_batches_list(self = None, *, limit, router_id):
            '''Clear cached recent-batch lists after creating or changing batches.'''
            rid = self._default_batches_router_id(router_id)
            keys = list(self._ui_batches_cache)
        # WARNING: Decompyle incomplete

        
        def _touch_ui_batches_cache_key(self = None, key = None, *, max_items):
            
            try:
                self._ui_batches_cache_order.remove(key)
                self._ui_batches_cache_order.append(key)
                if len(self._ui_batches_cache_order) > max_items:
                    old = self._ui_batches_cache_order.pop(0)
                    self._ui_batches_cache.pop(old, None)
                    if len(self._ui_batches_cache_order) > max_items:
                        continue
                    return None
                return None
            except ValueError:
                continue


        
        def peek_cached_batches(self = None, *, limit, router_id):
            key = self._batches_cache_key(limit = limit, router_id = self._default_batches_router_id(router_id))
            item = self._ui_batches_cache.get(key)
        # WARNING: Decompyle incomplete

        
        def is_cached_batches_fresh(self = None, *, limit, max_age_s, router_id):
            key = self._batches_cache_key(limit = limit, router_id = self._default_batches_router_id(router_id))
            return self._is_ui_list_fresh(self._ui_batches_cache.get(key), max_age_s = max_age_s)

        
        def get_cached_batches(self = None, *, limit, max_age_s, router_id):
            key = self._batches_cache_key(limit = limit, router_id = self._default_batches_router_id(router_id))
            item = self._ui_batches_cache.get(key)
            if not self._is_ui_list_fresh(item, max_age_s = max_age_s):
                return None
        # WARNING: Decompyle incomplete

        
        def is_batches_loading(self = None, *, limit, router_id):
            rid = self._default_batches_router_id(router_id)
            if not limit:
                limit
            if not rid:
                rid
            key = f'''batches:{int(200)}:{'all'}'''
            if key not in self._ui_lists_loading:
                self._ui_lists_loading_started.pop(key, None)
                return False
            started = self._ui_lists_loading_started.get(key)
        # WARNING: Decompyle incomplete

        
        def start_load_batches(self = None, *, limit, router_id):
            pass
        # WARNING: Decompyle incomplete

        
        def _um_sessions_bytes_key(self = None, *, router_id, search_term, search_field, address_prefix, date_from, date_to):
            if not search_term:
                search_term
            term = ''.strip().lower()
            if not search_field:
                search_field
            field = ''.strip().lower()
            if not address_prefix:
                address_prefix
            address = ''.strip()
        # WARNING: Decompyle incomplete

        
        def get_cached_um_sessions_total_bytes(self = None, *, router_id, search_term, search_field, address_prefix, date_from, date_to):
            return self._um_sessions_bytes_cache.get(self._um_sessions_bytes_key(router_id = router_id, search_term = search_term, search_field = search_field, address_prefix = address_prefix, date_from = date_from, date_to = date_to))

        
        def is_um_sessions_total_bytes_loading(self = None, *, router_id, search_term, search_field, address_prefix, date_from, date_to):
            return self._um_sessions_bytes_key(router_id = router_id, search_term = search_term, search_field = search_field, address_prefix = address_prefix, date_from = date_from, date_to = date_to) in self._um_sessions_bytes_loading

        
        def _touch_um_sessions_bytes_key(self = None, key = None, *, max_items):
            
            try:
                self._um_sessions_bytes_cache_order.remove(key)
                self._um_sessions_bytes_cache_order.append(key)
                if len(self._um_sessions_bytes_cache_order) > max_items:
                    old = self._um_sessions_bytes_cache_order.pop(0)
                    self._um_sessions_bytes_cache.pop(old, None)
                    if len(self._um_sessions_bytes_cache_order) > max_items:
                        continue
                    return None
                return None
            except ValueError:
                continue


        
        def start_load_um_sessions_total_bytes(self = None, *, router_id, search_term, search_field, address_prefix, date_from, date_to):
            '''حساب إجمالي بيانات جلسات UM في الخلفية وتخزينها في كاش مستقل عن الصفحات.'''
            pass
        # WARNING: Decompyle incomplete

        
        def sum_local_snapshot_um_sessions_bytes(self = None, *, router_id, search_term, search_field, address_prefix, date_from, date_to):
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def list_local_snapshot_um_session_address_prefixes(self = None, *, router_id):
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def list_um_session_device_filter_options(self = None, *, router_id):
            '''Return session device IDs from the downloaded UM snapshot only.

        This helper runs while the sessions view is being rebuilt (including
        after local search/sort changes), so it must never open a RouterOS API
        session.  The snapshot already stores the ``nasPortId`` values used by
        the filter.
        '''
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        _router_uses_cloud_connection = (lambda router = None: if router is not None:
router is not Noneif not getattr(router, 'connection_mode', 'direct'):
getattr(router, 'connection_mode', 'direct')bool(str('direct').strip().casefold() == 'cloud'))()
        
        def selected_router_uses_cloud_connection(self = None):
            '''Return whether the selected router is using the active Cloud login endpoint.'''
            router_id = getattr(self.state, 'selected_router_id', None)
        # WARNING: Decompyle incomplete

        
        def _cloud_session_token(self = None):
            session = self._client_api_session
            if not getattr(session, 'session_token', ''):
                getattr(session, 'session_token', '')
            token = str('').strip()
            if not token:
                raise RuntimeError('cloud_session_required')
            return token

        
        def _cloud_router_uid(self = None, router = None):
            if not getattr(router, 'router_uid', ''):
                getattr(router, 'router_uid', '')
            router_uid = self._normalize_router_uid_for_storage(str(''))
            if not router_uid:
                raise RuntimeError('cloud_router_uid_required')
            return router_uid

        
        def _report_cloud_um_sync_event(self = None, *, router, event, job, error, metrics):
            if not event:
                event
            if not re.sub('[^a-z0-9_]+', '_', str('unknown').strip().casefold()).strip('_'):
                re.sub('[^a-z0-9_]+', '_', str('unknown').strip().casefold()).strip('_')
            normalized_event = 'unknown'
            parts = [
                f'''event={normalized_event}''']
        # WARNING: Decompyle incomplete

        
        def _download_cloud_um_snapshot(self = None, router = None):
            pass
        # WARNING: Decompyle incomplete

        
        def fetch_hotspot_page_for_connection(self = None, manager = None, router = None, *, profile_id, profile_name):
            if not self._router_uses_cloud_connection(router):
                return manager.fetch_page(router, profile_id = profile_id, profile_name = profile_name)
            uid = None._cloud_router_uid(router)
            root = self.config.data_dir / 'cloud-files' / 'hotspot'
            root.mkdir(parents = True, exist_ok = True)
            archive = root / f'''snapshot-{secrets.token_hex(8)}.zip'''
            artifact = self._cloud_file_transport.download_hotspot_snapshot(session_token = self._cloud_session_token(), router_uid = uid, profile_id = profile_id, profile_name = profile_name, destination = archive)
            
            try:
                snapshot_from_cloud_archive = snapshot_from_cloud_archive
                import mkcards.infra.mikrotik.cloud_hotspot_pages
                artifact.path.unlink(missing_ok = True)
                return snapshot_from_cloud_archive(manager = manager, router = router, archive_path = artifact.path)
            except:
                artifact.path.unlink(missing_ok = True)


        
        def deploy_hotspot_pages_for_connection(self = None, manager = None, router = None, *, snapshot, drafts, asset_drafts):
            self._require_router_mutation_authorization(feature = 'hotspot.pages.manage')
            if not self._router_uses_cloud_connection(router):
                if snapshot.kind == 'replacement':
                    return manager.deploy_replacement(router, snapshot = snapshot)
                if not drafts:
                    drafts
                if not asset_drafts:
                    asset_drafts
                return None.deploy_changes(router, snapshot = snapshot, drafts = { }, asset_drafts = { })
            root = None.config.data_dir / 'cloud-files' / 'hotspot'
            archive = root / f'''deploy-{secrets.token_hex(8)}.zip'''
            build_cloud_deploy_archive = build_cloud_deploy_archive
            deployment_result_from_cloud_job = deployment_result_from_cloud_job
            import mkcards.infra.mikrotik.cloud_hotspot_pages
            (archive_path, changed) = build_cloud_deploy_archive(manager = manager, snapshot = snapshot, destination = archive, drafts = drafts, asset_drafts = asset_drafts)
            
            try:
                job = self._cloud_file_transport.deploy_hotspot_archive(session_token = self._cloud_session_token(), router_uid = self._cloud_router_uid(router), profile_id = snapshot.profile.profile_id, profile_name = snapshot.profile.name, expected_remote_directory = snapshot.profile.effective_directory, archive_path = archive_path)
                archive_path.unlink(missing_ok = True)
                return deployment_result_from_cloud_job(job.response, changed_paths = changed)
            except:
                archive_path.unlink(missing_ok = True)


        
        def previous_hotspot_page_for_connection(self = None, manager = None, router = None, *, profile_id, profile_name):
            if self._router_uses_cloud_connection(router):
                return self.t('cloud_previous_version')
            return None.previous_page_directory(router, profile_id = profile_id, profile_name = profile_name)

        
        def rollback_hotspot_page_for_connection(self = None, manager = None, router = None, *, profile_id, profile_name):
            self._require_router_mutation_authorization(feature = 'hotspot.pages.manage')
            if not self._router_uses_cloud_connection(router):
                return manager.rollback_previous_page(router, profile_id = profile_id, profile_name = profile_name)
            job = None._cloud_file_transport.rollback_hotspot_pages(session_token = self._cloud_session_token(), router_uid = self._cloud_router_uid(router), profile_id = profile_id)
            rollback_result_from_cloud_job = rollback_result_from_cloud_job
            import mkcards.infra.mikrotik.cloud_hotspot_pages
            return rollback_result_from_cloud_job(job.response)

        
        def build_cloud_connection_router(self = None, router_id = None):
            pass
        # WARNING: Decompyle incomplete

        
        def resolve_cloud_login_router(self = None, *, gateway_host, external_api_port):
            '''Resolve Cloud identity from its server-assigned unique endpoint.'''
            profile = find_cloud_router_profile_by_endpoint(self.db, gateway_host = gateway_host, external_api_port = external_api_port)
        # WARNING: Decompyle incomplete

        
        async def recover_cloud_connection_before_login(self = None, *, router, routeros_api_port):
            '''Repair a stale Cloud route before the RouterOS login attempt.

        The public gateway port remains server-owned. Only the private API
        target and the submitted RouterOS credentials are changed. FTP is read
        by the server from ``/ip service`` after API authentication succeeds.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        def router_has_cloud_profile(self = None, router_id = None):
            pass
        # WARNING: Decompyle incomplete

        
        def selected_cloud_router_details(self = None):
            router_id = self.state.selected_router_id
        # WARNING: Decompyle incomplete

        
        def selected_cloud_router_details_loading(self = None):
            router_id = self.state.selected_router_id
        # WARNING: Decompyle incomplete

        
        def selected_cloud_router_provisioning(self = None):
            router_id = self.state.selected_router_id
        # WARNING: Decompyle incomplete

        
        def selected_cloud_router_details_not_found(self = None):
            router_id = self.state.selected_router_id
        # WARNING: Decompyle incomplete

        
        def selected_cloud_router_details_error(self = None):
            router_id = self.state.selected_router_id
        # WARNING: Decompyle incomplete

        
        def start_load_selected_cloud_router_details(self = None, *, force):
            pass
        # WARNING: Decompyle incomplete

        
        async def _prompt_cloud_router_service_ports(self = None, *, router, suggested):
            '''Request private RouterOS ports when a domain hides ``/ip service``.

        The values belong to the customer router itself.  In particular, the
        public domain/NAT port is never silently stored as the private API
        target used by the Cloud gateway.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        async def _verify_pending_cloud_router_endpoint(self = None, *, local_router, cloud_endpoint_router, details, transfer_completed, verify_timeout_seconds, retry_delay_seconds):
            '''Finish a slow Cloud activation without provisioning it a second time.'''
            pass
        # WARNING: Decompyle incomplete

        
        async def create_cloud_for_selected_router(self = None, _event = None):
            pass
        # WARNING: Decompyle incomplete

        
        def list_routers(self = None):
            '''إرجاع قائمة الراوترات من قاعدة البيانات.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _router_with_active_connection(self = None, router = None):
            '''Overlay the active login endpoint on a router loaded from storage.

        Cloud keeps the local endpoint in the database so the user can still
        connect locally later.  Router mutations that reload that row must use
        the active Cloud host, port, credentials and TLS mode instead.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        def get_router(self = None, router_id = None):
            '''جلب راوتر حسب المعرّف مع محاولة البحث في الكاش لتجنب فتح اتصال بقاعدة البيانات.'''
            active = getattr(self, '_active_router_connection', None)
        # WARNING: Decompyle incomplete

        
        def plan_matches_router(self = None, plan = None, router_id = None, *, include_unassigned):
            '''التحقق من أن الباقة تنتمي إلى الراوتر المحدد.'''
            router_uid = None
        # WARNING: Decompyle incomplete

        
        def list_plans(self = None, *, router_id, include_unassigned, auth_mode):
            '''إرجاع قائمة الباقات مع فلاتر اختيارية (راوتر/نمط مصادقة).'''
            auth_mode_value = None
            if isinstance(auth_mode, AuthMode):
                auth_mode_value = auth_mode.value
        # WARNING: Decompyle incomplete

        
        def get_plan(self = None, plan_id = None):
            '''جلب باقة حسب المعرّف مع محاولة البحث في الكاش لتجنب فتح اتصال بقاعدة البيانات.'''
            pass
        # WARNING: Decompyle incomplete

        
        def plan_name_exists(self = None, name = None, *, router_id, exclude_plan_id):
            '''التحقق من تكرار اسم الباقة داخل نفس الراوتر فقط.'''
            if not name:
                name
            target = str('').strip().lower()
            if not target:
                return False
        # WARNING: Decompyle incomplete

        
        def list_batches(self = None, limit = None, *, router_id):
            '''إرجاع قائمة الدفعات للراوتر الحالي (مع حد أعلى).'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def get_batch(self = None, batch_id = None):
            '''جلب دفعة حسب المعرّف.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def get_batch_password_mode_info(self = None, *, batch_id):
            '''قراءة صنف كلمات مرور دفعة واحدة بالاعتماد على batch_id فقط.'''
            bid = int(batch_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def get_batch_username_edge_info(self = None, *, batch_id):
            '''Return lightweight username information for the edge-change dialog.'''
            bid = int(batch_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        _set_routeros_username_by_saved_id = (lambda resource = None, *, remote_id: if not remote_id:
remote_idsaved_id = str('').strip()if not username:
usernametarget_username = str('').strip()if not saved_id:
raise ValueError('err_batch_card_remote_id_required')if not target_username:
raise ValueError('err_username_required')if auth_mode == AuthMode.HOTSPOT_LOCAL:
username_keys = ('name',)elif not preferred_username_key:
preferred_username_keypreferred_key = str('username').strip().lower()username_keys = ('name', 'username') if preferred_key == 'name' else ('username', 'name')identities = (('.id', saved_id), ('id', saved_id), ('numbers', saved_id))last_error = None# WARNING: Decompyle incomplete
)()
        _set_routeros_password_by_saved_id = (lambda resource = None, *, remote_id: if not remote_id:
remote_idsaved_id = str('').strip()if not saved_id:
raise ValueError('err_batch_card_remote_id_required')last_error = None# WARNING: Decompyle incomplete
)()
        _routeros_script_string = (lambda value = None: if not value:
valuestr('').replace('\\', '\\\\').replace('$', '\\$').replace('"', '\\"').replace('\r', ' ').replace('\n', ' ').replace('\t', ' '))()
        
        def _run_routeros_app_split_scripts(self = None, session = None, *, items, chunk_size, result_name_prefix, runner_name_prefix, source_builder):
            '''Split in the app, then send every chunk as one RouterOS script.

        The router executes the received chunk as-is and never decides or
        changes batch boundaries. The same owned batch script records exact
        failed indexes so callers can update only successful local rows.
        '''
            if not items:
                return set()
            scripts = None.resource('/system/script')
            failed_indexes = set()
            if not chunk_size:
                chunk_size
            safe_chunk_size = max(1, min(128, int(64)))
            if not runner_name_prefix:
                runner_name_prefix
            if not str(result_name_prefix).strip():
                str(result_name_prefix).strip()
            owned_prefix = 'mkcards_batch'
        # WARNING: Decompyle incomplete

        
        def _set_routeros_passwords_by_saved_id_fast(self = None, session = None, *, command_path, updates):
            '''Send app-split password chunks as aggregated RouterOS scripts.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _set_routeros_usernames_by_saved_id_fast(self = None, session = None, *, command_path, username_key, updates):
            '''Send app-split username chunks as aggregated RouterOS scripts.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _activate_um_profiles_by_app_scripts(self = None, session = None, *, command_path, customer, profile_refs, usernames, user_ids):
            '''Split profile work in the app and send one script per app chunk.'''
            pass
        # WARNING: Decompyle incomplete

        change_batch_password_mode_by_id = (lambda self = None, *, batch_id: bid = int(batch_id)normalized_mode = normalize_batch_password_mode(mode)uow = SqlAlchemyUnitOfWork(db = self.db)# WARNING: Decompyle incomplete
)()
        change_batch_username_edge_by_id = (lambda self = None, *, batch_id: pass# WARNING: Decompyle incomplete
)()
        _normalize_selected_usernames = (lambda usernames = None: dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
)()
        
        def _remember_selected_um_username_changes(self = None, *, router_id, changes):
            '''Overlay successful renames until the downloaded UM snapshot catches up.'''
            rid = int(router_id)
            all_overrides = getattr(self, '_um_router_card_username_overrides', None)
            if not isinstance(all_overrides, dict):
                all_overrides = { }
                setattr(self, '_um_router_card_username_overrides', all_overrides)
            router_overrides = all_overrides.setdefault(rid, { })
            if not isinstance(router_overrides, dict):
                router_overrides = { }
                all_overrides[rid] = router_overrides
            if not changes:
                changes
            for old_username, new_username in dict({ }).items():
                if not old_username:
                    old_username
                old_name = str('').strip()
                if not new_username:
                    new_username
                new_name = str('').strip()
                if old_name and new_name or old_name == new_name:
                    continue
                for source_name, current_name in list(router_overrides.items()):
                    if not current_name:
                        current_name
                    if not str('').strip() == old_name:
                        continue
                    router_overrides[source_name] = new_name
                router_overrides[old_name] = new_name

        
        def selected_um_username_overrides(self = None, *, router_id, usernames):
            pass
        # WARNING: Decompyle incomplete

        
        def _selected_um_card_passwords(self = None, *, router_id, usernames, synced_rows):
            '''Resolve current passwords locally without widening the router mutation.'''
            rid = int(router_id)
            cleaned = self._normalize_selected_usernames(usernames)
            if not cleaned:
                return { }
        # WARNING: Decompyle incomplete

        
        def get_selected_um_cards_password_mode_info(self = None, *, router_id, usernames):
            cleaned = self._normalize_selected_usernames(usernames)
            if not cleaned:
                raise ValueError(self.t('um_router_cards_select_first'))
            rows = self.lookup_synced_um_users_by_username(router_id = int(router_id), usernames = cleaned)
            passwords = self._selected_um_card_passwords(router_id = int(router_id), usernames = cleaned, synced_rows = rows)
        # WARNING: Decompyle incomplete

        
        def get_selected_um_cards_username_edge_info(self = None, *, router_id, usernames):
            del router_id
            cleaned = self._normalize_selected_usernames(usernames)
            if not cleaned:
                raise ValueError(self.t('um_router_cards_select_first'))
            return {
                'count': min,
                'min_length': (lambda .0: pass# WARNING: Decompyle incomplete
)(cleaned()),
                'examples': cleaned[:3] }

        
        def _update_selected_um_passwords_locally(self = None, *, router_id, passwords):
            rid = int(router_id)
            if not passwords:
                passwords
        # WARNING: Decompyle incomplete

        change_selected_um_cards_password_mode = (lambda self = None, *, router_id: rid = int(router_id)cleaned = self._normalize_selected_usernames(usernames)if not cleaned:
raise ValueError(self.t('um_router_cards_select_first'))self.require_um_card_mutation_sync(router_id = rid, feature = 'cards.passwords.change')router = self.get_router(rid)# WARNING: Decompyle incomplete
)()
        change_selected_um_cards_username_edge = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        classify_selected_um_card_profiles = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        
        def _mark_selected_um_profiles_active(self = None, *, router_id, profiles_by_username):
            rid = int(router_id)
            if not profiles_by_username:
                profiles_by_username
        # WARNING: Decompyle incomplete

        apply_selected_um_card_profiles = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        delete_selected_um_cards_from_router = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()()
        
        def delete_batch(self = None, batch_id = None):
            '''حذف دفعة (مع vouchers التابعة لها) من قاعدة البيانات.'''
            (deleted, _) = self.delete_batch_with_sales(int(batch_id), delete_with_sales = False)
            return bool(deleted)

        
        def delete_deferred_batch_local(self = None, *, batch_id):
            '''Delete a not-yet-activated deferred batch from local storage only.

        Only tables owned directly by the batch are removed. Router snapshot,
        session, and accounting rows remain untouched because they represent
        MikroTik state or historical data rather than this local draft.
        '''
            bid = int(batch_id)
            deleted_vouchers = 0
            deleted_tasks = 0
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def delete_batch_with_sales(self = None, batch_id = None, *, delete_with_sales):
            '''عدم تعديل التخزين المحلي أثناء حذف الراوتر.

        Returns:
            (exists, 0)؛ الأرشفة المحلية تتم من المزامنة فقط.
        '''
            bid = int(batch_id)
            purged_sales = 0
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def delete_usermanager_batch_local(self = None, *, batch_id):
            '''Delete one UM batch and its current local user snapshot rows.

        Accounting/session history is intentionally preserved.  Removing the
        batch vouchers and ``synced_um_users`` rows releases both local
        duplicate guards after the corresponding router users were deleted.
        '''
            bid = int(batch_id)
            deleted_synced_users = 0
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def update_batch_plan(self = None, *, batch_id, plan_id):
            '''تحديث الباقة المرتبطة بدفعة (محلياً) وإرجاع True عند النجاح.'''
            bid = int(batch_id)
            pid = int(plan_id)
            router = None
            plan = None
            batch_created_at = None
            voucher_usernames = []
            voucher_remote_ids = { }
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def count_batches_in_created_range(self = None, *, start, end, router_id, plan_id):
            '''إرجاع (عدد الدفعات, عدد الكروت) لدفعات تم إنشاؤها ضمن نطاق تاريخ (created_at).

        ملاحظة:
        - النطاق شامل (>= start و <= end).
        - "عدد الكروت" يحسب بعدد vouchers داخل الدفعات المطابقة.
        '''
            if end < start:
                raise ValueError('end must be >= start')
            (start_q, end_q) = self._to_utc_naive_range(start, end)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def delete_batches_by_created_range(self = None, *, start, end, router_id, plan_id, delete_with_sales):
            '''إرجاع عدادات النطاق بدون تعديل التخزين المحلي.

        حذف الراوتر لا يعلّم السجلات المحلية؛ الأرشفة المحلية تتم من المزامنة فقط.
        '''
            if end < start:
                raise ValueError('end must be >= start')
            (start_q, end_q) = self._to_utc_naive_range(start, end)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_voucher_usernames_by_batch_created_range(self = None, *, start, end, router_id, plan_id):
            '''إرجاع usernames للكروت ضمن نطاق تاريخ إنشاء الدفعات (Best-effort).'''
            if end < start:
                raise ValueError('end must be >= start')
            (start_q, end_q) = self._to_utc_naive_range(start, end)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def sum_batch_counts_by_plan_ids(self = None, plan_ids = None):
            '''إرجاع خريطة plan_id -> إجمالي عدد الكروت (SUM(count)) بدون تحميل كل الدفعات.'''
            if not plan_ids:
                return { }
            uow = None(db = self.db)
        # WARNING: Decompyle incomplete

        
        def map_batch_plan_ids(self = None, batch_ids = None):
            '''إرجاع خريطة batch_id -> plan_id (مفيدة للعرض بدون تحميل كل الدفعات).'''
            if not batch_ids:
                return { }
            uow = None(db = self.db)
        # WARNING: Decompyle incomplete

        
        def map_batch_router_ids(self = None, batch_ids = None):
            '''Resolve router ownership for visible batches outside cached references.'''
            if not batch_ids:
                return { }
            uow = None(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_voucher_usernames_by_batch(self = None, *, batch_id):
            '''إرجاع قائمة usernames لدفعة (بدون تحميل كل حقول voucher).'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def voucher_username_exists(self = None, *, username):
            '''التحقق من وجود username داخل جدول vouchers (تطابق كامل).'''
            if not username:
                username
            value = str('').strip()
            if not value:
                return False
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def lookup_vouchers_by_username(self = None, *, usernames):
            '''إرجاع مجموعة usernames الموجودة داخل جدول vouchers (للتحقق من التكرار بسرعة).'''
            if not usernames:
                usernames
        # WARNING: Decompyle incomplete

        
        def lookup_voucher_serials_by_username(self = None, *, usernames):
            '''إرجاع خريطة username -> serial_number من قاعدة البيانات المحلية.'''
            if not usernames:
                usernames
        # WARNING: Decompyle incomplete

        
        def lookup_voucher_passwords_by_username(self = None, *, usernames):
            '''إرجاع كلمات المرور المحلية المعروفة لاستخدامها عند غيابها من لقطة الراوتر.'''
            if not usernames:
                usernames
        # WARNING: Decompyle incomplete

        
        def lookup_um_plan_fallbacks_by_username(self = None, *, router_id, usernames):
            '''إرجاع خريطة username -> حدود/اسم الخطة المحلية لكروت User Manager.'''
            if not usernames:
                usernames
        # WARNING: Decompyle incomplete

        _normalize_serial_search_term = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
''digits = []for ch in text:
digits.append(str(unicodedata.decimal(ch)))if digits:
''.join(digits)Noneexcept Exception:
continue)()
        _voucher_serial_text_expr = (lambda : cast(func.coalesce(VoucherORM.serial_number, VoucherORM.id), String))()
        
        def _normalized_serial_like_pattern(self = None, value = None):
            normalized = self._normalize_serial_search_term(value)
            if not normalized or normalized.isdigit():
                return None
            return f'''%{normalized}%'''

        _username_search_like_pattern = (lambda term = None, field = None: if not field:
fieldnormalized_field = str('').strip().lower()if normalized_field == 'username_prefix':
f'''{term}%'''if None == 'username_suffix':
f'''%{term}'''f'''{term}%''')()
        
        def _voucher_usernames_matching_serial_subquery(self = None, pattern = None):
            return select(VoucherORM.username).where(self._voucher_serial_text_expr().like(pattern))

        _synced_um_voucher_serial_subquery = (lambda : select(func.coalesce(VoucherORM.serial_number, VoucherORM.id)).where(VoucherORM.username == SyncedUmUserORM.username).limit(1).correlate(SyncedUmUserORM).scalar_subquery())()
        
        def update_voucher_credentials(self = None, *, voucher_id, username, password):
            '''تحديث بيانات voucher (username/password) بشكل مباشر.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def update_voucher_credentials_bulk(self = None, *, updates):
            '''تحديث بيانات vouchers دفعة واحدة (username/password) لتقليل كلفة فتح معاملات متعددة.'''
            if not updates:
                return 0
            normalized = []
        # WARNING: Decompyle incomplete

        
        def lookup_synced_um_users_by_username(self = None, *, router_id, usernames):
            '''إرجاع خريطة username -> SyncedUmUserORM من snapshot المزامنة (مع chunking).'''
            if not usernames:
                usernames
        # WARNING: Decompyle incomplete

        
        def _recent_provisioned_um_users(self = None, *, router_id, snapshot_source, usernames):
            '''Confirmed local additions newer than the downloaded router snapshot.'''
            acquired_at = local_snapshot_acquired_at(snapshot_source[0])
        # WARNING: Decompyle incomplete

        
        def lookup_current_um_router_cards(self = None, *, router_id, usernames):
            '''Look up card presence using the same source as All router cards.'''
            rid = int(router_id)
            names = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
            if not names:
                return { }
            local = list.lookup_synced_um_users_by_username(router_id = rid, usernames = names)
            excluded = self.lookup_deleted_um_usernames(router_id = rid, usernames = names)
            (lambda .0: pass# WARNING: Decompyle incomplete
)(local.items()())
        # WARNING: Decompyle incomplete

        
        def lookup_deleted_um_usernames(self = None, *, router_id, usernames):
            '''Return selected UM names hidden by local post-delete tombstones.'''
            cleaned = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
            if not cleaned:
                return set()
            deleted = list()
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def lookup_um_remote_ids_by_username(self = None, *, router_id, usernames):
            '''إرجاع خريطة username -> remote_id من snapshot ثم ledger.

        نعتمد على البيانات المحلية أولاً لتجنب استعلامات RouterOS الإضافية أثناء الحذف.
        '''
            if not usernames:
                usernames
        # WARNING: Decompyle incomplete

        
        def _is_trusted_um_delete_remote_id(self = None, *, router, remote_id, strategy):
            if not remote_id:
                remote_id
            remote_id_s = str('').strip()
            if not remote_id_s:
                return False
            resolved_strategy = strategy
        # WARNING: Decompyle incomplete

        
        def _trusted_um_delete_remote_ids(self = None, *, router, remote_ids, strategy):
            if not remote_ids:
                remote_ids
        # WARNING: Decompyle incomplete

        
        def _trusted_um_batch_delete_remote_ids(self = None, *, router, remote_ids, strategy):
            '''Remote IDs المسموحة لحذف دفعة محددة.

        نقبل IDs الرقمية المحفوظة من snapshot في ROS6 وROS7، ثم يحولها
        مسار الحذف المشترك محلياً إلى صيغة RouterOS الداخلية ``*HEX``.
        '''
            resolved_strategy = strategy
        # WARNING: Decompyle incomplete

        
        def _persist_batch_remote_ids(self = None, *, batch_id, remote_ids, context):
            '''حفظ remote_id المكتشف محلياً بشكل best-effort لدفعة محددة.'''
            if not batch_id:
                batch_id
            bid = int(0)
            if bid <= 0:
                return 0
            if not remote_ids:
                remote_ids
        # WARNING: Decompyle incomplete

        
        def _publish_backfilled_um_users(self = None, *, router, batch_id, remote_ids):
            '''Publish successful legacy additions once their real IDs are resolved.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
            batch = uow.batches.get(int(batch_id))
        # WARNING: Decompyle incomplete

        
        def _mirror_batch_to_um_accounting_ledger(self = None, *, router, plan, batch_id, usernames, remote_ids, created_at, raise_on_sqlite_locked, raise_on_error):
            '''تحديث Ledger الحسابات مباشرة بعد نجاح التفعيل بدون انتظار snapshot.'''
            if plan.auth_mode != AuthMode.RADIUS_USERMANAGER:
                return 0
        # WARNING: Decompyle incomplete

        
        def _schedule_local_provision_results_persist(self = None, *, batch_id, failed_usernames, remote_ids, mark_provisioned, wait_for_completion):
            '''Persist UM results; optionally finish before returning to the batch UI.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_mirror_batch_to_um_accounting_ledger(self = None, *, router, plan, batch_id, usernames, remote_ids, created_at, wait_for_completion):
            '''Publish UM users, optionally waiting for the local transaction to finish.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _apply_batch_plan_change_to_local_um_state(self = None, *, router, plan, batch_id, usernames, remote_ids, batch_created_at):
            '''تحديث snapshot/ledger المحليين بعد تغيير باقة دفعة User Manager.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _get_batch_remote_id_backfill_registry(self = None):
            registry = getattr(self, '_batch_remote_id_backfill_events', None)
            if not isinstance(registry, dict):
                registry = { }
                setattr(self, '_batch_remote_id_backfill_events', registry)
            lock = getattr(self, '_batch_remote_id_backfill_lock', None)
        # WARNING: Decompyle incomplete

        
        def _register_batch_remote_id_backfill(self = None, *, batch_id):
            if not batch_id:
                batch_id
            bid = int(0)
            (registry, lock) = self._get_batch_remote_id_backfill_registry()
            lock
            existing = registry.get(bid)
            if not isinstance(existing, threading.Event) and existing.is_set():
                None(None, None)
                return 
            event = None.Event()
            None(None, None)
            return 
            with None:
                if not None, event:
                    pass

        
        def _get_pending_batch_remote_id_backfills(self = None):
            pending = getattr(self, '_pending_batch_remote_id_backfills', None)
            if not isinstance(pending, dict):
                pending = { }
                setattr(self, '_pending_batch_remote_id_backfills', pending)
            lock = getattr(self, '_pending_batch_remote_id_backfills_lock', None)
        # WARNING: Decompyle incomplete

        
        def _queue_batch_remote_ids_backfill_after_display(self = None, *, router, batch_id, created_at, usernames):
            pass
        # WARNING: Decompyle incomplete

        
        def _flush_pending_batch_remote_id_backfills(self = None, *, context, batch_id):
            (pending, lock) = self._get_pending_batch_remote_id_backfills()
            payloads = []
            lock
        # WARNING: Decompyle incomplete

        
        def _wait_for_batch_remote_id_backfill(self = None, *, batch_id, context):
            if not batch_id:
                batch_id
            bid = int(0)
            if bid <= 0:
                return False
        # WARNING: Decompyle incomplete

        
        def _backfill_batch_remote_ids_async(self = None, *, router, batch_id, created_at, usernames):
            pass
        # WARNING: Decompyle incomplete

        
        def count_vouchers(self = None, *, batch_id, router_id, plan_id, allowed_plan_ids, status_values, search_term, search_field, archived_only, include_archived):
            '''إرجاع عدد vouchers (يدعم الفلترة/البحث) بدون تحميلها كلها.'''
            pass
        # WARNING: Decompyle incomplete

        
        def batch_voucher_status_counts(self = None, *, batch_id):
            '''إرجاع عدد كروت الدفعة حسب الحالة بدون تحميل كل الكروت.'''
            pass
        # WARNING: Decompyle incomplete

        
        def is_batch_fully_provisioned(self = None, *, batch_id):
            '''True إذا كانت كل كروت الدفعة في حالة نجاح تفعيل حسب عمود الحالة.'''
            counts = self.batch_voucher_status_counts(batch_id = batch_id)
            total = sum(counts.values())
            if total <= 0:
                return False
            success_total = counts.get(VoucherStatus.PROVISIONED, 0) + counts.get(VoucherStatus.PRINTED, 0)
            return success_total >= total

        _DEFERRED_MODE = 'deferred'
        _DEFERRED_PENDING = 'pending'
        _DEFERRED_ACTIVATING = 'activating'
        _DEFERRED_RECOVERY = 'recovery_required'
        _DEFERRED_ADDED = 'added'
        is_deferred_batch = (lambda cls = None, batch = None: if batch is not None:
batch is not Noneif not getattr(batch, 'provisioning_mode', ''):
getattr(batch, 'provisioning_mode', '')bool(str('').strip().lower() == cls._DEFERRED_MODE))()
        is_deferred_batch_waiting = (lambda cls = None, batch = None: if not cls.is_deferred_batch(batch):
Falseif not getattr(batch, 'deferred_status', ''):
getattr(batch, 'deferred_status', '')str('').strip().lower() != cls._DEFERRED_ADDED)()
        is_deferred_batch_pending = (lambda cls = None, batch = None: if not cls.is_deferred_batch(batch):
Falseif not getattr(batch, 'deferred_status', ''):
getattr(batch, 'deferred_status', '')status = str(cls._DEFERRED_PENDING).strip().lower()if status == cls._DEFERRED_PENDING:
status == cls._DEFERRED_PENDINGif not getattr(batch, 'activation_attempts', 0):
getattr(batch, 'activation_attempts', 0)if int(0) <= 0:
int(0) <= 0bool(getattr(batch, 'provisioned_at', None) is None))()
        
        def deferred_batch_status_label(self = None, batch = None):
            if not getattr(batch, 'deferred_status', ''):
                getattr(batch, 'deferred_status', '')
            status = str('').strip().lower()
            key = {
                self._DEFERRED_ADDED: 'advanced_batch_status_added',
                self._DEFERRED_RECOVERY: 'advanced_batch_status_recovery',
                self._DEFERRED_ACTIVATING: 'advanced_batch_status_activating',
                self._DEFERRED_PENDING: 'advanced_batch_status_pending' }.get(status, 'advanced_batch_status_pending')
            return self.t(key)

        
        def batch_lifecycle_status_label(self = None, batch = None):
            '''Compact status used by the shared recent-batches table.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _set_deferred_batch_status(self = None, *, batch_id, status, error, completed):
            bid = int(batch_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        _deferred_generation_payload = (lambda batch_row = None: try:
if not getattr(batch_row, 'generation_options', ''):
getattr(batch_row, 'generation_options', '')payload = json.loads(str('{}'))if isinstance(payload, dict):
payloadNoneexcept Exception:
payload = { }continue)()
        
        def _ensure_deferred_activation_users_snapshot(self = None, *, batch, auth_mode, progress):
            '''Build the users table on demand before the first deferred activation.'''
            router_id = int(batch.router_id)
            sync_required = False
        # WARNING: Decompyle incomplete

        
        def _prepare_deferred_batch_for_first_activation(self = None, *, batch_id):
            '''Repair collisions from the latest local users table, then mark every card NEEDS_ADD.

        This runs only while the advanced batch is still pending. Once a remote
        attempt starts, retries use reconciliation so a card already added before
        a connection loss is never renamed or added a second time.
        '''
            pass
        # WARNING: Decompyle incomplete

        activate_deferred_batch_safely = (lambda self = None, *, batch_id: bid = int(batch_id)uow = SqlAlchemyUnitOfWork(db = self.db)# WARNING: Decompyle incomplete
)()
        _PROVISION_RECOVERY_KEY = 'mkcards_provision_recovery'
        _PROVISION_STATE_COMPLETED = 'COMPLETED'
        _PROVISION_STATE_SYNC_REQUIRED = 'SYNC_REQUIRED'
        _PROVISION_STATE_NEEDS_ADD = 'NEEDS_ADD'
        _PROVISION_STATE_NEEDS_ACTIVATION = 'NEEDS_ACTIVATION'
        _PROVISION_STATE_CHECK_REQUIRED = 'CHECK_REQUIRED'
        _PROVISION_STATE_CONFLICT = 'CONFLICT'
        _PROVISION_STATE_ERROR = 'ERROR'
        _json_object_from_text = (lambda value = None: if not value:
{ }try:
parsed = json.loads(str(value))if isinstance(parsed, dict):
parsedNoneexcept Exception:
)()
        _voucher_provision_recovery = (lambda cls = None, value = None: payload = cls._json_object_from_text(value)recovery = payload.get(cls._PROVISION_RECOVERY_KEY)if isinstance(recovery, dict):
recovery)()
        _voucher_provision_recovery_state = (lambda cls = None, value = None: recovery = cls._voucher_provision_recovery(value)if not recovery.get('state'):
recovery.get('state')state = str('').strip().upper()state)()
        _voucher_provision_recovery_checked_at = (lambda cls = None, value = None: recovery = cls._voucher_provision_recovery(value)if not recovery.get('checked_at'):
recovery.get('checked_at')raw = str('').strip()if not raw:
None# WARNING: Decompyle incomplete
)()
        _merge_voucher_provision_recovery = (lambda cls = None, raw_json = None, *, state, reason: payload = cls._json_object_from_text(raw_json)current = payload.get(cls._PROVISION_RECOVERY_KEY)recovery = dict(current) if isinstance(current, dict) else { }if not state:
staterecovery.update({
'state': str(cls._PROVISION_STATE_CHECK_REQUIRED).strip().upper(),
'checked_at': _utcnow_naive().isoformat(timespec = 'seconds') })optional_values = {
'reason': reason,
'stage': stage,
'remote_id': remote_id,
'remote_presence': remote_presence,
'profile_state': profile_state,
'action': action,
'error': error }for key, value in optional_values.items():
if not value:
valuetext = str('').strip()if text:
recovery[key] = textcontinuerecovery.pop(key, None)payload[cls._PROVISION_RECOVERY_KEY] = recoveryjson.dumps(payload, ensure_ascii = False, separators = (',', ':')))()
        
        def _clear_batch_provision_recovery(self = None, *, batch_id):
            pass
        # WARNING: Decompyle incomplete

        
        def _invalidate_batches_after_provision_recovery_change(self = None):
            self._ui_batches_cache.clear()
            self._ui_batches_cache_order.clear()
            self.invalidate_batches_pages()

        
        def mark_batch_provision_reconcile_required(self = None, *, batch_id, reason, stage, error):
            '''Mark every card in a batch as needing precise reconciliation from Card Batches.'''
            bid = int(batch_id)
            if not reason:
                reason
            if not str('unknown').strip():
                str('unknown').strip()
            reason_text = 'unknown'
            if not stage:
                stage
            if not str('').strip():
                str('').strip()
            stage_text = None
            if not error:
                error
            if not str('').strip():
                str('').strip()
            error_text = None
            updated = 0
            total = 0
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def batch_provision_reconcile_summary(self = None, *, batch_id):
            '''Return local reconciliation marks for a batch without touching the router.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _write_batch_provision_reconcile_states(self = None, *, batch_id, states):
            bid = int(batch_id)
            if not states:
                states
        # WARNING: Decompyle incomplete

        
        def _batch_provision_sync_required_info(self = None, *, batch_id):
            pass
        # WARNING: Decompyle incomplete

        
        def is_batch_provision_sync_required(self = None, *, batch_id):
            return bool(self._batch_provision_sync_required_info(batch_id = batch_id).get('required'))

        
        def is_batch_provision_sync_pending(self = None, *, batch_id):
            return bool(self._batch_provision_sync_required_info(batch_id = batch_id).get('pending'))

        
        def open_batch_recovery_view(self = None, *, batch_id):
            '''Open Manage Cards > Card Batches and select a failed batch.'''
            pass
        # WARNING: Decompyle incomplete

        
        def start_batch_recovery_sync_ui(self = None, *, batch_id):
            '''Start the mandatory UM recovery sync without depending on table rendering.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _cleanup_router_scripts_after_batch_failure(self = None, *, router_id, stage):
            pass
        # WARNING: Decompyle incomplete

        _provision_reconcile_pace_seconds = (lambda : if not os.environ.get('MKCARDS_PROVISION_RECONCILE_PACE_MS', '25'):
os.environ.get('MKCARDS_PROVISION_RECONCILE_PACE_MS', '25')raw = str('25').strip()try:
pace_ms = float(raw)max(0, min(1000, pace_ms)) / 1000except Exception:
pace_ms = 25continue)()
        _pace_provision_reconcile = (lambda pace_seconds = None: if pace_seconds > 0:
time.sleep(pace_seconds)None)()
        _routeros_row_username = (lambda row = None: if not row:
''if not row.get('username'):
row.get('username')if not row.get('name'):
row.get('name')if not row.get('user'):
row.get('user')str('').strip())()
        _routeros_row_remote_id = (lambda row = None: if not row:
''if not row.get('.id'):
row.get('.id')if not row.get('id'):
row.get('id')if not row.get('ret'):
row.get('ret')str('').strip())()
        _um_row_matches_batch_metadata = (lambda row = None, *, batch_id: pass# WARNING: Decompyle incomplete
)()
        
        def _targeted_hotspot_user_rows(self = None, session = None, *, usernames):
            users_resource = session.resource('/ip/hotspot/user')
            pace = self._provision_reconcile_pace_seconds()
            out = { }
        # WARNING: Decompyle incomplete

        
        def _targeted_um_user_rows(self = None, session = None, *, usernames, local_remote_ids, batch_id, created_at):
            um_base = resolve_usermanager_base(session)
            users_resource = session.resource(um_path(um_base, 'user'))
            pace = self._provision_reconcile_pace_seconds()
            if not local_remote_ids:
                local_remote_ids
        # WARNING: Decompyle incomplete

        _targeted_um_user_has_profile = (lambda session = None, *, username: if not username:
usernameusername_norm = str('').strip()if not profile:
profileprofile_norm = str('').strip()if not user_id:
user_iduser_id_norm = str('').strip()if not username_norm or profile_norm:
False# WARNING: Decompyle incomplete
)()
        
        def reconcile_batch_provisioning(self = None, *, batch_id):
            '''Classify one batch locally without RouterOS reads.

        For failed UserManager batches, require a fresh sync first and compare
        against synced_um_users. This keeps recovery deterministic and avoids
        per-card RouterOS queries during reconcile/resume.
        '''
            bid = int(batch_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _vouchers_by_provision_recovery_state(self = None, *, batch_id, states):
            pass
        # WARNING: Decompyle incomplete

        _voucher_effective_provision_remote_id = (lambda cls = None, voucher = None: if not getattr(voucher, 'remote_id', ''):
getattr(voucher, 'remote_id', '')remote_id = str('').strip()if remote_id:
remote_idrecovery = None._voucher_provision_recovery(getattr(voucher, 'raw_json', None))if not recovery.get('remote_id'):
recovery.get('remote_id')str('').strip())()
        
        def _normalize_um_activation_remote_id(self = None, *, router, remote_id):
            if not remote_id:
                remote_id
            raw = str('').strip()
            if not raw:
                return ''
            if raw.startswith('*'):
                return raw
            if None.isdigit():
                
                try:
                    return f'''*{int(raw):X}'''
                    return raw
                except Exception:
                    return 


        _provision_safe_resume_activate_chunk_size = (lambda : if not os.environ.get('MKCARDS_PROVISION_SAFE_RESUME_ACTIVATE_CHUNK_SIZE', '20'):
os.environ.get('MKCARDS_PROVISION_SAFE_RESUME_ACTIVATE_CHUNK_SIZE', '20')raw = str('20').strip()try:
value = int(raw)max(1, min(500, value))except Exception:
value = 20continue)()
        _provision_safe_resume_chunk_pause_seconds = (lambda : if not os.environ.get('MKCARDS_PROVISION_SAFE_RESUME_CHUNK_PAUSE_MS', '180'):
os.environ.get('MKCARDS_PROVISION_SAFE_RESUME_CHUNK_PAUSE_MS', '180')raw = str('180').strip()try:
value = float(raw)max(0, min(5000, value)) / 1000except Exception:
value = 180continue)()
        _provision_fail_fast_socket_timeout_seconds = (lambda : if not os.environ.get('MKCARDS_PROVISION_FAIL_FAST_SOCKET_TIMEOUT_SEC', '15'):
os.environ.get('MKCARDS_PROVISION_FAIL_FAST_SOCKET_TIMEOUT_SEC', '15')raw = str('15').strip()try:
value = float(raw)max(3, min(60, value))except Exception:
value = 15continue)()
        
        def _activate_usermanager_vouchers_only(self = None, *, router, plan, vouchers, progress, lightweight_single):
            pass
        # WARNING: Decompyle incomplete

        
        def _apply_safe_resume_local_results(self = None, *, batch_id, completed_usernames, failed_usernames, remote_ids):
            '''Trust the just-finished safe-resume commands and update the batch locally.

        This avoids re-comparing against the previous User Manager snapshot immediately
        after add/activate commands. The next manual sync can still refresh remote_ids
        and accounting details, but the current batch result should reflect the command
        outcome we just received.
        '''
            bid = int(batch_id)
            if not failed_usernames:
                failed_usernames
        # WARNING: Decompyle incomplete

        resume_batch_provisioning_safely = (lambda self = None, *, batch_id: pass# WARNING: Decompyle incomplete
)()
        
        def list_vouchers(self = None, *, batch_id, router_id, plan_id, allowed_plan_ids, status_values, search_term, search_field, sort_field, sort_desc, limit, offset, archived_only, include_archived):
            '''إرجاع vouchers (صفحة واحدة) مع فلترة/بحث/ترتيب.'''
            pass
        # WARNING: Decompyle incomplete

        _synced_um_user_expired_expr = (lambda : SyncedUmUserORM.expired.is_(True))()
        
        def count_synced_um_users(self = None, *, router_id, expired_only, include_archived, search_term, search_field):
            '''إرجاع عدد كروت اليوزرمنجر المزامنة (يدعم فلترة/بحث بسيط).'''
            pass
        # WARNING: Decompyle incomplete

        
        def list_synced_um_users(self = None, *, router_id, expired_only, include_archived, search_term, search_field, sort_field, sort_desc, limit, offset):
            '''إرجاع صفحة من كروت اليوزرمنجر المزامنة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def sum_synced_um_users_used_bytes(self = None, *, router_id, expired_only):
            '''إجمالي الاستهلاك (بايت) لكروت اليوزرمنجر المزامنة (مفيد لعرض حجم التحميل بالـ MB).'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _synced_um_session_active_or_expired_filter(self = None, *, router_id, router_uid):
            placeholder_texts = [
                '',
                '0',
                '0.0',
                '0s',
                '0m',
                '0h',
                '0d',
                '0w',
                '00:00',
                '00:00:00',
                'none',
                'null',
                'never',
                '-']
            from_time_text = func.lower(func.trim(func.coalesce(SyncedUmSessionORM.from_time, '')))
            till_time_text = func.lower(func.trim(func.coalesce(SyncedUmSessionORM.till_time, '')))
            uptime_text = func.lower(func.trim(func.coalesce(SyncedUmSessionORM.uptime, '')))
            expired_usernames = select(SyncedUmUserORM.username).where(self._router_scope_filter(SyncedUmUserORM, router_id = router_id, router_uid = router_uid), SyncedUmUserORM.expired.is_(True))
            return or_(func.coalesce(SyncedUmSessionORM.download_bytes, 0) > 0, func.coalesce(SyncedUmSessionORM.upload_bytes, 0) > 0, ~from_time_text.in_(placeholder_texts), ~till_time_text.in_(placeholder_texts), ~uptime_text.in_(placeholder_texts), SyncedUmSessionORM.username.in_(expired_usernames))

        _synced_um_session_epoch_expr = (lambda column: text_expr = func.trim(func.coalesce(column, ''))digits_only = and_(func.length(text_expr).in_([
10,
13]), ~text_expr.op('GLOB')('*[^0-9]*'))numeric_epoch = case((func.length(text_expr) == 13, cast(text_expr, Float) / 1000), else_ = cast(text_expr, Float))epoch_expr = case((digits_only, numeric_epoch), else_ = None)case((epoch_expr > 0, epoch_expr), else_ = None))()
        _synced_um_session_iso_text_expr = (lambda column: text_expr = func.trim(func.coalesce(column, ''))func.replace(text_expr, 'T', ' '))()
        _synced_um_session_sortable_text_expr = (lambda column: text_expr = func.lower(func.trim(func.coalesce(column, '')))iso_expr = func.replace(text_expr, 't', ' ')month_text = func.substr(text_expr, 1, 3)month_num = case((month_text == 'jan', '01'), (month_text == 'feb', '02'), (month_text == 'mar', '03'), (month_text == 'apr', '04'), (month_text == 'may', '05'), (month_text == 'jun', '06'), (month_text == 'jul', '07'), (month_text == 'aug', '08'), (month_text == 'sep', '09'), (month_text == 'oct', '10'), (month_text == 'nov', '11'), (month_text == 'dec', '12'), else_ = None)routeros_text = func.substr(text_expr, 8, 4) + '-' + month_num + '-' + func.substr(text_expr, 5, 2) + func.substr(text_expr, 12)routeros_shape = text_expr.op('GLOB')('[a-z][a-z][a-z]/[0-9][0-9]/[0-9][0-9][0-9][0-9]*')case((routeros_shape & month_num.is_not(None), routeros_text), else_ = iso_expr))()
        
        def _synced_um_session_date_range_filters(self = None, *, date_from, date_to):
            pass
        # WARNING: Decompyle incomplete

        
        def sum_synced_um_sessions_bytes(self = None, *, router_id, search_term, address_prefix, date_from, date_to):
            '''إجمالي بيانات جلسات اليوزرمنجر (download+upload) لعرضها بالـ MB أسفل الجدول.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def synced_um_last_sync_at(self = None, *, router_id):
            '''إرجاع وقت آخر مزامنة (حسب أحدث synced_at في users/sessions).'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _repair_synced_um_accounting_ledger_profiles(self = None, *, router_id):
            repaired = getattr(self, '_um_accounting_profile_repairs', None)
            if not isinstance(repaired, set):
                repaired = set()
                self._um_accounting_profile_repairs = repaired
            if int(router_id) in repaired:
                return None
            log = logging.getLogger('mkcards')
            updates = []
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_synced_um_accounting_groups(self = None, *, router_id, status, search_term, search_field, date_from, date_to):
            '''إرجاع ملخص محاسبي مجمّع من سجل User Manager المحلي (Ledger).

        يدعم:
        - router_id (إجباري)
        - status: all/active/expired
        - search_term + search_field: customer/plan/username
        - date_from / date_to (نطاق first_synced_at)
        '''
            self._repair_synced_um_accounting_ledger_profiles(router_id = router_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_local_snapshot_um_sessions_page(self = None, *, router_id, limit, offset, sort_desc, date_from, date_to, search_term, search_field, address_prefix):
            '''Read one sessions page from the latest local UM snapshot without importing all sessions.'''
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def block_usermanager_session_mac(self = None, *, router_id, mac_address, username, address, nas_port_id, block_reason, network_wide):
            '''Block a session MAC on its current Hotspot server or all servers on the router.'''
            self._require_router_mutation_authorization(feature = 'hotspot.active_sessions.manage')
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def fetch_hotspot_ip_bindings(self = None, *, router_id):
            '''Read MikroTik Hotspot IP bindings and available Hotspot server names.'''
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def add_hotspot_ip_binding(self = None, *, router_id, address, mac_address, server, to_address, binding_type, comment, disabled):
            self._require_router_mutation_authorization(feature = 'hotspot.ip_bindings.manage')
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def set_hotspot_ip_binding_enabled(self = None, *, router_id, remote_id, enabled):
            self._require_router_mutation_authorization(feature = 'hotspot.ip_bindings.manage')
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def update_hotspot_ip_binding(self = None, *, router_id, remote_id, address, mac_address, server, to_address, binding_type, comment):
            self._require_router_mutation_authorization(feature = 'hotspot.ip_bindings.manage')
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def delete_hotspot_ip_binding(self = None, *, router_id, remote_id):
            self._require_router_mutation_authorization(feature = 'hotspot.ip_bindings.manage')
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def complete_um_page_display_details(self = None, *, router_id, items):
            '''Complete missing fields and refresh older verified usage for this display page.'''
            pass
        # WARNING: Decompyle incomplete

        
        def complete_um_page_session_usage(self = None, *, router_id, items):
            '''Complete V6 cumulative usage from user counters and optional sessions.'''
            pass
        # WARNING: Decompyle incomplete

        
        def list_local_snapshot_um_users_page(self = None, *, router_id, expired_only, sort_field, sort_desc, limit, offset):
            '''قراءة صفحة كروت من قاعدة UM المحلية (SQLite snapshot) مباشرة بدون تحويل كامل.'''
            pass
        # WARNING: Decompyle incomplete

        
        def list_current_um_expired_users(self = None, *, router_id):
            '''Return the exact current expired-card source used by Manage Cards.

        IP/Cloud login synchronization can leave the rich ``SyncedUmUserORM``
        rows behind the downloaded User Manager database.  Maintenance must
        therefore page through that same database first and only fall back to
        the persisted rich rows when no downloaded source is available (for
        example, API/domain mode).
        '''
            rid = int(router_id)
            self.ensure_um_api_users_details(router_id = rid)
            page_size = 800
            fresh_rows = []
            fresh_total = None
        # WARNING: Decompyle incomplete

        
        def count_current_um_expired_users(self = None, *, router_id):
            '''Count expired cards from the same fresh source as the tab.'''
            rid = int(router_id)
            self.ensure_um_api_users_details(router_id = rid)
        # WARNING: Decompyle incomplete

        
        def count_synced_um_sessions(self = None, *, router_id, search_term, search_field, address_prefix, date_from, date_to):
            '''إرجاع عدد جلسات اليوزرمنجر المزامنة.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_synced_um_sessions(self = None, *, router_id, search_term, search_field, address_prefix, sort_desc, limit, offset, date_from, date_to):
            '''إرجاع صفحة من جلسات اليوزرمنجر المزامنة.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_synced_um_expired_usernames(self = None, *, router_id):
            '''إرجاع أسماء الكروت المنتهية من المصدر الحالي الظاهر في التبويب.'''
            pass
        # WARNING: Decompyle incomplete

        
        def list_synced_um_expired_delete_id_rows(self = None, *, router_id, router, strategy):
            '''إرجاع (username, remote_id) للكروت المنتهية، مع تحويل IDs الرقمية في ROS6/7 إلى *HEX.'''
            resolved_router = router
        # WARNING: Decompyle incomplete

        
        def _normalize_um_saved_delete_id_rows(self = None, *, router, rows, strategy):
            '''Normalize saved IDs exactly as the expired-card delete path.'''
            pass
        # WARNING: Decompyle incomplete

        
        def list_synced_um_usernames_created_in_range(self = None, *, router_id, start, end):
            '''إرجاع usernames ضمن نطاق تاريخ الإنشاء مع تفضيل cache مفهرس ثم snapshot DB.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _load_um_userprofile_added_by_username(self = None, *, router_id):
            '''Read the authoritative card-addition time from ``userprofile``.

        RouterOS v7 stores the value in ``userprofile.added``.  UM5/v6 keeps
        the equivalent value inside the userprofile message blob, which is
        decoded by ``load_v6_snapshot_created_by_username``.
        '''
            db_path = self._locate_um_sqlite_db(router_id = int(router_id))
        # WARNING: Decompyle incomplete

        
        def require_um_added_date_support(self = None, *, router_id):
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def prepare_synced_um_userprofile_added_dates(self = None, *, router_id):
            '''Backfill synced User Manager rows from their ``userprofile`` relation.'''
            self.require_um_added_date_support(router_id = router_id)
            rid = int(router_id)
            db_path = self._locate_um_sqlite_db(router_id = rid)
            authoritative = self._load_um_userprofile_added_by_username(router_id = rid)
        # WARNING: Decompyle incomplete

        
        def require_usermanager_advanced_access(self = None, *, router_id, require_sync, require_full_access, feature):
            '''Guard Advanced User Manager tools by full RouterOS access and UM sync.

        Local external-card repair only needs the synchronized users table,
        regardless of the connection or synchronization transport.
        The check lives in the controller as well as the view so a direct call
        cannot bypass the feature restrictions.

        Advanced-tab callers retain ``cards.maintenance`` by default;
        narrower admitted workflows must pass their own business feature so a
        nested synchronization guard cannot silently widen the requirement.
        '''
            rid = int(router_id)
            router = self.get_router(rid)
        # WARNING: Decompyle incomplete

        
        def count_synced_um_users_added_in_range(self = None, *, router_id, start, end):
            '''Count current User Manager cards added in the requested range.'''
            if end < start:
                raise ValueError(self.t('err_date_range_invalid'))
            rid = int(router_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_synced_um_usernames_added_in_range(self = None, *, router_id, start, end):
            '''Return every username selected by the exact addition-time range.'''
            if end < start:
                raise ValueError(self.t('err_date_range_invalid'))
            rid = int(router_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def list_synced_um_users_added_in_range(self = None, *, router_id, start, end, limit, offset):
            '''Return one page of cards ordered by ``userprofile.added``.'''
            if end < start:
                raise ValueError(self.t('err_date_range_invalid'))
            rid = int(router_id)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _archive_synced_um_users_after_router_delete(self = None, *, router_id, usernames):
            '''Hide locally the UM cards confirmed deleted or already absent remotely.'''
            rid = int(router_id)
            cleaned = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
            if not cleaned:
                return 0
            archived = 0
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _delete_selected_um_cards_locally_after_router_delete(self = None, *, router_id, usernames):
            '''Physically remove confirmed selected cards from current local data.

        Session rows and the accounting ledger are historical records and are
        deliberately preserved.  Tombstones only shield the paged immutable
        router snapshot until a newer snapshot no longer contains each name.
        '''
            rid = int(router_id)
            cleaned = self._normalize_selected_usernames(usernames)
            if not cleaned:
                return (0, 0, 0)
            deleted_synced = 0
            deleted_vouchers = 0
            deleted_batches = 0
            deleted_batch_ids = set()
            deleted_at = _utcnow_naive()
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _delete_synced_um_sessions_by_usernames(self = None, session = None, *, router_id, usernames):
            rid = int(router_id)
            router_uid = self._resolve_router_uid_in_session(session, router_id = rid)
            if not usernames:
                usernames
        # WARNING: Decompyle incomplete

        
        def _purge_local_um_batch_artifacts_by_usernames(self = None, session = None, *, router_id, usernames):
            '''Delete current UM batch rows while leaving every archive row intact.'''
            rid = int(router_id)
            cleaned = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
            if not cleaned:
                return (0, 0, set())
            voucher_ids = list
            affected_batch_ids = set()
            chunk_size = 800
        # WARNING: Decompyle incomplete

        delete_synced_um_usernames_from_router = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()()
        
        def _update_synced_um_card_after_single_action(self = None, *, router_id, username, archived, remote_id, password, profile, customer):
            '''تحديث لقطة الصف فوراً بعد أمر مفرد ناجح إلى أن تأتي المزامنة التالية.'''
            rid = int(router_id)
            if not username:
                username
            uname = str('').strip()
            if not uname:
                return None
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        delete_synced_um_card_by_id = (lambda self = None, *, router_id: self._require_router_mutation_authorization(feature = 'cards.delete')self.require_um_card_mutation_sync(router_id = int(router_id), feature = 'cards.delete')if not username:
usernameuname = str('').strip()if not remote_id:
remote_idsaved_id = str('').strip()if not uname or saved_id:
raise ValueError(self.t('um_card_remote_id_required'))synced_row = self.lookup_synced_um_users_by_username(router_id = int(router_id), usernames = [
uname]).get(uname)if not getattr(synced_row, 'remote_id', ''):
getattr(synced_row, 'remote_id', '')current_saved_id = str('').strip()# WARNING: Decompyle incomplete
)()
        _single_um_hex_remote_id = (lambda remote_id = None: if not remote_id:
remote_idraw = str('').strip()if not raw:
''if raw.startswith('*'):
try:
f'''*{int(raw[1:], 16):X}'''if raw.isdigit():
try:
f'''*{int(raw):X}'''''except Exception:
''except Exception:
'')()
        
        def _delete_single_um_card_direct_by_hex_id(self = None, *, router, remote_id):
            '''إرسال remove للـ ID فقط، بلا username fallback أو تحميل مستخدمي UM.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _upsert_synced_um_card_after_single_add(self = None, *, router_id, username, password, remote_id, plan, disabled):
            '''إظهار الكرت المضاف فوراً في لقطة الجدول، قبل المزامنة التالية.'''
            rid = int(router_id)
            if not username:
                username
            uname = str('').strip()
            if not remote_id:
                remote_id
            saved_id = str('').strip()
            now = _utcnow_naive()
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _provision_single_um_card_with_batch_strategy(self = None, *, router, plan, username, password, mirror_to_snapshot, create_only):
            '''Provision one card through the same strategy pipeline used by batches.'''
            pass
        # WARNING: Decompyle incomplete

        create_single_usermanager_card = (lambda self = None, *, router_id: rid = int(router_id)self.require_um_card_mutation_sync(router_id = rid, feature = 'cards.add')self._create_single_usermanager_card_with_existing_strategy(router_id = rid, plan_id = plan_id, username = username, password = password))()()
        
        def _create_single_usermanager_card_with_existing_strategy(self = None, *, router_id, plan_id, username, password, mirror_to_snapshot, create_only):
            '''Validate and create one User Manager card through the batch strategy.'''
            rid = int(router_id)
            pid = int(plan_id)
            if not username:
                username
            uname = str('').strip()
            if not uname:
                raise ValueError(self.t('um_single_card_number_required'))
            router = self.get_router(rid)
            plan = self.get_plan(pid)
        # WARNING: Decompyle incomplete

        create_single_usermanager_service_card = (lambda self = None, *, router_id: rid = int(router_id)self._require_router_mutation_authorization(feature = 'cards.add')snapshot_was_complete = self.has_synced_um_users_for_add(router_id = rid)self._create_single_usermanager_card_with_existing_strategy(router_id = rid, plan_id = plan_id, username = username, password = password, mirror_to_snapshot = bool(snapshot_was_complete), create_only = True))()()
        renew_synced_um_card_by_id = (lambda self = None, *, router_id: rid = int(router_id)self.require_um_card_mutation_sync(router_id = rid, feature = 'cards.renew')pid = int(plan_id)if not username:
usernameuname = str('').strip()if not remote_id:
remote_idsaved_id = str('').strip()if not uname or saved_id:
raise ValueError(self.t('um_card_remote_id_required'))synced_row = self.lookup_synced_um_users_by_username(router_id = rid, usernames = [
uname]).get(uname)if not getattr(synced_row, 'remote_id', ''):
getattr(synced_row, 'remote_id', '')current_saved_id = str('').strip()# WARNING: Decompyle incomplete
)()
        
        def migrate_expired_um_to_financial_accounting_local(self = None, *, router_id, progress):
            '''Copy the existing local expired-card snapshot into accounting.

        This operation is deliberately local-only: it neither opens a RouterOS
        session nor downloads a new User Manager snapshot. Session aggregates
        are attached to the permanent ledger row while the detailed local
        session rows remain preserved for accounting reports.
        '''
            rid = int(router_id)
            migration_dt = _utcnow_naive()
            marker_key = 'mkc_expired_financial_migration'
            chunk_size = 600
            expired_candidates = self.list_current_um_expired_users(router_id = rid)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def expired_um_financial_migration_status(self = None, *, router_id):
            '''Verify the local accounting migration without contacting the router.'''
            rid = int(router_id)
            marker_key = 'mkc_expired_financial_migration'
            expired_rows = self.list_current_um_expired_users(router_id = rid)
            target_sync_by_username = { }
            for row in expired_rows:
                if not getattr(row, 'username', ''):
                    getattr(row, 'username', '')
                username = str('').strip()
                if not username:
                    continue
                source_synced_at = getattr(row, 'synced_at', None)
                previous = target_sync_by_username.get(username)
                if not username not in target_sync_by_username:
                    if not isinstance(source_synced_at, datetime):
                        continue
                    if not isinstance(previous, datetime) and source_synced_at > previous:
                        continue
                target_sync_by_username[username] = source_synced_at if isinstance(source_synced_at, datetime) else None
            target_usernames = sorted(target_sync_by_username)
            if not target_usernames:
                return {
                    'ready': True,
                    'cards_total': 0,
                    'cards_ready': 0,
                    'missing_cards': 0,
                    'sessions_ready': True,
                    'sessions_saved': 0,
                    'sessions_expected': 0 }
            uow = None(db = self.db)
        # WARNING: Decompyle incomplete

        
        def require_expired_um_financial_migration(self = None, *, router_id):
            '''Block deletion until the local financial migration is complete.'''
            status = self.expired_um_financial_migration_status(router_id = int(router_id))
            if bool(status.get('ready')):
                return None
            if not status.get('missing_cards'):
                status.get('missing_cards')
            if not status.get('sessions_saved'):
                status.get('sessions_saved')
            if not status.get('sessions_expected'):
                status.get('sessions_expected')
            raise ValueError(self.t('expired_accounting_migration_required').format(missing_cards = int(0), sessions_saved = int(0), sessions_expected = int(0)))

        delete_synced_um_expired_cards_from_router = (lambda self = None, *, router_id: self._require_router_mutation_authorization(feature = 'cards.delete_expired')rid = int(router_id)self.require_um_card_mutation_sync(router_id = rid, feature = 'cards.delete_expired')router = self.get_router(rid)# WARNING: Decompyle incomplete
)()()
        
        def _cleanup_synced_um_expired_after_router_delete(self = None, *, router_id, usernames, delete_with_sales):
            '''Archive confirmed router deletions while preserving historical data.'''
            rid = int(router_id)
            purged_sales = 0
            preserved_session_rows = 0
            archived_synced_users = 0
            deleted_local_vouchers = 0
            deleted_local_batches = 0
            deleted_batch_ids = set()
            preserved_archive_users = 0
            cleaned = dict.fromkeys((lambda .0: pass# WARNING: Decompyle incomplete
)(usernames()))
        # WARNING: Decompyle incomplete

        
        def _run_routeros_oneshot_script(self = None, session = None, *, name_prefix, source, expect_disconnect, ignore_error_tokens):
            pass
        # WARNING: Decompyle incomplete

        _router_reboot_target_context = (lambda router = None: if not router.router_uid:
router.router_uiduid = str('').strip().casefold()if uid:
(router.id, 'uid', uid)(None.id, 'endpoint', router.host, router.port, router.username))()
        reboot_router = (lambda self = None, router_id = None, *, expected_session, expected_target: pass# WARNING: Decompyle incomplete
)()
        
        def _run_routeros_reboot_oneshot_script(self = None, session = None, *, name_prefix):
            '''تشغيل reboot عبر سكربت مؤقت ينظف نفسه بعد إقلاع الراوتر.'''
            scripts = session.resource('/system/script')
            token = secrets.token_hex(4)
            script_name = f'''{name_prefix}_{int(time.time() * 1000)}_{token}'''
            cleanup_name = f'''{name_prefix}_cleanup_{int(time.time() * 1000)}_{token}'''
            cleanup_event = f''':do {{ /system script remove [find where name="{script_name}"]; }} on-error={{}}; :do {{ /system scheduler remove [find where name="{cleanup_name}"]; }} on-error={{}};'''
            cleanup_event_escaped = cleanup_event.replace('\\', '\\\\').replace('"', '\\"')
            source = '\n'.join([
                f''':do {{ /system scheduler remove [find where name="{cleanup_name}"]; }} on-error={{}};''',
                f'''/system scheduler add name="{cleanup_name}" start-time=startup interval=0 on-event="{cleanup_event_escaped}"''',
                '/system reboot'])
            script_id = None
            run_started = False
            
            try:
                add_res = scripts.add(name = script_name, source = ':put "mkcards temporary script pending";')
                script_id = extract_routeros_add_result_id(add_res)
                wrapped_source = build_routeros_status_wrapped_source(script_id = script_id, source = source)
                scripts.call('set', {
                    '.id': script_id,
                    'source': wrapped_source })
                run_started = True
                run_routeros_script_with_scheduler_fallback(session, scripts, script_id = script_id)
                suppress(Exception)
                if str(script_name).startswith(f'''{name_prefix}_'''):
                    if script_id:
                        scripts.remove(numbers = str(script_id))
                    else:
                        scripts.remove(numbers = script_name)
                None(None, None)
                return True
                with None:
                    if not None:
                        pass
                return True
            except Exception:
                exc = None
                if not exc:
                    exc
                message = str('').strip().lower()
                if 'interrupted' in message:
                    'interrupted' in message
                expected_reboot_interruption = '/system/script/run' in message
                if run_started:
                    if is_routeros_connection_error(exc) or expected_reboot_interruption:
                        
                        try:
                            exc = None
                            del exc
                            suppress(Exception)
                            if str(script_name).startswith(f'''{name_prefix}_'''):
                                if script_id:
                                    scripts.remove(numbers = str(script_id))
                                else:
                                    scripts.remove(numbers = script_name)
                            None(None, None)
                            return False
                            with None:
                                if not None:
                                    pass
                            return False
                            raise 
                            exc = None
                            del exc
                            
                            try:
                                pass
                            except:
                                suppress(Exception)
                                if str(script_name).startswith(f'''{name_prefix}_'''):
                                    pass
                                None(None, None)
                                with None:
                                    if not None if script_id else None:
                                        pass




        
        def _run_expired_um_hotspot_script(self = None, *, router, total, progress, enabled, socket_timeout):
            pass
        # WARNING: Decompyle incomplete

        
        def expired_um_db_rebuild_watchdog_seconds(self = None):
            '''مدة انتظار خطوة rebuild قبل تشغيل إجراء أمان لتفعيل الهوتسبوت.'''
            raw = str(os.environ.get('MKCARDS_EXPIRED_UM_DB_REBUILD_WATCHDOG_SEC', '600')).strip()
            
            try:
                value = float(raw)
                return max(60, value)
            except Exception:
                value = 600
                continue


        
        def enable_expired_um_hotspot_safety(self = None, *, router_id):
            '''تفعيل الهوتسبوت كإجراء أمان عند فشل إحدى خطوات صيانة User Manager.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _delete_expired_um_cards_by_condition_script(self = None, *, router, total, progress):
            '''Delete expired domain-mode users entirely inside RouterOS.

        ROS6 exposes ``actual-profile`` and ``uptime-used`` on the user table.
        ROS7 documents those totals only through ``monitor``; its supported
        persistent expiry state is ``user-profile.state=used``. For ROS7 we
        therefore delete a user only when at least one profile is ``used`` and
        no profile remains in another state (``running``/``running active``).
        '''
            pass
        # WARNING: Decompyle incomplete

        
        def _delete_expired_um_cards_by_saved_ids(self = None, *, router, usernames, id_rows, total, progress, api_batch_size):
            pass
        # WARNING: Decompyle incomplete

        
        def _run_expired_um_post_delete_maintenance_script(self = None, *, router, total, progress):
            pass
        # WARNING: Decompyle incomplete

        
        def _run_expired_um_reboot_script(self = None, *, router, total, progress):
            pass
        # WARNING: Decompyle incomplete

        
        def _wait_for_expired_um_database_ready(self = None, *, router, resource_path, query, count_only, timeout_message_key, timeout_seconds, initial_wait_seconds):
            '''Wait for UM database access after a rebuild without repeating rebuild.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _expired_um_db_rebuild_lock(self = None, *, router_id):
            rid = int(router_id)
            self._expired_um_db_rebuild_locks_guard
            lock = self._expired_um_db_rebuild_locks.get(rid)
        # WARNING: Decompyle incomplete

        _decode_json_list = (lambda raw = None: pass# WARNING: Decompyle incomplete
)()
        run_expired_um_maintenance_step = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        run_selected_um_deep_maintenance_step = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        _select_expired_um_external_backup_mount = (lambda rows = None: if isinstance(rows, dict):
candidates = [
rows]# WARNING: Decompyle incomplete
)()
        _read_expired_um_external_disk_free_bytes = (lambda session = None, *, mount: if not mount:
mounttarget = str('').strip().strip('/').lower()if not target:
None# WARNING: Decompyle incomplete
)()
        
        def _check_expired_um_storage_headroom(self = None, *, router_id, prefer_external_backup_disk):
            router = self.get_router(int(router_id))
        # WARNING: Decompyle incomplete

        
        def check_expired_um_backup_storage_headroom(self = None, *, router_id):
            '''فحص مساحة وجهة النسخة، مع تفضيل القرص الخارجي المركّب.'''
            return self._check_expired_um_storage_headroom(router_id = router_id, prefer_external_backup_disk = True)

        
        def check_expired_um_rebuild_storage_headroom(self = None, *, router_id):
            '''فحص مساحة قرص قاعدة User Manager نفسها قبل إعادة البناء.'''
            return self._check_expired_um_storage_headroom(router_id = router_id, prefer_external_backup_disk = False)

        
        def _fetch_um_profile_usernames(self = None, session = None, *, profile_name):
            '''إرجاع usernames التي لديها profile معيّن من User Manager.'''
            pass
        # WARNING: Decompyle incomplete

        
        def register_um_activation_task(self = None, *, router_id, plan_id, batch_id, scheduler_names, script_names):
            '''تسجيل مهمة تفعيل مؤجلة لدفعة User Manager.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _start_um_activation_task_monitor(self = None, *, router_id, batch_id):
            '''مراقبة خفيفة لمهمة التفعيل المؤجل وتحديث حالات الكروت عند اكتمالها.'''
            pass
        # WARNING: Decompyle incomplete

        
        def list_um_activation_tasks(self = None, *, limit, router_id):
            '''قراءة سجل تتبع مهام التفعيل (من القاعدة المحلية).'''
            if not limit:
                limit
            safe_limit = max(1, min(400, int(120)))
        # WARNING: Decompyle incomplete

        
        def sync_um_activation_tasks(self = None, *, limit, router_id):
            '''تحديث حالة تتبع التفعيل من المايكروتك ثم إرجاع الصفوف المحدثة.'''
            pass
        # WARNING: Decompyle incomplete

        _normalize_router_uid = (lambda value = None: pass# WARNING: Decompyle incomplete
)()
        _normalize_router_match_text = (lambda value = None: if not value:
valuestr('').strip().lower())()
        _is_custom_router_name = (lambda cls = None, name = None, host = classmethod: name_text = cls._normalize_router_match_text(name)host_text = cls._normalize_router_match_text(host)if bool(name_text):
bool(name_text)name_text != host_text)()
        
        def _find_legacy_router_candidates_in_session(self = None, session = None, *, host, port, password, name, radius_host, radius_secret, exclude_ids):
            '''العثور على سجلات قديمة بلا serial لنفس الراوتر كجسر ترحيل فقط.'''
            host_key = self._normalize_router_match_text(host)
            if not port:
                port
            port_key = int(0)
            if not password:
                password
            password_key = str('')
            name_key = self._normalize_router_match_text(name)
            radius_host_key = self._normalize_router_match_text(radius_host)
            if not radius_secret:
                radius_secret
            radius_secret_key = str('').strip()
            if not exclude_ids:
                exclude_ids
        # WARNING: Decompyle incomplete

        
        def _merge_router_duplicates_in_session(self = None, session = None, *, primary_id, duplicate_ids):
            pass
        # WARNING: Decompyle incomplete

        
        def _finalize_router_merge(self = None, primary_id = None, duplicate_ids = None):
            if not duplicate_ids:
                return None
            for rid in duplicate_ids:
                self._router_overview_cache.pop(rid, None)
                self._router_overview_error.pop(rid, None)
            self._ui_batches_cache.clear()
            self._ui_batches_cache_order.clear()
            if self.state.selected_router_id in duplicate_ids:
                self.state.selected_router_id = int(primary_id)
            self._batches_page_cache.clear()
            self._batches_page_loading.clear()
            self._batches_page_loading_started.clear()
            self._batches_page_cache_order.clear()
            self._um_sessions_bytes_cache.clear()
            self._um_sessions_bytes_loading.clear()
            self._um_sessions_bytes_cache_order.clear()
            self._ui_routers_cache = None

        _unique_router_name_in_session = (lambda session = None, *, base_name: pass# WARNING: Decompyle incomplete
)()
        
        def _router_has_usermanager_state_in_session(self = None, session = None, *, router_id):
            rid = int(router_id)
            router_uid = self._resolve_router_uid_in_session(session, router_id = rid)
            plan_scope = self._router_scope_filter(PlanORM, router_id = rid, router_uid = router_uid)
            batch_scope = self._router_scope_filter(BatchORM, router_id = rid, router_uid = router_uid)
            compact_scope = self._router_scope_filter(SyncedUmAddUsernameORM, router_id = rid, router_uid = router_uid)
            synced_scope = self._router_scope_filter(SyncedUmUserORM, router_id = rid, router_uid = router_uid)
            ledger_scope = self._router_scope_filter(UmCardLedgerORM, router_id = rid, router_uid = router_uid)
            task_scope = self._router_scope_filter(UmActivationTaskORM, router_id = rid, router_uid = router_uid)
            checks = (select(exists().where(plan_scope, PlanORM.auth_mode == AuthMode.RADIUS_USERMANAGER.value)), select(exists().where(batch_scope, BatchORM.plan_id == PlanORM.id, PlanORM.auth_mode == AuthMode.RADIUS_USERMANAGER.value)), select(exists().where(compact_scope)), select(exists().where(synced_scope)), select(exists().where(ledger_scope)), select(exists().where(task_scope)))
            for stmt in checks:
                if bool(session.execute(stmt).scalar()):
                    checks
                    return True
            continue
            return False
            except Exception:
                continue

        
        def _resolve_ledger_router_uid_in_session(self = None, session = None, *, router_id):
            uid = session.execute(select(RouterORM.router_uid).where(RouterORM.id == int(router_id))).scalar_one_or_none()
            normalized = self._normalize_router_uid_for_storage(uid)
            if normalized:
                return normalized
            sample = None.execute(select(UmCardLedgerORM.router_uid).where(UmCardLedgerORM.router_id == int(router_id), UmCardLedgerORM.router_uid.is_not(None)).limit(1)).scalar_one_or_none()
            return self._normalize_router_uid_for_storage(sample)

        
        def _resolve_router_uid_in_session(self = None, session = None, *, router_id):
            pass
        # WARNING: Decompyle incomplete

        _entity_matches_router_scope = (lambda cls = None, *, entity_router_id: pass# WARNING: Decompyle incomplete
)()
        
        def _router_scope_filter(self = None, model = None, *, router_id, router_uid):
            pass
        # WARNING: Decompyle incomplete

        
        def _propagate_router_uid_to_scoped_rows_in_session(self = None, session = None, *, router_id, router_uid):
            normalized = self._normalize_router_uid_for_storage(router_uid)
            if not normalized:
                return 0
            rid = int(router_id)
            updated_rows = 0
            for model in (PlanORM, BatchORM, SyncedHotspotUserORM, SyncedHotspotMetaORM, SyncedUmAddUsernameORM, PendingUmApiSnapshotORM, SyncedUmUserORM, SyncedUmSessionORM, SyncedUmMetaORM, UmCardLedgerORM, UmActivationTaskORM):
                if not hasattr(model, 'router_uid'):
                    continue
                result = session.execute(update(model).where(model.router_id == rid).where(or_(model.router_uid.is_(None), func.trim(model.router_uid) == '', func.lower(func.trim(model.router_uid)) != normalized)).values(router_uid = normalized))
                if not result.rowcount:
                    result.rowcount
                updated_rows += int(0)
            return updated_rows

        
        def _schedule_router_uid_backfill(self = None, *, router_id, router_uid, delay_s):
            pass
        # WARNING: Decompyle incomplete

        
        def _ensure_router_uid(self = None, *, router_id, router_uid):
            normalized = self._normalize_router_uid_for_storage(router_uid)
            if not normalized:
                return router_id
            primary_id = None(router_id)
            merged_ids = []
            rebound_rows = 0
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def add_router(self = None, router = None):
            '''إضافة راوتر أو تحديث الموجود مع دعم router_uid.'''
            started_at = time.monotonic()
            updated_existing = False
            merged_ids = []
            rebound_rows = 0
            needs_router_uid_backfill = False
            created_new_router = False
            normalized_uid = self._normalize_router_uid_for_storage(router.router_uid)
            if not router.router_uid:
                router.router_uid
            if normalized_uid != None:
                router = replace(router, router_uid = normalized_uid)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _save_router_connection_profile(self = None, *, router_id, router):
            '''حفظ الطريقة التي نجح بها الاتصال تحت هوية الراوتر المكتشفة.'''
            if not getattr(router, 'connection_mode', 'direct'):
                getattr(router, 'connection_mode', 'direct')
            profile = RouterConnectionProfile(id = None, router_id = int(router_id), method = str('direct'), host = router.host, port = int(router.port), username = router.username, password = router.password, radius_host = router.radius_host, radius_secret = router.radius_secret, tls_enabled = bool(router.tls_enabled), unreadable_credentials = router.unreadable_credentials)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _router_has_usermanager_state(self = None, *, router_id):
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _register_router_version_observation(self = None, *, router_id, version):
            rid = int(router_id)
            if not version:
                version
            if not str('').strip():
                str('').strip()
            version_text = None
            version_info = parse_routeros_version(version_text)
            current_major = version_info.major
            previous_version = None
            previous_major = None
            upgraded_to_v7 = False
            needs_v7_reconcile = False
            now = _utcnow_naive()
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _mark_router_v7_reconciled(self = None, *, router_id):
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _resolve_login_router_state(self = None, *, router, overview, save_router):
            pass
        # WARNING: Decompyle incomplete

        
        async def _run_post_login_hotspot_sync(self = None, *, router, router_id, notice, manage_navigation_lock):
            pass
        # WARNING: Decompyle incomplete

        
        def _schedule_post_login_um_sync(self = None, *, router, router_id, overview, force_v7_reconcile):
            pass
        # WARNING: Decompyle incomplete

        
        def delete_router(self = None, router_id = None):
            '''حذف راوتر من قاعدة البيانات وتحديث الحالة.'''
            preserved_ledger_rows = 0
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def add_plan(self = None, plan = None):
            '''إضافة باقة جديدة.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def update_plan(self = None, plan = None):
            '''تحديث بيانات باقة موجودة.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def delete_plan(self = None, plan_id = None):
            '''حذف باقة من قاعدة البيانات وتحديث الحالة.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _um_plan_sync_flags(self = None):
            '''إعدادات تسريع مزامنة الباقة مع User Manager.'''
            sync_optional_profile_fields = self._coerce_flag(os.environ.get('MKCARDS_UM_PLAN_SYNC_OPTIONAL_PROFILE_FIELDS'), True)
            sync_profile_customer_field = self._coerce_flag(os.environ.get('MKCARDS_UM_PLAN_SYNC_PROFILE_CUSTOMER_SET'), False)
            return (sync_optional_profile_fields, sync_profile_customer_field)

        _plan_remote_float_key = (lambda value = None: pass# WARNING: Decompyle incomplete
)()
        _um_plan_remote_signature = (lambda cls = None, plan = None, *, sync_optional_profile_fields, sync_profile_customer_field: pass# WARNING: Decompyle incomplete
)()
        _ros_is_missing_error = (lambda exc = None: pass# WARNING: Decompyle incomplete
)()
        _ros_is_socket_error = (lambda exc = None: pass# WARNING: Decompyle incomplete
)()
        _ros_has_socket_error = (lambda cls = None, exc = None: seen = set()current = exc# WARNING: Decompyle incomplete
)()
        
        def _connect_router_session_with_retry(self = None, *, router, socket_timeout, context):
            options = RouterOsOptions(socket_timeout = socket_timeout)
            session = RouterOsApiSession(router = router, options = options)
            log = logging.getLogger('mkcards')
            for attempt in range(2):
                
                return range(2), session.connect()
            raise RuntimeError('router_session_connect_failed')
            except Exception:
                session.disconnect()
                if attempt == 0 and self._ros_has_socket_error(exc):
                    log.info('%s: socket connect retry once host=%s port=%s error=%s', context, router.host, router.port, exc)
                    None = None
                    del exc
                    continue
                raise 
                exc = None
                del exc

        _ros_call_add = (lambda resource = None, payloads = None: last_exc = None# WARNING: Decompyle incomplete
)()
        _ros_call_set = (lambda resource = None, rid = None, payloads = staticmethod: if not payloads:
Nonelast_exc = None# WARNING: Decompyle incomplete
)()
        _ros_call_remove = (lambda resource = None, *, rid: attempts = []if rid:
attempts.extend([
((), {
'id': rid }),
((), {
'numbers': rid }),
((rid,), { })])if name:
attempts.extend([
((), {
'numbers': name }),
((), {
'name': name }),
((name,), { })])last_exc = None# WARNING: Decompyle incomplete
)()
        _um_write_base_candidates = (lambda session = None, um_base = None: bases = []try:
version_info = detect_routeros_version(session)if not um_base:
um_basecandidate_pool = [
str('').strip()]if version_info:
version_infoif bool(version_info.is_v7):
candidate_pool.extend(UM_BASE_CANDIDATES)for base in candidate_pool:
if base or base in bases:
continuebases.append(base)basesexcept Exception:
version_info = Nonecontinue)()
        _normalize_um_payloads = (lambda payloads = None: normalized = []# WARNING: Decompyle incomplete
)()
        _ros_call_um_add = (lambda cls = None, session = None, *, um_base, suffix: payloads_norm = cls._normalize_um_payloads(payloads)log = logging.getLogger('mkcards')last_exc = None# WARNING: Decompyle incomplete
)()
        _ros_call_um_set = (lambda cls = None, session = None, *, um_base, suffix: payloads_norm = cls._normalize_um_payloads(payloads)log = logging.getLogger('mkcards')last_exc = None# WARNING: Decompyle incomplete
)()
        _ros_call_um_remove = (lambda cls = None, session = None, *, um_base, suffix: log = logging.getLogger('mkcards')last_exc = None# WARNING: Decompyle incomplete
)()
        
        def _resolve_router_for_um_plan_change(self = None, router_id = None):
            self._require_router_mutation_authorization(feature = 'plans.manage')
        # WARNING: Decompyle incomplete

        
        def _resolve_preferred_um_base(self = None, session = None, *, customer_name, profile_name):
            '''اختيار مسار User Manager الأكثر تطابقاً مع بيانات الراوتر الحالية.

        لماذا:
        - بعض بيئات RouterOS تدعم المسارين `/tool/user-manager` و`/user-manager`.
        - الاعتماد على أول مسار متاح فقط قد يختار مساراً "فارغاً" أو غير المسار المستخدم فعلياً.
        '''
            pass
        # WARNING: Decompyle incomplete

        
        def _find_um_profile_row(self = None, session = None, *, um_base, profile_name, customer):
            pass
        # WARNING: Decompyle incomplete

        
        def _find_um_customer_row(self = None, session = None, *, um_base, customer_name):
            pass
        # WARNING: Decompyle incomplete

        _um_customer_resource_supported = (lambda session = None, *, um_base: (_rows, ok) = _try_get_rows(session, um_path(um_base, 'customer'), query = None)bool(ok))()
        
        def _um_customer_not_found_message(self = None, customer_name = None):
            template = self.t('err_um_customer_not_found')
            
            try:
                return template.format(customer = customer_name)
            except Exception:
                return 


        
        def _um_profile_customer_mismatch_message(self = None, *, profile_name, customer_name):
            template = self.t('err_um_profile_customer_mismatch')
            
            try:
                return template.format(profile = profile_name, customer = customer_name)
            except Exception:
                return 


        
        def _ensure_um_customer_exists(self = None, session = None, *, um_base, customer_name, is_v7_router):
            customer_row = self._find_um_customer_row(session, um_base = um_base, customer_name = customer_name)
        # WARNING: Decompyle incomplete

        
        def _validate_um_plan_customer(self = None, *, router, plan):
            if not plan.usermanager_customer:
                plan.usermanager_customer
            customer_name = str('').strip()
            if not plan.usermanager_profile:
                plan.usermanager_profile
            profile_name = str('').strip()
            if not customer_name:
                raise ValueError(self.t('err_um_customer_required'))
            socket_timeout_s = self._coerce_positive_float(os.environ.get('MKCARDS_UM_PLAN_SYNC_SOCKET_TIMEOUT_SEC'), 45)
            session = self._connect_router_session_with_retry(router = router, socket_timeout = socket_timeout_s, context = 'um_plan_customer_validate')
            
            try:
                um_base = self._resolve_preferred_um_base(session, customer_name = customer_name, profile_name = profile_name)
                self._ensure_um_customer_exists(session, um_base = um_base, customer_name = customer_name, is_v7_router = is_root_usermanager_base(um_base))
                self._validate_um_profile_customer_owner(session, um_base = um_base, profile_name = profile_name, customer_name = customer_name, is_v7_router = is_root_usermanager_base(um_base))
                session.disconnect()
                return None
            except:
                session.disconnect()


        
        def _validate_existing_um_plan_profile_only(self = None, *, router, plan):
            '''Validate an existing UM profile without creating or mutating RouterOS objects.

        Returns True when the probed root UM tree supports the no-mutation path.
        Returns False for the legacy tree so callers keep its sync behavior.
        '''
            if not plan.usermanager_customer:
                plan.usermanager_customer
            customer_name = str('').strip()
            if not plan.usermanager_profile:
                plan.usermanager_profile
            profile_name = str('').strip()
            if not customer_name:
                raise ValueError(self.t('err_um_customer_required'))
            if not profile_name:
                raise ValueError(self.t('err_um_profile_required'))
            socket_timeout_s = self._coerce_positive_float(os.environ.get('MKCARDS_UM_PLAN_SYNC_SOCKET_TIMEOUT_SEC'), 45)
            session = self._connect_router_session_with_retry(router = router, socket_timeout = socket_timeout_s, context = 'um_plan_add_validate_only')
        # WARNING: Decompyle incomplete

        
        def _router_is_v7_for_um_plan_change(self = None, *, router):
            socket_timeout_s = self._coerce_positive_float(os.environ.get('MKCARDS_UM_PLAN_SYNC_SOCKET_TIMEOUT_SEC'), 45)
            session = self._connect_router_session_with_retry(router = router, socket_timeout = socket_timeout_s, context = 'um_plan_version_check')
            
            try:
                session.disconnect()
                return is_root_usermanager_base(resolve_usermanager_base(session))
            except:
                session.disconnect()


        
        def _validate_um_profile_customer_owner(self = None, session = None, *, um_base, profile_name, customer_name, is_v7_router):
            '''Ensure an existing User Manager profile belongs to the requested customer/owner.'''
            if not profile_name:
                profile_name
            profile_name_s = str('').strip()
            if not customer_name:
                customer_name
            customer_name_s = str('').strip()
            if not profile_name_s or customer_name_s:
                return None
            strict_row = self._find_um_profile_row(session, um_base = um_base, profile_name = profile_name_s, customer = customer_name_s)
        # WARNING: Decompyle incomplete

        _um_customer_refs = (lambda customer_name = None, customer_row = None: pass# WARNING: Decompyle incomplete
)()
        
        def _sync_plan_with_usermanager(self = None, *, router, plan, previous_plan, progress):
            pass
        # WARNING: Decompyle incomplete

        
        def _delete_plan_from_usermanager(self = None, *, router, plan):
            pass
        # WARNING: Decompyle incomplete

        
        def _resolve_router_for_hotspot_plan_change(self = None, router_id = None, *, feature):
            self._require_router_mutation_authorization(feature = feature)
            if not router_id:
                router_id
                if not getattr(self.state, 'selected_router_id', 0):
                    getattr(self.state, 'selected_router_id', 0)
            rid = int(0)
            if rid <= 0:
                raise ValueError(self.t('err_select_router_first'))
            router = self.get_router(rid)
        # WARNING: Decompyle incomplete

        add_plan_with_um_sync = (lambda self = None, plan = None, *, router_id, progress: if plan.auth_mode == AuthMode.HOTSPOT_LOCAL:
if not plan.router_id:
plan.router_idrouter = self._resolve_router_for_hotspot_plan_change(router_id, feature = 'plans.add')sync_hotspot_plan_profile(router = router, plan = plan, previous_plan = None)if plan.auth_mode == AuthMode.RADIUS_USERMANAGER:
if not plan.router_id:
plan.router_idrouter = self._resolve_router_for_um_plan_change(router_id)allow_v7_remote_create = self._coerce_flag(os.environ.get('MKCARDS_UM_PLAN_ADD_CREATE_REMOTE_V7'), True)if allow_v7_remote_create and self._validate_existing_um_plan_profile_only(router = router, plan = plan):
if not plan.usermanager_profile:
plan.usermanager_profilelogging.getLogger('mkcards').info('um_plan_add: skipped remote create/update on v7 profile=%s router=%s', str('').strip(), getattr(router, 'host', ''))else:
self._sync_plan_with_usermanager(router = router, plan = plan, previous_plan = None, progress = progress)if plan.auth_mode == AuthMode.RADIUS_EXTERNAL:
self._require_business_feature_authorization('plans.manage')self.add_plan(plan))()
        update_plan_with_um_sync = (lambda self = None, plan = None, *, router_id, progress: pass# WARNING: Decompyle incomplete
)()
        delete_plan_with_um_sync = (lambda self = None, plan_id = None, *, router_id, current = None: current = self.get_plan(int(plan_id))# WARNING: Decompyle incomplete
)()
        _unique_plan_name = (lambda base = None, existing_names_lower = None, *, customer, base_clean = None: if not base:
baseif not ''.strip():
''.strip()base_clean = 'Plan'candidate = base_cleanif candidate.lower() in existing_names_lower:
if customer:
candidate = f'''{base_clean} [{customer}]'''else:
candidate = f'''{base_clean} [UM]'''unique = candidateidx = 2if unique.lower() in existing_names_lower:
unique = f'''{candidate} ({idx})'''idx += 1if unique.lower() in existing_names_lower:
continueunique)()
        _seconds_to_hours = (lambda seconds = None: pass# WARNING: Decompyle incomplete
)()
        _seconds_to_validity = (lambda seconds = None: pass# WARNING: Decompyle incomplete
)()
        _bytes_to_download = (lambda bytes_value = None: pass# WARNING: Decompyle incomplete
)()
        
        def import_hotspot_plans(self = None, *, router):
            '''استيراد بروفايلات Hotspot وحفظها كباقات محلية مستقلة عن User Manager.

        سياسة الحفظ مطابقة لفكرة اليوزرمنجر:
        - الراوتر هو مصدر الحقيقة لبروفايلات Hotspot المرتبطة به.
        - إذا كانت الباقة موجودة حسب `hotspot_user_profile` نحدث ربطها المحلي.
        - إذا لم تكن موجودة ننشئ باقة جديدة بـ auth_mode=HOTSPOT_LOCAL.
        - أي باقة Hotspot محلية مرتبطة بهذا الراوتر ولا توجد ضمن بروفايلات الراوتر تُحذف محليًا.
        '''
            profiles = fetch_hotspot_plan_profiles(router = router)
            logging.getLogger('mkcards').info('hotspot_plans_import: router_id=%s host=%s fetched_profiles=%s', getattr(router, 'id', None), getattr(router, 'host', ''), len(profiles))
            created = 0
            updated = 0
            skipped = 0
            deleted = 0
            if not getattr(router, 'id', 0):
                getattr(router, 'id', 0)
            if not int(0):
                int(0)
            router_id = None
            cache_upserts = []
            cache_remove_ids = []
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def import_usermanager_plans(self = None, *, router):
            '''استيراد بروفايلات User Manager وحفظها كباقات (Plans) داخل قاعدة البيانات.

        سياسة الحفظ:
        - الراوتر هو مصدر الحقيقة لباقات User Manager المرتبطة به.
        - إذا كانت الباقة موجودة (حسب customer+profile) نحدّث القيم المحلية من الراوتر.
        - إذا لم تكن موجودة ننشئ باقة جديدة بـ auth_mode=RADIUS_USERMANAGER.
        - أي باقة User Manager محلية مرتبطة بهذا الراوتر ولا توجد ضمن بروفايلات الراوتر تُحذف محليًا.
        '''
            session = RouterOsApiSession(router = router)
            profiles = fetch_usermanager_profiles(session)
            None(None, None)
        # WARNING: Decompyle incomplete

        
        def auto_prepare_usermanager_plans_and_designs(self = None, *, router, router_id):
            '''تجهيز تلقائي بعد مزامنة الدخول: استيراد الباقات وإنشاء/ربط قوالب تحمل نفس الأسماء.'''
            if not router_id:
                router_id
                if not getattr(router, 'id', 0):
                    getattr(router, 'id', 0)
            if not int(0):
                int(0)
            effective_router_id = None
            effective_router = router
        # WARNING: Decompyle incomplete

        _is_sqlite_database_locked_error = (lambda exc = None: if not exc:
excraw = str('').lower()if 'database is locked' in raw or 'database table is locked' in raw:
Trueoriginal = getattr(exc, 'orig', None)if isinstance(original, sqlite3.OperationalError):
isinstance(original, sqlite3.OperationalError)'locked' in str(original).lower())()
        create_batch = (lambda self = None, req = None: pass# WARNING: Decompyle incomplete
)()
        
        def preview_voucher_excel_import(self = None, *, path, router_id, plan_id, card_type, fixed_password):
            '''Parse a file, check local duplicates, and read only the UM DB path.'''
            rid = int(router_id)
            pid = int(plan_id)
            parsed = parse_voucher_excel(path, card_type = ExcelCardType(card_type), fixed_password = fixed_password)
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _resolve_usermanager_import_database_path(self = None, *, router_id):
            '''Read only the configured UM main database path; never inspect cards.'''
            rid = int(router_id)
            router = self.get_router(rid)
        # WARNING: Decompyle incomplete

        import_voucher_excel_batch = (lambda self = None, *, path: pass# WARNING: Decompyle incomplete
)()
        
        def _analyze_external_um_repair_parsed(self = None, *, parsed, router_id, plan_id):
            '''Match imported credentials to the cached User Manager login sync.'''
            pass
        # WARNING: Decompyle incomplete

        preview_external_um_repair_import = (lambda self = None, *, path: rid = int(router_id)self.require_usermanager_advanced_access(router_id = rid, require_sync = True, require_full_access = False)# WARNING: Decompyle incomplete
)()
        import_external_um_repair_batch = (lambda self = None, *, path: pass# WARNING: Decompyle incomplete
)()
        missing_um_batch_cards = (lambda self = None, *, batch_id: pass# WARNING: Decompyle incomplete
)()
        
        def require_missing_um_batch_reactivation_sync(self = None, *, batch_id):
            '''Reject another recovery attempt for this batch until a newer sync.'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
            batch = uow.batches.get(int(batch_id))
        # WARNING: Decompyle incomplete

        reactivate_missing_um_batch_cards = (lambda self = None, *, batch_id: pass# WARNING: Decompyle incomplete
)()()
        provision_batch = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()()
        _provision_report_has_connection_errors = (lambda report = None: pass# WARNING: Decompyle incomplete
)()
        _provision_batch_inner = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        
        def sync_hotspot_users(self = None, *, router_id):
            '''مزامنة مستخدمي الهوتسبوت المحلي مع قاعدة البرنامج.

        تحدّث الكروت الموجودة وتستورد مستخدمي الراوتر غير الموجودين محلياً
        إلى دفعات Hotspot محلية مستقلة عن User Manager.
        '''
            pass
        # WARNING: Decompyle incomplete

        _build_um_batch_comment = (lambda batch_id = None, created_at = None, *, batch_number, created_tag = None: created_tag = UserManagerBackend._format_mkcards_comment_created_at(created_at)parts = [
'mkc']if not batch_id:
batch_idbid = int(0)if bid > 0:
parts.append(f'''b={bid}''')if created_tag:
parts.append(f'''t={created_tag}''')del batch_number' '.join(parts))()
        _synced_um_raw_json_matches_batch_comment = (lambda cls = None, raw_json = None, *, batch_id, expected_created: data = cls._load_synced_um_row_data(raw_json)if not data:
Falseif not expected_created_values:
expected_created_valuescreated_values = set(set())if expected_created:
created_values.add(expected_created)# WARNING: Decompyle incomplete
)()
        
        def inspect_usermanager_batch_delete_targets(self = None, *, batch_id):
            '''فحص أهداف حذف دفعة UM من الـ IDs المحفوظة محلياً فقط.

        لا يجوز لمسار الحذف أن يسحب جدول مستخدمي User Manager للبحث عن ID
        مفقود. الكرت الذي لا يملك remote_id موثوقاً يُترك للراوتر ويُعرض
        لاحقاً ضمن ``missing`` في تقرير الحذف.
        '''
            pass
        # WARNING: Decompyle incomplete

        delete_batch_from_router = (lambda self = None, *, batch_id: self._require_router_mutation_authorization(feature = 'cards.delete')bid = int(batch_id)uow = SqlAlchemyUnitOfWork(db = self.db)# WARNING: Decompyle incomplete
)()()
        delete_vouchers_from_router = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()()
        change_batch_plan_remote_profile_only = (lambda self = None, *, router_id: pass# WARNING: Decompyle incomplete
)()
        
        def prune_um_profiles_for_batch(self = None, *, router_id, batch_id, keep_profile, customer, remove_profile, aggressive_fallback, allow_aggressive_env, allow_single_user_fallback):
            '''تنظيف profile links لكروت دفعة والإبقاء على profile واحد لكل مستخدم.

        ملاحظات الأداء:
        - المسار الافتراضي يعتمد prune مباشر (أخف على المعالج).
        - fallback العنيف (clear/reapply) اختياري، ويبدأ بمحاولة دفعة واحدة.
        '''
            self._require_router_mutation_authorization(feature = 'cards.profiles.change')
            rid = int(router_id)
            bid = int(batch_id)
            if not keep_profile:
                keep_profile
            target_profile = str('').strip()
            if not customer:
                customer
            target_customer = str('').strip()
            if not target_profile:
                return 0
            use_aggressive_fallback = bool(aggressive_fallback)
        # WARNING: Decompyle incomplete

        
        def render_batch_pdf(self = None, *, router_id, plan_id, batch_id, output_path, temporary_background_design_name):
            '''توليد ملف PDF لدفعة معينة.

        Args:
            router_id: معرّف الراوتر.
            plan_id: معرّف الباقة.
            batch_id: معرّف الدفعة.
            output_path: مسار مخصص للحفظ (اختياري). إن لم يُحدد، يتم الحفظ داخل `config.output_dir`.
            temporary_background_design_name: اسم قالب تؤخذ خلفيته لهذه الطبعة فقط.
        '''
            self._require_security_guard_action()
            started = time.monotonic()
            if not router_id:
                router_id
            priority_cm = self._um_card_mutation_priority(router_id = router_id, operation = 'render_batch_pdf') if int(0) > 0 else nullcontext()
            priority_cm
            None(None, None)
            return 
            with None:
                if not None, self._render_batch_pdf_inner(router_id = router_id, plan_id = plan_id, batch_id = batch_id, output_path = output_path, temporary_background_design_name = temporary_background_design_name, started = started):
                    pass

        
        def _render_batch_pdf_inner(self = None, *, router_id, plan_id, batch_id, output_path, temporary_background_design_name, started):
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def export_batch_vouchers_numbers(self = None, *, router_id, plan_id, batch_id, output_path):
            '''تصدير أرقام الكروت فقط بملف نصي (رقم في كل سطر).'''
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def export_batch_vouchers_text(self = None, *, router_id, plan_id, batch_id, output_path):
            '''تصدير كروت دفعة بصيغة نصية: UserName;Password;ProfileName;SellingPoint.'''
            pass
        # WARNING: Decompyle incomplete

        
        def export_batch_vouchers_excel(self = None, *, router_id, plan_id, batch_id, output_path):
            '''تصدير كروت دفعة بصيغة Excel بنفس أعمدة ملف User Manager النصي.'''
            Workbook = Workbook
            import openpyxl
            Font = Font
            import openpyxl.styles
            uow = SqlAlchemyUnitOfWork(db = self.db)
        # WARNING: Decompyle incomplete

        
        def _resolve_card_design_payload_for_plan(self = None, plan_id = None):
            scoped_selected_name = self._selected_card_design_name_for_scope(self._plan_card_design_scope_keys(plan_id = plan_id))
            candidate_names = [
                self.get_plan_card_design_name(plan_id),
                scoped_selected_name,
                'Default_Design']
            for raw_name in candidate_names:
                if not raw_name:
                    raw_name
                name = str('').strip()
                if not name:
                    continue
                design = self.get_card_design(name, plan_id = plan_id)
                if not isinstance(design, dict):
                    continue
                
                return candidate_names, (name, design)
            return ('Default_Design', ReportlabCardRenderer.default_design_dict())

        _card_design_qr_enabled = (lambda design = None: if not isinstance(design, dict):
Falseelements = design.get('elements')qr = elements.get('qr') if isinstance(elements, dict) else Noneif isinstance(qr, dict):
isinstance(qr, dict)if not qr.get('visible', False):
qr.get('visible', False)if not design.get('display_unit'):
design.get('display_unit')bool(str('').strip().lower() == 'qr'))()
        
        def _design_with_hotspot_login_url(self = None, *, design, router, plan):
            '''Attach the live HotSpot address to an in-memory render design.'''
            resolved = copy.deepcopy(design)
            resolved.pop('hotspot_login_url', None)
            if not self._card_design_qr_enabled(resolved):
                return resolved
            if not router.host:
                router.host
            address = None('').strip()
            
            try:
                session = RouterOsApiSession(router = router, options = RouterOsOptions(socket_timeout = 5))
                address = resolve_hotspot_login_address(session, profile_name = getattr(plan, 'hotspot_server_profile', None), fallback = address)
                
                try:
                    None(None, None)
                    login_url = normalize_hotspot_login_url(address)
                    if login_url:
                        resolved['hotspot_login_url'] = login_url
                    return resolved
                    with None:
                        if not None:
                            pass
                    
                    try:
                        continue
                    except Exception:
                        ex = None
                        logging.getLogger('mkcards').info('card_qr_hotspot_address_fallback router_id=%s profile=%r reason=%s', getattr(router, 'id', None), getattr(plan, 'hotspot_server_profile', None), ex)
                        ex = None
                        del ex
                        continue
                        ex = None
                        del ex




        
        def _resolve_card_design_payload_with_temporary_background(self = None, *, plan_id, background_design_name):
            '''Merge one saved template background into the plan design in memory only.'''
            (base_name, base_design) = self._resolve_card_design_payload_for_plan(int(plan_id))
            if not background_design_name:
                background_design_name
            selected_name = str('').strip()
            selected_design = self.get_card_design(selected_name, plan_id = int(plan_id))
            if not selected_name or isinstance(selected_design, dict):
                raise ValueError(self.t('err_temporary_card_background_not_found'))
            merged_design = copy.deepcopy(base_design)
            selected_background = selected_design.get('background')
            merged_design['background'] = copy.deepcopy(selected_background) if isinstance(selected_background, dict) else {
                'enabled': False,
                'base64': '' }
            return (base_name, merged_design)

        
        def _should_use_remote_pdf_rendering(self = None):
            if not self._coerce_flag(os.environ.get('MKCARDS_ENABLE_SERVER_PDF_RENDERING'), False):
                return False
            if not self._client_api_session_settings:
                self._client_api_session_settings
            settings = self._client_api_gate.settings
            session = self._client_api_session
            if settings.enabled:
                settings.enabled
                if settings.remote_pdf_rendering_enabled:
                    settings.remote_pdf_rendering_enabled
                    if session is not None:
                        session is not None
                        if not session.session_token:
                            session.session_token
            return bool(str('').strip())

        
        def _is_remote_pdf_rendering_required(self = None):
            if not self._coerce_flag(os.environ.get('MKCARDS_ENABLE_SERVER_PDF_RENDERING'), False):
                return False
            if not self._client_api_session_settings:
                self._client_api_session_settings
            settings = self._client_api_gate.settings
            if settings.enabled:
                settings.enabled
                if settings.remote_pdf_rendering_enabled:
                    settings.remote_pdf_rendering_enabled
            return bool(settings.remote_pdf_rendering_required)

        
        def _render_batch_pdf_via_client_api(self = None, *, router, plan, batch, vouchers, output_path, design_name_override, design_override):
            if not self._client_api_session_settings:
                self._client_api_session_settings
            settings = self._client_api_gate.settings
            session = self._client_api_session
            if not settings.enabled or settings.remote_pdf_rendering_enabled:
                raise ClientApiAccessError('client_api_remote_render_disabled')
        # WARNING: Decompyle incomplete

        
        def render_design_preview_pdf(self = None, *, design, design_name):
            '''توليد PDF معاينة لورقة A4 اعتماداً على إعدادات القالب الحالية.'''
            pass
        # WARNING: Decompyle incomplete

        
        def is_pdf_printing_enabled(self = None):
            '''ميزة الطباعة عبر طابعة النظام معطلة حالياً على جميع الواجهات.'''
            return False

        
        def print_pdf(self = None, path = None):
            '''واجهة متوافقة مع الاستدعاءات القديمة؛ الطباعة المباشرة معطلة عمداً.'''
            
            try:
                if not path.exists():
                    raise FileNotFoundError(str(path))
                return False
            except Exception:
                ex = None
                self.log_exception(ex, context = 'print_pdf')
                ex = None
                del ex
                return False
                ex = None
                del ex


        safe_filename = (lambda value = None: out = []for ch in value.strip():
if ch.isalnum() or ch in ('-', '_'):
out.append(ch)continueout.append('_')if not ''.join(out):
''.join(out)'file'[:80])()
        
        def output_pdf_path(self = None, *, batch_id, router, plan, base_dir, filename):
            '''تكوين مسار ملف PDF النهائي لدفعة معينة.

        Args:
            batch_id: رقم الدفعة.
            router: الراوتر.
            plan: الباقة.
            base_dir: مجلد الحفظ (اختياري).
            filename: اسم ملف PDF (اختياري). إن لم يُحدد نستخدم الاسم الافتراضي.
        '''
            if not base_dir:
                base_dir
            base = self.config.output_dir
            if not filename:
                filename
            raw_name = str('').strip()
            if raw_name:
                name_only = raw_name.replace('\\', '/').split('/')[-1].strip()
                lower = name_only.lower()
                stem = name_only[:-4] if lower.endswith('.pdf') else name_only
                safe_stem = self.safe_filename(stem)
                return base / f'''{safe_stem}.pdf'''
            default_name = f'''{batch_id}_{self.safe_filename(router.name)}_{self.safe_filename(plan.name)}.pdf'''
            return base / default_name

        
        def output_text_export_path(self = None, *, batch_id, router, plan, base_dir, filename):
            '''تكوين مسار ملف التصدير النصي لدفعة معينة.'''
            if not base_dir:
                base_dir
            base = self.config.output_dir
            if not filename:
                filename
            raw_name = str('').strip()
            if raw_name:
                name_only = raw_name.replace('\\', '/').split('/')[-1].strip()
                lower = name_only.lower()
                stem = name_only[:-4] if lower.endswith('.txt') else name_only
                safe_stem = self.safe_filename(stem)
                return base / f'''{safe_stem}.txt'''
            default_name = f'''{batch_id}_{self.safe_filename(router.name)}_{self.safe_filename(plan.name)}.txt'''
            return base / default_name

        
        def output_excel_export_path(self = None, *, batch_id, router, plan, base_dir, filename):
            '''تكوين مسار ملف Excel لتصدير دفعة معينة.'''
            if not base_dir:
                base_dir
            base = self.config.output_dir
            if not filename:
                filename
            raw_name = str('').strip()
            if raw_name:
                name_only = raw_name.replace('\\', '/').split('/')[-1].strip()
                lower = name_only.lower()
                if lower.endswith('.xlsx'):
                    pass
                elif lower.endswith('.xls'):
                    pass
                
                stem = name_only
                safe_stem = self.safe_filename(stem)
                return base / f'''{safe_stem}.xlsx'''
            default_name = f'''{batch_id}_{self.safe_filename(router.name)}_{self.safe_filename(plan.name)}.xlsx'''
            return base / default_name

        fmt_dt = (lambda dt = None, *, assume_utc_if_naive: pass# WARNING: Decompyle incomplete
)()
        _to_utc_naive_range = (lambda start = None, end = None: 
def _one(value = None):
try:
local_aware = value.astimezone()local_aware.astimezone(timezone.utc).replace(tzinfo = None)except Exception:
(_one(start), _one(end)))()
        
        def _schedule_responsive_rebuild(self = None):
            '''Coalesce a resize burst into one rebuild at the final viewport size.'''
            pass
        # WARNING: Decompyle incomplete

        
        def run(self = None, *, splash_already_shown):
            '''تهيئة نافذة التطبيق ثم عرض الواجهة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _install_asyncio_exception_handler(self = None):
            '''تجاهل ضوضاء ConnectionResetError (WinError 10054) الشائعة عند انقطاع الاتصال.'''
            
            try:
                loop = asyncio.get_running_loop()
                
                def _handler(loop_obj = None, context = None):
                    pass
                # WARNING: Decompyle incomplete

                loop.set_exception_handler(_handler)
                return None
            except RuntimeError:
                loop = asyncio.get_event_loop()
            except Exception:
                return None

            continue

        
        def _clear_mobile_bottom_overlay_controls(self = None):
            overlay = getattr(self.page, 'overlay', None)
        # WARNING: Decompyle incomplete

        
        def _rebuild_now(self = None):
            '''إعادة بناء الواجهة بالكامل حسب حالة التطبيق (Login/Main) واللغة/الثيم.'''
            pass
        # WARNING: Decompyle incomplete

        
        def rebuild(self = None):
            '''طلب إعادة بناء الواجهة مع دمج الطلبات المتكررة لتجنب بطء الاستجابة.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _resolve_partial_view_refresh_key(self = None):
            if not getattr(self.state, 'screen', ''):
                getattr(self.state, 'screen', '')
            if str('').strip().lower() != 'main':
                return None
            if not getattr(self.state, 'nav_index', 0):
                getattr(self.state, 'nav_index', 0)
            nav_index = int(0)
            if nav_index == 0:
                return '_dashboard_refresh'
            if nav_index == 1:
                if not getattr(self, '_um_mobile_detail', ''):
                    getattr(self, '_um_mobile_detail', '')
                if str('').strip().lower() == 'urgent_cards':
                    return '_urgent_cards_management_refresh'
                if not getattr(self.state, 'usermanager_tab', ''):
                    getattr(self.state, 'usermanager_tab', '')
                um_tab = str('')
                if um_tab == 'manage_cards':
                    return '_um_manage_cards_refresh'
                if um_tab == 'add_cards':
                    return '_um_add_cards_refresh'
                if um_tab == 'manage_plans':
                    return '_um_manage_plans_refresh'
                if um_tab == 'reports':
                    return '_um_reports_recent_batches_refresh'
            if nav_index == 2:
                if not getattr(self, '_hotspot_mobile_detail', ''):
                    getattr(self, '_hotspot_mobile_detail', '')
                if str('').strip().lower() == 'urgent_cards':
                    return '_urgent_cards_management_refresh'
                if not getattr(self.state, 'hotspot_tab', ''):
                    getattr(self.state, 'hotspot_tab', '')
                hotspot_tab = str('')
                if hotspot_tab == 'add_cards':
                    return '_hotspot_add_cards_refresh'
                if hotspot_tab == 'manage_cards':
                    return '_hotspot_manage_cards_refresh'
                if hotspot_tab == 'manage_plans':
                    return '_hotspot_manage_plans_refresh'
                if hotspot_tab == 'reports':
                    return '_hotspot_reports_recent_batches_refresh'
            if nav_index == 4:
                return '_card_designs_refresh'
            if nav_index == 5:
                return '_accounting_refresh'
            if nav_index == 6:
                return '_expenses_refresh'
            if not self.resolve_settings_nav_index():
                self.resolve_settings_nav_index()
            if nav_index == int(0):
                return '_settings_refresh'

        
        def _maybe_refresh_active_view(self = None):
            '''تحديث العرض النشط جزئياً بدون rebuild كامل عند توفر callback.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _refresh_data_loading_view(self = None, *, allowed_keys, allow_rebuild):
            '''Refresh only data-loading surfaces after background loaders finish.'''
            pass
        # WARNING: Decompyle incomplete

        
        def _resolve_manage_cards_refresh_key(self = None):
            return self._resolve_partial_view_refresh_key()

        
        def _maybe_refresh_um_manage_cards(self = None):
            '''Backward compatibility wrapper.'''
            return self._maybe_refresh_active_view()

        
        def _maybe_refresh_manage_cards(self = None):
            '''Backward compatibility wrapper.'''
            return self._maybe_refresh_active_view()

        _bg_io_sem = (lambda self = None: try:
loop = asyncio.get_running_loop()if not hasattr(self, '_bg_io_sems'):
self._bg_io_sems = { }if loop not in self._bg_io_sems:
self._bg_io_sems[loop] = asyncio.Semaphore(2)self._bg_io_sems[loop]except RuntimeError:
)()
        _batches_load_sem = (lambda self = None: try:
loop = asyncio.get_running_loop()if not hasattr(self, '_batches_load_sems'):
self._batches_load_sems = { }if loop not in self._batches_load_sems:
self._batches_load_sems[loop] = asyncio.Semaphore(1)self._batches_load_sems[loop]except RuntimeError:
)()

    __all__ = [
        'AppController',
        'ExpenseEntry',
        'MKCARDS_VERSION',
        'NAV_ITEMS']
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

