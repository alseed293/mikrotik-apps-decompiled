# Source Generated with Decompyle++
# File: 385e4666e8954fa783d7aff7.pyc (Python 3.12)

from __future__ import annotations
from mkcards.infra.rendering.preview_image_source import preview_image_source
import base64
import copy
import io
from datetime import datetime
from functools import lru_cache
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.infra.mikrotik.hotspot_login import build_hotspot_login_url, normalize_hotspot_login_url
from mkcards.infra.rendering.reportlab_renderer import ReportlabCardRenderer
from mkcards.ui_flet.wallet_theme import WALLET_READABLE_FONT_FAMILY
if TYPE_CHECKING:
    from mkcards.domain.entities import Plan
    from mkcards.ui_flet.controller import AppController

try:
    import qrcode
    _PREVIEW_SCALE = 4
    
    class _TemplatePreview:
        '''معاينة بسيطة لشكل الكرت النهائي (يسار أسفل الشاشة).'''
        
        def __init__(self = None, ctrl = None, *, plan, plan_id, design_name, network_label_key, editable_sale_point, on_design_changed):
            self.ctrl = ctrl
            self.plan = plan
            self.plan_id = int(plan_id) if isinstance(plan_id, int) else None
            self.design_name = str(design_name).strip() if design_name else None
            self.network_label_key = network_label_key
            self.editable_sale_point = bool(editable_sale_point)
            self.on_design_changed = on_design_changed

        _fmt_number = (lambda value = None, *, zero_as_empty: pass# WARNING: Decompyle incomplete
)()
        _fmt_value_unit = (lambda cls = None, value = None, unit = None, *, zero_as_empty, base = None, suffix = None: base = cls._fmt_number(value, zero_as_empty = zero_as_empty)if not base:
''if not unit:
unitsuffix = str('').strip()if suffix:
f'''{base} {suffix}''')()
        _normalize_batch_number_template = (lambda value = None: if not value:
valuetext = str('').strip()if not text:
'{batch_number}'if '{batch_number}' in text and '{batch_id}' in text or '{batch_db_id}' in text:
textf'''{None}: {{batch_number}}''')()
        
        def _plan_context(self = None):
            plan = self.plan
        # WARNING: Decompyle incomplete

        
        def build(self = None):
            design_preview = self._build_design_preview()
        # WARNING: Decompyle incomplete

        
        def _build_design_preview(self = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _build_default_table_preview(self = None):
            network_name = self.ctrl.t(self.network_label_key)
            support_line = f'''{self.ctrl.t('hotspot_template_support')}: 770168083'''
            plan_ctx = self._plan_context()
            if not plan_ctx.get('plan_time'):
                plan_ctx.get('plan_time')
                if not plan_ctx.get('plan_validity'):
                    plan_ctx.get('plan_validity')
            time_text = self.ctrl.t('hotspot_template_value_demo')
            if not plan_ctx.get('plan_price'):
                plan_ctx.get('plan_price')
            price_text = '0'
            rows = [
                ft.Row(controls = [
                    ft.Container(expand = True, content = self._cell(network_name, header = True, center = True))], spacing = 0),
                self._two_col_row(label = self.ctrl.t('hotspot_template_username'), value = self.ctrl.t('hotspot_template_value_demo')),
                self._two_col_row(label = self.ctrl.t('hotspot_template_time'), value = time_text),
                self._two_col_row(label = self.ctrl.t('hotspot_template_price'), value = f'''{price_text} RY'''),
                ft.Row(controls = [
                    ft.Container(expand = True, content = self._cell(support_line, center = True))], spacing = 0),
                ft.Row(controls = [
                    ft.Container(expand = True, content = ft.Container(height = 32, border = ft.Border.all(1, ft.Colors.OUTLINE_VARIANT), bgcolor = ft.Colors.SURFACE_CONTAINER_LOW))], spacing = 0)]
            table_width = self.ctrl.bounded_width(320, horizontal_margin = 120)
            table = ft.Container(width = table_width, height = max(210, int(table_width * 0.81)), border = ft.Border.all(1, ft.Colors.OUTLINE_VARIANT), border_radius = 8, content = ft.Column(controls = rows, spacing = 0))
            return table

        _safe_float = (lambda v = None, default = None: try:
float(v)except Exception:
)()
        _b64_to_bytes = (lambda b64 = None: try:
raw = base64.b64decode(b64)if raw:
rawNoneexcept Exception:
b'')()()
        _image_src = (lambda raw = None: preview_image_source(raw))()()
        _safe_format = (lambda template = None, ctx = None, *, fallback, _Safe = None: 
class _Safe(dict):

def __missing__(self, k):
'{' + str(k) + '}'try:
if not template:
templatefallback.format_map(_Safe(ctx))except Exception:
if not template:
template)()
        _make_qr_bytes = (lambda payload = None: pass# WARNING: Decompyle incomplete
)()()
        
        def _selected_router(self):
            router_id = self.ctrl.state.selected_router_id
            if not isinstance(router_id, int):
                return None
            routers = None
        # WARNING: Decompyle incomplete

        
        def _selected_router_name(self = None):
            router = self._selected_router()
            if not getattr(router, 'name', ''):
                getattr(router, 'name', '')
            return str('')

        
        def _cell(self = None, text = None, *, header, center, align):
            if not align:
                align
            resolved_align = ft.TextAlign.CENTER if center else ft.TextAlign.RIGHT
            txt = ft.Text(text, weight = ft.FontWeight.W_600 if header else ft.FontWeight.W_400, size = 12, text_align = resolved_align)
            if center:
                txt.rtl = False
            if header:
                return ft.Container(padding = ft.Padding.symmetric(horizontal = 12, vertical = 10), border = ft.Border.all(1, ft.Colors.OUTLINE_VARIANT), bgcolor = ft.Colors.SURFACE_CONTAINER_HIGH, content = txt)
            return None(padding = ft.Container, border = ft.Padding.symmetric(horizontal = 12, vertical = 10), bgcolor = ft.Border.all(1, ft.Colors.OUTLINE_VARIANT).Colors.SURFACE, content = txt)

        
        def _two_col_row(self = None, *, label, value):
            value_cell = ft.Container(expand = True, content = self._cell(value, align = ft.TextAlign.LEFT))
            label_cell = ft.Container(expand = True, content = self._cell(label, header = True))
            controls = [
                value_cell,
                label_cell] if self.ctrl.page.rtl else [
                label_cell,
                value_cell]
            return ft.Row(controls = controls, spacing = 0)


    return None
except Exception:
    qrcode = None
    continue

