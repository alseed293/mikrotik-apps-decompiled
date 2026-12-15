# Source Generated with Decompyle++
# File: guard_service.pyc (Python 3.12)

'''Serialize bounded guard scans and retain reports only in process memory.'''
from __future__ import annotations
import asyncio
import threading
import time
from typing import Callable
from mkcards.security_guard import SecurityGuardReport, build_security_report

class SecurityGuardService:
    
    def __init__(self = None, collector = None, *, interval):
        self._collector = collector
        self._interval = max(5, interval)
        self._lock = threading.Lock()
        self._report = None
        self._checked_at = 0

    report = (lambda self = None: self._report)()
    fresh = (lambda self = None: if self._report is not None:
self._report is not Nonetime.monotonic() - self._checked_at < self._interval)()
    
    def scan(self = None, context = None, *, force):
        requested_at = time.monotonic()
        self._lock
        report = self._report
    # WARNING: Decompyle incomplete

    
    async def scan_async(self = None, context = None, *, force):
        pass
    # WARNING: Decompyle incomplete


