# Source Generated with Decompyle++
# File: 4f042c3274fb92c1b4b25577.pyc (Python 3.12)

'''
واجهات المستودعات (Repositories Ports).

تُستخدم من طبقة التطبيق للوصول للبيانات بدون ربط مباشر بتفاصيل قاعدة البيانات.
'''
from __future__ import annotations
from typing import Protocol
from mkcards.domain.entities import Batch, Plan, Router, Voucher

class RouterRepository(Protocol):
    '''عمليات CRUD للراوترات.'''
    
    def add(self = None, router = None):
        '''إضافة راوتر وإرجاع النسخة المحفوظة (غالباً مع id).'''
        pass

    
    def list(self = None):
        '''إرجاع قائمة الراوترات.'''
        pass

    
    def get(self = None, router_id = None):
        '''جلب راوتر حسب id أو None.'''
        pass

    
    def delete(self = None, router_id = None):
        '''حذف راوتر وإرجاع True عند النجاح.'''
        pass



class PlanRepository(Protocol):
    '''عمليات CRUD للباقات.'''
    
    def add(self = None, plan = None):
        '''إضافة باقة وإرجاع النسخة المحفوظة.'''
        pass

    
    def update(self = None, plan = None):
        '''تحديث باقة وإرجاع النسخة المحفوظة.'''
        pass

    
    def delete(self = None, plan_id = None):
        '''حذف باقة وإرجاع True عند النجاح.'''
        pass

    
    def list(self = None, *, router_id, router_uid, include_unassigned, auth_mode):
        '''إرجاع قائمة الباقات مع فلاتر اختيارية.'''
        pass

    
    def get(self = None, plan_id = None):
        '''جلب باقة حسب id أو None.'''
        pass



class BatchRepository(Protocol):
    '''عمليات CRUD للدفعات.'''
    
    def add(self = None, batch = None):
        '''إضافة دفعة وإرجاع النسخة المحفوظة.'''
        pass

    
    def list(self = None, limit = None, *, router_id, router_uid):
        '''إرجاع قائمة الدفعات (مع حد أعلى وفلاتر اختيارية للراوتر).'''
        pass

    
    def get(self = None, batch_id = None):
        '''جلب دفعة حسب id أو None.'''
        pass



class VoucherRepository(Protocol):
    '''عمليات التخزين الخاصة بالـ vouchers.'''
    
    def add_many(self = None, vouchers = None):
        '''إضافة مجموعة vouchers دفعة واحدة.'''
        pass

    
    def list_by_batch(self = None, batch_id = None, limit = None):
        '''إرجاع vouchers لدفعة معينة.'''
        pass

    
    def exists_username(self = None, username = None):
        '''التحقق من وجود username مسبقاً.'''
        pass

    
    def exists_usernames(self = None, usernames = None):
        '''إرجاع مجموعة usernames الموجودة مسبقاً.'''
        pass

    
    def list_usernames_for_router(self = None, *, router_id, router_uid):
        '''تحميل أسماء الكروت الموجودة لراوتر واحد لاستخدامها كفهرس سريع في الذاكرة.'''
        pass

    
    def list_by_batch_preserving_passwords(self = None, batch_id = None, *, plaintext_passwords_by_username, limit):
        '''إرجاع كروت دفعة منشأة للتو بدون فك تشفير كلمات المرور من التخزين.'''
        pass

    
    def update_status(self = None, voucher_id = None, status = None):
        '''تحديث حالة voucher.'''
        pass

    
    def bulk_update_provision_results(self = None, *, batch_id, failed_usernames, remote_ids, mark_provisioned):
        '''تحديث حالات vouchers وحفظ remote_id عند توفره.'''
        pass


