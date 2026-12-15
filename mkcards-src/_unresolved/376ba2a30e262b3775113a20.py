# Source Generated with Decompyle++
# File: 376ba2a30e262b3775113a20.pyc (Python 3.12)

from __future__ import annotations
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.views.batches import build_batches_view
from base import HotspotTabSpec
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _build_manage_cards_shell(ctrl = None):
    ring = ft.ProgressRing(width = 22, height = 22, stroke_width = 3)
    return ft.Container(expand = True, padding = 12, alignment = ft.Alignment.TOP_CENTER, content = ft.Column(controls = [
        ft.Row(controls = [
            ft.Icon(ft.Icons.BADGE, size = 18),
            ft.Text(ctrl.t('hotspot_tab_manage_cards'), size = 14, weight = ft.FontWeight.W_700)], spacing = 8, tight = True, alignment = ft.MainAxisAlignment.CENTER),
        ft.Container(margin = ft.Margin.only(top = 12), alignment = ft.Alignment.CENTER, content = ft.Row(controls = [
            ring,
            ft.Text(ctrl.t('loading_data'))], spacing = 8, tight = True, alignment = ft.MainAxisAlignment.CENTER))], spacing = 10, tight = True, horizontal_alignment = ft.CrossAxisAlignment.CENTER))


def _build_manage_cards(ctrl = None):
    pass
# WARNING: Decompyle incomplete

SPEC = HotspotTabSpec(key = 'manage_cards', label_key = 'hotspot_tab_manage_cards', icon = ft.Icons.BADGE, build_content = _build_manage_cards, build_shell = _build_manage_cards_shell)
