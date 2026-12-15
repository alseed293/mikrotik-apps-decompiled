# Source Generated with Decompyle++
# File: f44d6f70eb4de2babb4d0e1a.pyc (Python 3.12)

'''
واجهة Client بسيطة للتعامل مع RouterOS API.

بعض أجزاء التطبيق تتعامل مع مفهوم "resource(path)" لإرسال أوامر للراوتر.
'''
from __future__ import annotations
from typing import Any, Protocol

class RouterClient(Protocol):
    '''بروتوكول يعرّف كيفية الوصول لمورد RouterOS API عبر مسار.'''
    
    def resource(self = None, path = None):
        '''إرجاع Resource يمثل مسار RouterOS API.'''
        pass


