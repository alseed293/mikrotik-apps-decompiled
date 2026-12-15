# Source Generated with Decompyle++
# File: protected_layout.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

try:
    from mkcards._protected_layout import calculate_a4_autofit as _calculate_a4_autofit_impl
    USING_NATIVE_LAYOUT_ENGINE = True
    AutoFitLayoutResult = <NODE:12>()
    
    def _payload_value(payload = None, key = None, default = dataclass(frozen = True)):
        value = payload.get(key, default)
        
        try:
            return type(default)(value)
        except Exception:
            return 


    
    def calculate_a4_autofit(*, cols, rows, gap_x_mm, gap_y_mm, margin_x_mm, margin_y_mm):
        payload = _calculate_a4_autofit_impl(cols = cols, rows = rows, gap_x_mm = gap_x_mm, gap_y_mm = gap_y_mm, margin_x_mm = margin_x_mm, margin_y_mm = margin_y_mm)
        if not isinstance(payload, dict):
            raise TypeError('Protected layout engine returned an invalid payload')
        return AutoFitLayoutResult(page_width_mm = float(_payload_value(payload, 'page_width_mm', 210)), page_height_mm = float(_payload_value(payload, 'page_height_mm', 297)), cols = int(_payload_value(payload, 'cols', 1)), rows = int(_payload_value(payload, 'rows', 1)), gap_x_mm = float(_payload_value(payload, 'gap_x_mm', 0)), gap_y_mm = float(_payload_value(payload, 'gap_y_mm', 0)), margin_x_mm = float(_payload_value(payload, 'margin_x_mm', 0)), margin_y_mm = float(_payload_value(payload, 'margin_y_mm', 0)), usable_w_mm = float(_payload_value(payload, 'usable_w_mm', 0)), usable_h_mm = float(_payload_value(payload, 'usable_h_mm', 0)), card_w_mm = float(_payload_value(payload, 'card_w_mm', 1)), card_h_mm = float(_payload_value(payload, 'card_h_mm', 1)), cards_per_page = int(_payload_value(payload, 'cards_per_page', 1)))

    __all__ = [
        'AutoFitLayoutResult',
        'USING_NATIVE_LAYOUT_ENGINE',
        'calculate_a4_autofit']
    return None
except Exception:
    from mkcards.infra.rendering._protected_layout_py import calculate_a4_autofit as _calculate_a4_autofit_impl
    USING_NATIVE_LAYOUT_ENGINE = False
    continue

