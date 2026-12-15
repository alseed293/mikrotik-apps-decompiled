# Source Generated with Decompyle++
# File: printer.pyc (Python 3.12)

'''
واجهة الطباعة (Port).

يُفترض أن تقوم Implementations بطباعة ملف PDF (حسب نظام التشغيل/الطابعة).
'''
from __future__ import annotations
from pathlib import Path
from typing import Protocol

class Printer(Protocol):
    '''بروتوكول لطباعة ملفات PDF.'''
    
    def print_pdf(self = None, pdf_path = None):
        '''طباعة ملف PDF محدد.'''
        pass


