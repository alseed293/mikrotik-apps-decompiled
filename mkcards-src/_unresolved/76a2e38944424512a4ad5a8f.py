# Source Generated with Decompyle++
# File: 76a2e38944424512a4ad5a8f.pyc (Python 3.12)

'''
واجهة الإخراج (Renderer Port).

تعرف عقد (Contract) لإنشاء ملف PDF لدفعة بطاقات.
'''
from __future__ import annotations
from pathlib import Path
from typing import Protocol
from mkcards.domain.entities import Batch, Plan, Router, Voucher

class Renderer(Protocol):
    '''بروتوكول مسؤول عن توليد PDF من بيانات الدفعة.'''
    
    def render_batch_pdf(self = None, *, router, plan, batch, vouchers, output_path):
        '''إنشاء PDF من بيانات الدفعة وإرجاع مسار الملف الناتج.'''
        pass


