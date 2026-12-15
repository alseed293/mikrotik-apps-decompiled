# Source Generated with Decompyle++
# File: platform_security.pyc (Python 3.12)

from __future__ import annotations
from typing import Protocol, Sequence
from mkcards.security_runtime import RuntimeSecurityReport

class PlatformSecurityPort(Protocol):
    
    def collect_runtime_security_report(self = None):
        pass

    
    def can_open_runtime_security_settings(self = None, issues = None):
        pass

    
    def open_runtime_security_settings(self = None, issues = None):
        pass


