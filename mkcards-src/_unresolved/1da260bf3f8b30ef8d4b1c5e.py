# Source Generated with Decompyle++
# File: 1da260bf3f8b30ef8d4b1c5e.pyc (Python 3.12)

'''
واجهة Backends الخاصة بتفعيل الـ vouchers على الراوتر.

الـ backend مسؤول عن تنفيذ عمليات إضافة المستخدمين (Hotspot/User Manager) وإرجاع تقرير مفصل بالأخطاء.
'''
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Callable, Protocol
from mkcards.domain.entities import Plan, Router, Voucher
ProvisioningError = <NODE:12>()
ProvisioningReport = <NODE:12>()
DeletionError = <NODE:12>()
DeletionReport = <NODE:12>()

class VoucherBackend(Protocol):
    '''بروتوكول backend لتفعيل مجموعة vouchers على راوتر/باقة.'''
    
    def provision(self = None, router = None, plan = None, vouchers = None, *, progress, location):
        '''تفعيل vouchers على الراوتر وإرجاع تقرير بالنتيجة.'''
        pass

    
    def delete(self = None, router = None, plan = None, vouchers = None, *, progress):
        '''حذف vouchers من الراوتر (Hotspot/User Manager) وإرجاع تقرير بالنتيجة.'''
        pass


