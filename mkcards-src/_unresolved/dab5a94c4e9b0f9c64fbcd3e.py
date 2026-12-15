# Source Generated with Decompyle++
# File: dab5a94c4e9b0f9c64fbcd3e.pyc (Python 3.12)

from __future__ import annotations
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.views.plans import build_plans_view
from base import HotspotTabSpec
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _build_manage_plans(ctrl = None):
    return build_plans_view(ctrl, allowed_plan_modes = {
        AuthMode.HOTSPOT_LOCAL})

SPEC = HotspotTabSpec(key = 'manage_plans', label_key = 'hotspot_tab_manage_plans', icon = ft.Icons.LIST_ALT, build_content = _build_manage_plans)
