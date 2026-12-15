# Source Generated with Decompyle++
# File: voucher_backend.pyc (Python 3.12)

'''
Backend: تفعيل vouchers على Hotspot (Local users).

يقوم بإضافة مستخدمين إلى `/ip/hotspot/user` على الراوتر.
'''
from __future__ import annotations
import re
from contextlib import suppress
from datetime import datetime, timezone
from typing import Callable
from mkcards.domain.entities import Plan, Router, Voucher
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, is_routeros_connection_error, run_routeros_app_split_scripts
from mkcards.ports.voucher_backend import DeletionError, DeletionReport, ProvisioningError, ProvisioningReport, VoucherBackend

class HotspotLocalBackend(VoucherBackend):
    '''تنفيذ تفعيل مستخدمي هوتسبوت محليين عبر RouterOS API.'''
    _LEGACY_PERMISSIONS_AUTOMATION = 'mkcards-permissions'
    _BATCH_ID_TAG_RE = re.compile('(?:^|[;\\s])b=(\\d+)(?=$|[;\\s])')
    _BATCH_NUMBER_TAG_RE = re.compile('(?:^|[;\\s])n=(\\d+)(?=$|[;\\s])')
    _BATCH_INTERIM_INTERNAL_TAG_RE = re.compile('(?:^|[;\\s])i=(\\d+)(?=$|[;\\s])')
    _BATCH_LEGACY_TAG_RE = re.compile('(?:^|[;\\s])mkcards_batch=(\\d+)(?=$|[;\\s])')
    _BATCH_TIME_TAG_RE = re.compile('(?:^|[;\\s])t=(\\d{4}-\\d{2}-\\d{2}[ T]\\d{2}:\\d{2}:\\d{2})(?=$|[;\\s])')
    _format_batch_created_at = (lambda value = None: if not isinstance(value, datetime):
datetime.now().strftime('%Y-%m-%d %H:%M:%S')# WARNING: Decompyle incomplete
)()
    _batch_created_at_candidates = (lambda cls = None, value = None: if not isinstance(value, datetime):
set()formatted_local = None._format_batch_created_at(value)formatted_original = value.replace(tzinfo = None, microsecond = 0).strftime('%Y-%m-%d %H:%M:%S')candidates = {
formatted_local,
formatted_local.replace(' ', 'T'),
formatted_original,
formatted_original.replace(' ', 'T')}# WARNING: Decompyle incomplete
)()
    _build_hotspot_batch_comment = (lambda cls = None, vouchers = None, *, batch_number, first = None: first = vouchers[0] if vouchers else Nonecreated_at = cls._format_batch_created_at(getattr(first, 'created_at', None))batch_id = getattr(first, 'batch_id', None)# WARNING: Decompyle incomplete
)()
    hotspot_batch_comment_matches = (lambda cls = None, comment = None, *, batch_id, batch_number: if not comment:
commentvalue = str('').strip()if not value:
Falseif not batch_id:
batch_idexpected_batch_id = int(0)if expected_batch_id <= 0:
False# WARNING: Decompyle incomplete
)()
    _remove_legacy_permissions_automation = (lambda cls = None, session = None: for path in ('/system/scheduler', '/system/script'):
resource = session.resource(path)rows = resource.get(name = cls._LEGACY_PERMISSIONS_AUTOMATION)if not isinstance(rows, list):
continuefor row in rows:
if not isinstance(row, dict):
continueif not row.get('.id'):
row.get('.id')if not row.get('id'):
row.get('id')remote_id = str('').strip()if not remote_id:
continueresource.remove(id = remote_id)Noneexcept Exception:
continueexcept Exception:
continue)()
    _routeros_script_string = (lambda value = None: if not value:
valuestr('').replace('\\', '\\\\').replace('$', '\\$').replace('"', '\\"').replace('\r', ' ').replace('\n', ' ').replace('\t', ' '))()
    _add_hotspot_users_by_app_scripts = (lambda cls = None, session = None, *, vouchers, base_payload: pass# WARNING: Decompyle incomplete
)()
    _remove_hotspot_users_by_app_scripts = (lambda cls = None, session = None, *, remote_ids, remote_id = None: pass# WARNING: Decompyle incomplete
)()
    
    def provision(self = None, router = None, plan = None, vouchers = None, *, progress, location, allow_router_scan):
        '''إضافة كل voucher كمستخدم هوتسبوت محلي وإرجاع تقرير بالنتيجة.

        عند تعطيل ``allow_router_scan`` تُرسل أوامر ``add`` المباشرة فقط، بلا
        أي ``get/list/find`` أو قراءة لاحقة من الراوتر. هذا الوضع مخصص لخدمة
        إضافة كرت واحد التي تعتمد في التحقق المسبق على آخر لقطة محلية فقط.
        '''
        pass
    # WARNING: Decompyle incomplete

    _extract_added_remote_id = (lambda result = None: if isinstance(result, dict):
for key in ('ret', '.id', 'id', b'ret', b'.id', b'id'):
value = result.get(key)if not value not in (None, '', b''):
continueif isinstance(value, bytes):
('ret', '.id', 'id', b'ret', b'.id', b'id'), value.decode('utf-8', errors = 'replace').strip()None, ('ret', '.id', 'id', b'ret', b'.id', b'id')(value).strip()''if isinstance(result, bytes):
result.decode('utf-8', errors = 'replace').strip()if None(result, str):
result.strip()if None(result, (list, tuple)) and len(result) == 1:
HotspotLocalBackend._extract_added_remote_id(result[0]))()
    
    def delete(self = None, router = None, plan = None, vouchers = None, *, progress):
        '''حذف مستخدمي الهوتسبوت المحليين المرتبطين بالـ vouchers.'''
        return self._delete_users(router, plan, vouchers, progress = progress)

    
    def delete_verified_remote_ids(self = None, router = None, plan = None, vouchers = None, *, remote_ids, matched_comments, progress):
        '''احذف أهداف دفعة سبق التحقق منها في Snapshot باستخدام `.id` دون مسح حي.'''
        del plan
        errors = []
        deleted = 0
        missing = 0
        total = len(vouchers)
        
        def _is_missing_error(exc = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _remove_by_id(resource = None, remote_id = None):
            last_type_error = None
        # WARNING: Decompyle incomplete

        session = RouterOsApiSession(router = router)
        users = session.resource('/ip/hotspot/user')
        if not remote_ids:
            remote_ids
    # WARNING: Decompyle incomplete

    
    def _delete_users(self = None, router = None, plan = None, vouchers = ('router', 'Router', 'plan', 'Plan', 'vouchers', 'list[Voucher]', 'progress', 'Callable[[int, int, str | None], None] | None', 'return', 'DeletionReport'), *, progress):
        del plan
        errors = []
        deleted = 0
        missing = 0
        total = len(vouchers)
        
        def _is_missing_error(exc = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _remove_by_id(resource = None, remote_id = None):
            last_type_error = None
        # WARNING: Decompyle incomplete

        session = RouterOsApiSession(router = router)
        users = session.resource('/ip/hotspot/user')
        remote_rows = { }
        rows = users.get()
        if isinstance(rows, list):
            for row in rows:
                if not isinstance(row, dict):
                    continue
                if not row.get('name'):
                    row.get('name')
                username = str('').strip()
                if not username:
                    continue
                remote_rows.setdefault(username, []).append(row)
    # WARNING: Decompyle incomplete


