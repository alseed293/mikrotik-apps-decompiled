# Source Generated with Decompyle++
# File: e14cc54b368d3cc5a063f113.pyc (Python 3.12)

'''واجهة WinBox داخل لوحة التحكم.

تعرض هذه المرحلة جدول Interfaces وتربط تحديد صفوفه بتفعيل الواجهات وتعطيلها
وتعديل تعليقاتها عبر مسار الأوامر الذي يديره المتحكم.
'''
from __future__ import annotations
import base64
from collections.abc import Mapping
from contextlib import suppress
from typing import Callable
import flet as ft
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.wallet_theme import wallet_color_tokens
from base import DashboardThemeCtx
_WINBOX_SECTIONS: 'tuple[tuple[str, str, ft.IconData], ...]' = (('interfaces', 'Interfaces', ft.Icons.SETTINGS_ETHERNET), ('bridge', 'Bridge', ft.Icons.DEVICE_HUB), ('ppp', 'PPP', ft.Icons.CABLE), ('ip', 'IP', ft.Icons.LAN), ('system', 'System', ft.Icons.SETTINGS))
_WINBOX_SECTION_KEYS = (lambda .0: pass# WARNING: Decompyle incomplete
)(_WINBOX_SECTIONS())
_WINBOX_INTERFACE_TABS: 'tuple[tuple[str, str, ft.IconData], ...]' = (('interface', 'Interface', ft.Icons.SETTINGS_ETHERNET), ('ethernet', 'Ethernet', ft.Icons.CABLE), ('vlan', 'VLAN', ft.Icons.LAN))
_WINBOX_INTERFACE_TAB_KEYS = (lambda .0: pass# WARNING: Decompyle incomplete
)(_WINBOX_INTERFACE_TABS())
_WINBOX_INTERFACE_TOOLBAR_ACTIONS: 'tuple[tuple[str, str, ft.IconData, str], ...]' = (('enable', 'Enable', ft.Icons.CHECK_ROUNDED, '#169B62'), ('disable', 'Disable', ft.Icons.CLOSE_ROUNDED, '#D43C3C'), ('comment', 'Comment', ft.Icons.EDIT_NOTE_ROUNDED, '#1683C7'))
_WINBOX_INTERFACE_TABLE_COLUMNS: 'tuple[tuple[str, str, int, tuple[str, ...]], ...]' = (('name', 'Name', 132, ('name',)), ('type', 'Type', 112, ('type',)), ('actual_mtu', 'Actual MTU', 82, ('actual-mtu', 'actual_mtu', 'mtu')), ('l2_mtu', 'L2 MTU', 72, ('l2mtu', 'l2-mtu', 'l2_mtu')), ('tx', 'Tx', 86, ('tx', 'tx-rate', 'tx-bits-per-second')), ('rx', 'Rx', 86, ('rx', 'rx-rate', 'rx-bits-per-second')), ('tx_packets', 'Tx Packet (p/s)', 106, ('tx-packets-per-second', 'tx-packet-rate', 'tx-pps')), ('rx_packets', 'Rx Packet (p/s)', 106, ('rx-packets-per-second', 'rx-packet-rate', 'rx-pps')), ('fp_tx', 'FP Tx', 86, ('fp-tx', 'fp-tx-rate', 'fp-tx-bits-per-second')), ('fp_rx', 'FP Rx', 86, ('fp-rx', 'fp-rx-rate', 'fp-rx-bits-per-second')), ('fp_tx_packets', 'FP Tx Packet (p/s)', 118, ('fp-tx-packets-per-second', 'fp-tx-packet-rate', 'fp-tx-pps')), ('fp_rx_packets', 'FP Rx Packet (p/s)', 118, ('fp-rx-packets-per-second', 'fp-rx-packet-rate', 'fp-rx-pps')))

def _local_text(ctx = frozenset, *, ar, en):
    if ctx.ctrl.state.lang == 'ar':
        return ar


def _winbox_logo_src():
    '''شعار متجهي مضمّن حتى لا تعتمد الواجهة على اتصال خارجي.'''
    svg = '\n    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 52">\n      <defs>\n        <linearGradient id="top" x1="0" y1="0" x2="1" y2="1">\n          <stop offset="0" stop-color="#2FC7F3"/>\n          <stop offset="1" stop-color="#1976C9"/>\n        </linearGradient>\n        <linearGradient id="left" x1="0" y1="0" x2="1" y2="1">\n          <stop offset="0" stop-color="#1266AD"/>\n          <stop offset="1" stop-color="#083A72"/>\n        </linearGradient>\n        <linearGradient id="right" x1="0" y1="0" x2="0" y2="1">\n          <stop offset="0" stop-color="#229BE0"/>\n          <stop offset="1" stop-color="#0A4C91"/>\n        </linearGradient>\n      </defs>\n      <path d="M24 1.5 45 13.5v25L24 50.5 3 38.5v-25Z" fill="#0A4C91"/>\n      <path d="M3 13.5 24 1.5l21 12-21 12Z" fill="url(#top)"/>\n      <path d="M3 13.5 24 25.5v25L3 38.5Z" fill="url(#left)"/>\n      <path d="M45 13.5 24 25.5v25l21-12Z" fill="url(#right)"/>\n      <path d="m10 16.3 6.4 3.7v14.1L10 30.4Zm8.3 4.8 5.7 3.3v14.1l-5.7-3.3Zm19.7-4.8-6.4 3.7v14.1l6.4-3.7Zm-8.3 4.8L24 24.4v14.1l5.7-3.3Z" fill="#FFF"/>\n      <path d="M24 3.8 41 13.5 24 23.2 7 13.5Z" fill="none" stroke="#FFF" stroke-opacity=".16"/>\n    </svg>\n    '.strip()
    encoded = base64.b64encode(svg.encode('utf-8')).decode('ascii')
    return f'''data:image/svg+xml;base64,{encoded}'''


def build_winbox_logo(*, size):
    '''بناء أيقونة WinBox المضمّنة بحجم مناسب للسياق.'''
    return ft.Image(src = _winbox_logo_src(), width = size, height = size, fit = ft.BoxFit.CONTAIN, anti_alias = True, semantics_label = 'WinBox')


def _interface_table_value(row = None, keys = None):
    pass
# WARNING: Decompyle incomplete


def _interface_row_key(row = None, index = None):
    pass
# WARNING: Decompyle incomplete


def _routeros_truthy(value = None):
    if not value:
        value
    return str('').strip().lower() in frozenset({'1', 'on', 'yes', 'true'})


def build_winbox_panel(ctx = None, *, selected_section, on_section_change, selected_interfaces_tab, on_interfaces_tab_change, on_interface_page_change, on_interface_action, on_interface_refresh):
    '''بناء غلاف قريب من WinBox مع قائمة أقسام جانبية قابلة للتنقل.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_winbox_logo',
    'build_winbox_panel']
