# Source Generated with Decompyle++
# File: c901d94dc422711e76587739.pyc (Python 3.12)

from __future__ import annotations
from mkcards.infra.platform_security import default_platform_security_service
from mkcards.security_runtime import RuntimeSecurityReport
_PLATFORM_SECURITY = default_platform_security_service()

class NativeSecurityBridge:
    '''Current local bridge facade for runtime security checks.'''
    
    def collect_report(self = None):
        return _PLATFORM_SECURITY.collect_runtime_security_report()


