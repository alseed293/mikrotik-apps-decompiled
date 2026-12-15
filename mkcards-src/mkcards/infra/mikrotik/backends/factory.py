# Source Generated with Decompyle++
# File: factory.pyc (Python 3.12)

'''
اختيار Backend بناءً على إعدادات الباقة (Plan).

يبقي منطق الاختيار في مكان واحد بدلاً من توزيعه داخل الواجهة أو حالات الاستخدام.
'''
from __future__ import annotations
from mkcards.domain.entities import Plan
from mkcards.domain.enums import AuthMode
from mkcards.infra.mikrotik.backends.hotspot_local import HotspotLocalBackend
from mkcards.infra.mikrotik.backends.usermanager import UserManagerBackend
from mkcards.ports.voucher_backend import VoucherBackend

def backend_for_plan(plan = None):
    '''إرجاع Backend مناسب لنمط المصادقة داخل الباقة.'''
    if plan.auth_mode == AuthMode.HOTSPOT_LOCAL:
        return HotspotLocalBackend()
    if None.auth_mode == AuthMode.RADIUS_USERMANAGER:
        return UserManagerBackend()
    raise None(f'''Unsupported auth_mode: {plan.auth_mode}''')

