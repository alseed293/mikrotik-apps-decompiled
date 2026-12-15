# Source Generated with Decompyle++
# File: usermanager_device_reports.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import math
from contextlib import suppress
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING
import flet as ft
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from mkcards.infra.rendering.reportlab_renderer import ReportlabCardRenderer
from mkcards.ui_flet.button_loading import run_with_button_loading
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.views.pagination_controls import build_fixed_table_pagination_footer
from mkcards.ui_flet.wallet_theme import readable_text_on, wallet_color_tokens, wallet_soft_shadow
if TYPE_CHECKING:
    from mkcards.domain.entities import Router
    from mkcards.ui_flet.controller import AppController, RouterVlanReportRow
_DEVICE_REPORTS_PAGE_SIZE = 20

def _fmt_bps(value = None):
    pass
# WARNING: Decompyle incomplete


def _traffic_total(row = None):
    '''Return the combined download + upload value and its display unit.'''
    pass
# WARNING: Decompyle incomplete


def _ordered_report_rows(rows = None, *, descending):
    '''Sort by combined traffic while keeping rows without traffic at the end.'''
    with_traffic = []
    without_traffic = []
# WARNING: Decompyle incomplete


def build_usermanager_device_reports_view(ctrl = None):
    '''تبويب تقارير الفيلانات: عرض VLAN من MikroTik مع حالة الواجهة وحركة المرور.'''
    pass
# WARNING: Decompyle incomplete

