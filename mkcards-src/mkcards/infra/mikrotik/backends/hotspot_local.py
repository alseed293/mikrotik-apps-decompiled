# Source Generated with Decompyle++
# File: hotspot_local.pyc (Python 3.12)

'''
Backends تفعيل vouchers على ميكروتك.

- `HotspotLocalBackend`: إضافة مستخدمي هوتسبوت محليين.
- `UserManagerBackend`: إضافة مستخدمين إلى User Manager + تفعيل profile.
- `backend_for_plan`: اختيار backend المناسب حسب `Plan.auth_mode`.
'''
from mkcards.infra.mikrotik.backends.factory import backend_for_plan
from mkcards.infra.mikrotik.backends.hotspot_local import HotspotLocalBackend
from mkcards.infra.mikrotik.backends.usermanager import UserManagerBackend
__all__ = [
    'HotspotLocalBackend',
    'UserManagerBackend',
    'backend_for_plan']
