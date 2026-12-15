# Source Generated with Decompyle++
# File: c8f3f2352d48a10a0584fea9.pyc (Python 3.12)

'''
وحدة العمل (Unit of Work) لـ SQLAlchemy.

تجمع Session + Repositories ضمن سياق واحد لضمان:
- commit عند النجاح
- rollback عند الخطأ
'''
from __future__ import annotations
from contextlib import AbstractContextManager
from sqlalchemy.orm import Session
from mkcards.infra.storage.db import Database
from mkcards.infra.storage.repositories import SqlBatchRepository, SqlPlanRepository, SqlRouterRepository, SqlVoucherRepository

def SqlAlchemyUnitOfWork():
    '''SqlAlchemyUnitOfWork'''
    __doc__ = 'مدير سياق لإدارة Session وRepositories مع commit/rollback.'
    
    def __init__(self = None, *, db):
        self._db = db
        self.session = None
        self.routers = None
        self.plans = None
        self.batches = None
        self.vouchers = None

    
    def __enter__(self = None):
        '''فتح Session وإنشاء Repositories.'''
        self.session = self._db.session_factory()
        self.routers = SqlRouterRepository(self.session)
        self.plans = SqlPlanRepository(self.session)
        self.batches = SqlBatchRepository(self.session)
        self.vouchers = SqlVoucherRepository(self.session)
        return self

    
    def commit(self = None):
        '''حفظ التغييرات في قاعدة البيانات.'''
        pass
    # WARNING: Decompyle incomplete

    
    def rollback(self = None):
        '''إلغاء التغييرات عند الخطأ.'''
        pass
    # WARNING: Decompyle incomplete

    
    def __exit__(self = None, exc_type = None, exc = None, tb = ('return', 'None')):
        '''commit/rollback تلقائياً ثم إغلاق Session.'''
        pass
    # WARNING: Decompyle incomplete


SqlAlchemyUnitOfWork = <NODE:27>(SqlAlchemyUnitOfWork, 'SqlAlchemyUnitOfWork', AbstractContextManager['SqlAlchemyUnitOfWork'])
