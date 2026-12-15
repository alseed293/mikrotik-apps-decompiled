# Source Generated with Decompyle++
# File: 9bfbe0e5a336cbd99092f19a.pyc (Python 3.12)

from __future__ import annotations
from contextlib import suppress
from pathlib import Path

class ProfileControllerMixin:
    
    def get_profile_image_path(self = None):
        '''إرجاع مسار الصورة الشخصية المخزّن (إن وجد).'''
        raw = self.settings.get('profile_image_path')
        if not raw:
            raw
        path_s = str('').strip()
        if not path_s:
            return ''
        return path_s

    
    def load_profile_image_bytes_cached(self = None):
        '''قراءة الصورة الشخصية بكاش ذاكرة لتجنب بطء فتح الملف الشخصي على Android.'''
        path_s = self.get_profile_image_path()
        if not path_s:
            self._profile_image_bytes_cache = None
            return None
    # WARNING: Decompyle incomplete

    
    def set_profile_image_path(self = None, path = None):
        '''حفظ/حذف مسار الصورة الشخصية داخل الإعدادات.'''
        pass
    # WARNING: Decompyle incomplete


__all__ = [
    'ProfileControllerMixin']
