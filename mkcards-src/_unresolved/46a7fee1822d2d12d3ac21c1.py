# Source Generated with Decompyle++
# File: 46a7fee1822d2d12d3ac21c1.pyc (Python 3.12)

'''أدوات مشتركة لأقسام لوحة التحكم.

هذا الملف يجمع سياق الألوان/المقاسات مع عناصر البناء الصغيرة
حتى تبقى ملفات الأقسام مركزة على تركيب القسم فقط.
'''
from __future__ import annotations
from dataclasses import dataclass
from typing import TYPE_CHECKING
import flet as ft
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
DashboardThemeCtx = <NODE:12>()

def build_router_info_item(ctx = None, icon = None, label = dataclass(frozen = True), value = ('ctx', 'DashboardThemeCtx', 'icon', 'ft.IconData', 'label', 'str', 'value', 'str', 'tone', 'str', 'return', 'ft.Control'), *, tone):
    pass
# WARNING: Decompyle incomplete


def build_soft_chip(ctx = None, text = None, *, icon, on_light, tone):
    row_controls = []
    icon_color = ft.Colors.WHITE if not on_light else tone
    text_color = ft.Colors.WHITE if not on_light else tone
# WARNING: Decompyle incomplete


def build_section_header(ctx = None, title = None, subtitle = None, *, badge_text, badge_tone, action):
    if not subtitle:
        subtitle
    subtitle_text = str('').strip()
    if ctx.narrow_view:
        pass
    elif ctx.compact_view:
        pass
    
    title_controls = [
        13(14, size = 15, weight = ft.FontWeight.W_800, color = ctx.text_primary, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT)]
    if subtitle_text:
        title_controls.append(ft.Text(subtitle_text, size = 11 if not ctx.narrow_view else 10, color = ctx.text_secondary, weight = ft.FontWeight.W_500, max_lines = 2, overflow = ft.TextOverflow.ELLIPSIS, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT))
    title_block = ft.Column(controls = title_controls, spacing = 1 if subtitle_text else 0, tight = True, expand = True, horizontal_alignment = ft.CrossAxisAlignment.END if ctx.is_rtl else ft.CrossAxisAlignment.START)
    row_controls = [
        title_block,
        ft.Container(expand = True)]
    if badge_text:
        row_controls.append(build_soft_chip(ctx, badge_text, on_light = True, tone = badge_tone))
# WARNING: Decompyle incomplete


def build_metric_card(ctx = None, label = None, value = None, *, icon, tone, inverse, note):
    pass
# WARNING: Decompyle incomplete


def build_detail_card(ctx = None, label = None, value = None, *, icon, tone, note, progress_value):
    pass
# WARNING: Decompyle incomplete

