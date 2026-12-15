# Source Generated with Decompyle++
# File: 7fce1b08eda00cdd70b129ce.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from sqlalchemy import or_, select
from mkcards.infra.storage.models import ExpenseORM, RouterORM
ExpenseEntry = <NODE:12>()

class ExpensesControllerMixin:
    _parse_expense_date = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
datetime.now(timezone.utc).replace(tzinfo = None)for fmt in None:
None, datetime.strptime(text, fmt)raise ValueError('err_expense_invalid_date')except Exception:
continue)()
    _normalize_expense_category = (lambda value = None: if not value:
valuetext = str('').strip().lower()if not text:
text'general')()
    _normalize_expense_payment_method = (lambda value = None: if not value:
valuetext = str('').strip().lower()if not text:
text'cash')()
    
    def add_expense(self = None, *, amount, category, description, expense_date, payment_method, notes):
        '''إضافة حركة مصروفات مرتبطة بالراوتر الحالي إن وُجد.'''
        pass
    # WARNING: Decompyle incomplete

    
    def delete_expense(self = None, expense_id = None):
        '''حذف حركة مصروفات من الدفتر.'''
        pass
    # WARNING: Decompyle incomplete

    
    def list_expenses(self = None, *, category, date_from, date_to, search, limit):
        '''قراءة حركات المصروفات الأحدث مع فلاتر الواجهة.'''
        stmt = select(ExpenseORM, RouterORM.name).outerjoin(RouterORM, ExpenseORM.router_id == RouterORM.id).order_by(ExpenseORM.expense_date.desc(), ExpenseORM.id.desc())
        if not category:
            category
        cat = str('all').strip().lower()
        if cat and cat != 'all':
            stmt = stmt.where(ExpenseORM.category == cat)
        if not date_from:
            date_from
        start = str('').strip()
        if start:
            stmt = stmt.where(ExpenseORM.expense_date >= self._parse_expense_date(start))
        if not date_to:
            date_to
        end = str('').strip()
        if end:
            end_dt = self._parse_expense_date(end)
            if len(end) <= 10:
                end_dt = end_dt + timedelta(days = 1)
            stmt = stmt.where(ExpenseORM.expense_date < end_dt)
        if not search:
            search
        needle = str('').strip()
        if needle:
            pattern = f'''%{needle}%'''
            stmt = stmt.where(or_(ExpenseORM.description.ilike(pattern), ExpenseORM.notes.ilike(pattern), ExpenseORM.category.ilike(pattern), ExpenseORM.payment_method.ilike(pattern)))
        if not limit:
            limit
        row_limit = max(25, min(int(200), 1000))
        stmt = stmt.limit(row_limit)
        session = self.db.session_factory()
    # WARNING: Decompyle incomplete


__all__ = [
    'ExpenseEntry',
    'ExpensesControllerMixin']
