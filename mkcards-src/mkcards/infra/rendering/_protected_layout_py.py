# Source Generated with Decompyle++
# File: _protected_layout_py.pyc (Python 3.12)

from __future__ import annotations
from mkcards.native.loader_bridge import ProtectedPayloadLoaderBridge, ProtectedPayloadRequest
_LOADER = ProtectedPayloadLoaderBridge()
_REQUEST = ProtectedPayloadRequest(module_id = 'r02', module_name = 'mkcards._protected.r2', fallback_module_name = 'mkcards.infra.rendering._r2_core')

def _impl_module():
    return _LOADER.load_module(_REQUEST)


def calculate_a4_autofit(*, cols, rows, gap_x_mm, gap_y_mm, margin_x_mm, margin_y_mm):
    return _impl_module().calculate_a4_autofit(cols = cols, rows = rows, gap_x_mm = gap_x_mm, gap_y_mm = gap_y_mm, margin_x_mm = margin_x_mm, margin_y_mm = margin_y_mm)

