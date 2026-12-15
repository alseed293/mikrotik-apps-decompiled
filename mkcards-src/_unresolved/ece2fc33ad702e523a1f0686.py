# Source Generated with Decompyle++
# File: ece2fc33ad702e523a1f0686.pyc (Python 3.12)

from __future__ import annotations
import flet as ft

class _SectionHeader:
    '''عنوان قسم صغير (داخل العمود الأيمن) مع خط سفلي.'''
    
    def __init__(self = None, *, title, accent):
        self.title = title
        self.accent = accent

    
    def build(self = None):
        return ft.Column(tight = True, spacing = 6, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = [
            ft.Text(self.title, weight = ft.FontWeight.W_600, color = self.accent, size = 14),
            ft.Container(height = 2, width = 200, bgcolor = self.accent, border_radius = 2)])


