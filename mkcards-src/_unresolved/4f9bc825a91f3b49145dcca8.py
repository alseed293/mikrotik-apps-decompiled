# Source Generated with Decompyle++
# File: 4f9bc825a91f3b49145dcca8.pyc (Python 3.12)

'''
تعدادات الدومين (Enums).

- `AuthMode`: طريقة المصادقة/التفعيل على الراوتر.
- `VoucherStatus`: حالة الـ voucher داخل النظام.
- `PasswordMode`: طريقة توليد/تحديد كلمة المرور أثناء إنشاء الدفعات.
'''
from __future__ import annotations
from enum import Enum

class AuthMode(Enum, str):
    '''أنماط المصادقة المدعومة.'''
    HOTSPOT_LOCAL = 'HOTSPOT_LOCAL'
    RADIUS_USERMANAGER = 'RADIUS_USERMANAGER'
    RADIUS_EXTERNAL = 'RADIUS_EXTERNAL'


class VoucherStatus(Enum, str):
    '''حالات الـ voucher ضمن دورة حياته.'''
    NEW = 'NEW'
    PROVISIONED = 'PROVISIONED'
    PRINTED = 'PRINTED'
    DISABLED = 'DISABLED'
    ERROR = 'ERROR'


class PasswordMode(Enum, str):
    '''أنماط كلمات المرور أثناء إنشاء voucher.'''
    SAME_AS_USERNAME = 'SAME_AS_USERNAME'
    RANDOM = 'RANDOM'
    FIXED = 'FIXED'

