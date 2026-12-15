# Source Generated with Decompyle++
# File: 28ed73f7010d6916650915dc.pyc (Python 3.12)

from __future__ import annotations
from pathlib import Path
from typing import Any
from mkcards.domain.entities import Batch, Plan, Router, Voucher
from mkcards.native.loader_bridge import ProtectedPayloadLoaderBridge, ProtectedPayloadRequest
_LOADER = ProtectedPayloadLoaderBridge()
_REQUEST = ProtectedPayloadRequest(module_id = 'r01', module_name = 'mkcards._protected.r1', fallback_module_name = 'mkcards.infra.rendering._r1_core')

def _impl_module():
    return _LOADER.load_module(_REQUEST)


def build_protected_render_payload(*, router, plan, batch, vouchers, design, design_name, output_filename, image_dpi):
    return _impl_module().build_protected_render_payload(router = router, plan = plan, batch = batch, vouchers = vouchers, design = design, design_name = design_name, output_filename = output_filename, image_dpi = image_dpi)


def render_batch_pdf_from_payload(*, payload, output_path):
    return _impl_module().render_batch_pdf_from_payload(payload = payload, output_path = output_path)

__all__ = [
    'build_protected_render_payload',
    'render_batch_pdf_from_payload']
