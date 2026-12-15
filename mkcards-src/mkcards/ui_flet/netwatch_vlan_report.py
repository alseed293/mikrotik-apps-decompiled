# Source Generated with Decompyle++
# File: netwatch_vlan_report.pyc (Python 3.12)

'''Manual, on-demand router reachability checks and local device inventory.'''
from __future__ import annotations
import asyncio
import ipaddress
import time
from contextlib import suppress
from datetime import datetime, timedelta, timezone
from typing import TYPE_CHECKING
import flet as ft
from mkcards.infra.mikrotik.manual_ping import MANUAL_PING_INTERVAL, ManualPingError, normalize_manual_ping_host
from mkcards.ui_flet.business_feature_controls import ensure_business_feature_allowed_ui
from mkcards.ui_flet.dialogs_netwatch_telegram import _SAFE_ERROR_CODES
from mkcards.ui_flet.netwatch_vlan_report import build_netwatch_vlan_report, vlan_interface_host_options
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, SPACING_SM, SPACING_MD, wallet_color_tokens, wallet_text_style
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_PAGE_SIZE = 20
_SOURCES = ('arp', 'dhcp', 'neighbors', 'hotspot')
_PING_PROGRESS_UPDATE_SECONDS = 0.1
_PING_REPLY_FAILURE_REASONS = frozenset({
    'timeout',
    'filtered',
    'no_reply',
    'no_route',
    'unreachable',
    'mtu_exceeded',
    'ttl_exceeded'})

def _device_ip_sort_key(row):
    '''Sort addresses numerically: IPv4, IPv6, then incomplete old records.'''
    if not row.get('host'):
        row.get('host')
    host = str('').strip()
    
    try:
        address = ipaddress.ip_address(host)
        return (0 if address.version == 4 else 1, int(address), host.casefold())
    except ValueError:
        return 


_MONITOR_ERROR_CODES = (lambda .0: pass# WARNING: Decompyle incomplete
)(('host_invalid', 'name_invalid', 'group_invalid', 'mac_invalid', 'interval_invalid', 'timeout_invalid', 'port_invalid', 'probe_invalid', 'options_invalid', 'entry_invalid', 'sources_invalid', 'read_failed', 'configure_failed', 'remove_failed', 'discovery_failed', 'duplicate', 'duplicate_target', 'limit_reached', 'entry_missing', 'probe_unsupported', 'ipv6_unsupported', 'token_invalid', 'chat_invalid', 'vlan_invalid', 'vlan_missing', 'vlan_target_local')()) | {
    'netwatch_manual_device_missing',
    'netwatch_manual_disable_failed',
    'netwatch_manual_disable_partial',
    'netwatch_manual_ping_read_failed',
    'netwatch_manual_ping_host_invalid',
    'netwatch_manual_ping_limit_reached',
    'netwatch_manual_ping_result_invalid',
    'netwatch_monitor_alias_name_invalid',
    'netwatch_manual_device_limit_reached',
    'netwatch_manual_device_phone_invalid',
    'netwatch_manual_device_duplicate_host',
    'netwatch_monitoring_local_save_failed',
    'netwatch_manual_ping_arguments_invalid',
    'netwatch_manual_ping_connection_failed',
    'netwatch_manual_ping_permission_denied',
    'netwatch_monitor_alias_identity_invalid',
    'netwatch_manual_ping_command_unsupported'}

def open_netwatch_monitoring_dialog(ctrl = None, *, router_id, prefill, local_alias, on_alias_saved):
    '''Open the locally cached inventory without contacting the router.'''
    pass
# WARNING: Decompyle incomplete


def build_netwatch_monitoring_page(ctrl = None, *, router_id, on_close, prefill, local_alias, on_alias_saved):
    '''Create a full-width monitoring leaf for the MikroTik management page.

    The caller retains the manager while the leaf is mounted so filtering,
    scroll position, and in-flight manual checks survive dashboard rebuilds.
    '''
    pass
# WARNING: Decompyle incomplete


class _MonitoringDialog:
    
    def __init__(self, ctrl, router_id, router, context, settings = None, cached = {
        'imported': None,
        'as_page': False,
        'on_close': None }, *, imported, as_page, on_close):
        self.ctrl = ctrl
        self.as_page = bool(as_page)
        self.on_close = on_close
        self._page_close_notified = False
        self.router_id = router_id
        self.router = router
        self.context = context
        self.settings = dict(settings)
        if not cached:
            cached
    # WARNING: Decompyle incomplete

    
    def t(self, suffix):
        return self.ctrl.t(f'''netwatch_monitor_{suffix}''')

    
    def _update(self):
        if not self.closed:
            suppress(Exception)
            self.page_root if self.as_page else self.dialog.update()
            None(None, None)
            return None
        return None
        with None:
            if not None:
                pass

    
    def _remember_scroll(self, event):
        
        try:
            pixels = float(event.pixels)
            if pixels == pixels:
                if pixels >= 0:
                    self.scroll_pixels = pixels
                    return None
                return None
            return None
        except (AttributeError, TypeError, ValueError):
            return None


    
    def _clear_token(self):
        self.token_draft = ''
        token = self.fields.get('token')
    # WARNING: Decompyle incomplete

    
    def _current(self):
        if self.closed:
            return False
        if self.ctrl._netwatch_telegram_session_context() == self.context:
            return True
        self._clear_token()
        self.closed = True
        self.busy = False
        self.body.disabled = True
        self.overview_footer.disabled = True
        self.progress.visible = False
        for control in self.controls:
            if hasattr(control, '_frozen'):
                continue
            control.disabled = True
        self.close_button.disabled = False
        self._message('netwatch_telegram_authorization_failed', error = True, literal = True)
        suppress(Exception)
        self.page_root if self.as_page else self.dialog.update()
        None(None, None)
        return False
        with None:
            if not None:
                pass
        return False

    
    def _message(self = None, key = {
        'error': False,
        'literal': False }, *, error, literal):
        self.feedback.value = self.ctrl.t(key) if literal else self.t(key)
    # WARNING: Decompyle incomplete

    
    def _show_error(self, exception):
        resolver = getattr(self.ctrl, '_business_policy_error_from_exception', None)
        policy = resolver(exception) if callable(resolver) else None
    # WARNING: Decompyle incomplete

    
    def _set_busy(self, value):
        self.busy = value
        self.body.disabled = value
        self.overview_footer.disabled = value
        self.progress.visible = value
        self.progress_text.value = self.t('working') if value else ''
    # WARNING: Decompyle incomplete

    
    async def _run(self, operation, success = None, message = {
        'allow_close': False }, *, allow_close):
        pass
    # WARNING: Decompyle incomplete

    
    def _button(self, key, label = None, callback = {
        'icon': None,
        'primary': False,
        'danger': False }, *, icon, primary, danger):
        if danger:
            pass
        elif primary:
            pass
        
        if primary:
            pass
        elif danger:
            pass
        
        style = self.tokens.primary(shape = self.tokens.primary, color = ft.Colors.with_opacity(0.06, self.tokens.error), bgcolor = None, padding = ft.Padding.symmetric(horizontal = 12, vertical = 0))
        if primary:
            pass
        elif danger:
            pass
        
        cls = ft.OutlinedButton
        button = cls(key = f'''netwatch_monitor_{key}''', content = self.t(label), icon = icon, height = 44, style = style, on_click = callback)
        self.controls.append(button)
        return button

    
    def _field(self, name, label, value = ('',), **kwargs):
        if name in frozenset({'search', 'vlan_search', 'discovery_search'}) and name in self.retained_fields:
            field = self.retained_fields[name]
            if not value:
                value
            field.value = str('')
            self.fields[name] = field
            self.controls.append(field)
            return field
        if None == 'search':
            kwargs.setdefault('hint_text', self.t(label))
            kwargs.setdefault('text_align', ft.TextAlign.RIGHT if self.rtl else ft.TextAlign.LEFT)
        if not value:
            value
    # WARNING: Decompyle incomplete

    
    def _icon_button(self, key, label, icon = None, callback = {
        'danger': False }, *, danger):
        color = self.tokens.error if danger else self.tokens.primary
        button = ft.IconButton(key = f'''netwatch_monitor_{key}''', tooltip = self.t(label), icon = ft.Icon(icon, color = color, size = 20, semantics_label = self.t(label)), icon_color = color, icon_size = 20, width = 44, height = 44, bgcolor = ft.Colors.with_opacity(0.07, color), on_click = callback)
        self.controls.append(button)
        return button

    
    def _select(self, key, label, value, options, callback = (None,)):
        pass
    # WARNING: Decompyle incomplete

    
    def _switch(self, key, label, value):
        switch = ft.Switch(key = f'''netwatch_monitor_{key}''', label = self.t(label), value = bool(value), active_color = self.tokens.primary)
        self.fields[key] = switch
        self.controls.append(switch)
        return switch

    
    def _note(self, key, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def _surface(self, controls):
        return ft.Container(padding = 14, border_radius = 16, bgcolor = self.tokens.surface, border = ft.Border.all(1, self.tokens.border), content = ft.Column(spacing = 12, horizontal_alignment = ft.CrossAxisAlignment.STRETCH, controls = controls))

    
    def _heading(self = None, title = (None,), hint = {
        'icon': None }, *, icon):
        labels = [
            ft.Text(self.t(title), size = 15, weight = ft.FontWeight.W_700, color = self.tokens.text_primary, text_align = ft.TextAlign.RIGHT if self.rtl else ft.TextAlign.LEFT)]
        if hint:
            labels.append(self._note(hint))
        return ft.Row(spacing = 10, rtl = self.rtl, vertical_alignment = ft.CrossAxisAlignment.START, controls = ft.CrossAxisAlignment.START[ft.Column(expand = True, tight = True, spacing = 4, horizontal_alignment = ft.CrossAxisAlignment.STRETCH, controls = labels)])

    
    def _chip(self = None, label = {
        'color': None,
        'icon': None,
        'tooltip': None }, *, color, icon, tooltip):
        if not color:
            color
        color = self.tokens.text_secondary
        return ft.Container(padding = ft.Padding.symmetric(horizontal = 9, vertical = 6), border_radius = 10, tooltip = tooltip, bgcolor = ft.Colors.with_opacity(0.09, color), content = ft.Row(tight = True, spacing = 5, controls = 5[ft.Text(label, size = 11, weight = ft.FontWeight.W_600, color = color)]))

    
    def _grid(self = None, controls = {
        'compact': False }, *, compact):
        pass
    # WARNING: Decompyle incomplete

    
    def _technical_value(self = None, value = {
        'size': 12,
        'color': None }, *, size, color):
        text = str(value)
        if not color:
            color
        return ft.Container(rtl = False, content = ft.Text(text, size = size, color = self.tokens.text_secondary, selectable = True, tooltip = text, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS, text_align = ft.TextAlign.RIGHT if self.rtl else ft.TextAlign.LEFT))

    
    def _navigate(self, panel):
        if not self.busy or self._current():
            return None
        self._clear_token()
        if panel != self.panel:
            if panel == 'overview':
                self.panel_history.clear()
            else:
                self.panel_history.append(self.panel)
        self.panel = panel
        self.pending_delete = None
        self.feedback_panel.visible = False
        self._render()

    
    def handle_back(self):
        '''Consume the current overlay or one local navigation step.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _render(self):
        pass
    # WARNING: Decompyle incomplete

    
    def _vlans_panel(self):
        pass
    # WARNING: Decompyle incomplete

    
    def _search_vlans(self, event):
        if not self.busy or self._current():
            return None
        if not event.control.value:
            event.control.value
        self.vlan_query = str('')
        self.vlan_page = 0
        self._render()

    
    async def _refresh_vlans(self, _event = (None,)):
        pass
    # WARNING: Decompyle incomplete

    
    def _open_vlan_devices(self, row):
        if not self.busy or self._current():
            return None
        self.discovery_vlan = dict(row)
        self.discovery = None
        self.discovery_query = ''
        self.discovery_page = 0
        self._navigate('discovery')

    
    def _add_vlan_target(self, row):
        if not row.get('name'):
            row.get('name')
        if not row.get('vlan_interface'):
            row.get('vlan_interface')
            if not row.get('name'):
                row.get('name')
        self._edit({
            'name': str(''),
            'vlan_id': row.get('vlan_id'),
            'vlan_interface': str(''),
            'vlan_addresses': list([]) if isinstance(row.get('addresses'), (list, tuple)) else [] })

    
    def _open_all_devices(self):
        if not self.busy or self._current():
            return None
        self.discovery_vlan = None
        self.discovery = None
        self.discovery_query = ''
        self.discovery_page = 0
        self._navigate('discovery')

    
    def _state(self, row):
        if not row.get('host'):
            row.get('host')
        if not self.ping_results.get(str('')):
            self.ping_results.get(str(''))
        result = { }
        if not result.get('status'):
            result.get('status')
        status = str('unknown').lower()
        if status in frozenset({'up', 'down', 'error'}):
            return status

    
    def _status_badge(self, row):
        state = self._state(row)
        color = {
            'up': self.tokens.success,
            'down': self.tokens.error,
            'error': self.tokens.warning,
            'unknown': self.tokens.text_secondary }[state]
        icon = {
            'up': ft.Icons.CHECK_CIRCLE_OUTLINE,
            'down': ft.Icons.ERROR_OUTLINE,
            'error': ft.Icons.WARNING_AMBER_OUTLINED,
            'unknown': ft.Icons.NOT_STARTED_OUTLINED }[state]
        label = self.t('manual_state_' + state)
        return self._chip(label, color = color, icon = icon)

    
    def _overview_rows(self):
        rows = { }
    # WARNING: Decompyle incomplete

    
    async def _import_devices(self, _event = (None,)):
        pass
    # WARNING: Decompyle incomplete

    
    def _record_ping(self, result):
        if not isinstance(result, dict):
            return None
        if not result.get('host'):
            result.get('host')
        host = str('')
        if host:
            self.ping_results[host] = dict(result)
            self.observed_at = datetime.now(timezone(timedelta(hours = 3))).strftime('%H:%M:%S')
            return None

    
    async def _ping_one(self, host):
        pass
    # WARNING: Decompyle incomplete

    
    def _show_ping_progress(self, completed, total):
        pass
    # WARNING: Decompyle incomplete

    
    def _cancel_ping_progress_timer(self):
        timer = self._ping_all_progress_timer
        self._ping_all_progress_timer = None
    # WARNING: Decompyle incomplete

    
    def _flush_ping_progress(self, dialog):
        self._ping_all_progress_timer = None
        if self.ping_all_dialog is dialog:
            if self.ping_all_stage in frozenset({'running', 'stopping'}):
                if self._current():
                    self._paint_ping_all_dialog()
                    return None
                return None
            return None

    
    def _confirm_ping_all(self, _event = (None,)):
        pass
    # WARNING: Decompyle incomplete

    
    def _dismiss_ping_all_dialog(self, dialog):
        if self.ping_all_dialog is dialog:
            self._cancel_ping_progress_timer()
            self._ping_all_progress_controls = None
            if self.ping_all_stage in frozenset({'running', 'stopping'}):
                self.ping_all_cancel_requested = True
            self.ping_all_dialog = None
            self.ping_all_stage = 'closed'
            return None

    
    def _close_ping_all_dialog(self, dialog):
        if self.ping_all_dialog is not dialog or self.ping_all_stage in frozenset({'running', 'stopping'}):
            return None
        self._cancel_ping_progress_timer()
        self._ping_all_progress_controls = None
        self.ping_all_dialog = None
        self.ping_all_stage = 'closed'
        suppress(Exception)
        self.ctrl.page.pop_dialog()
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _stop_ping_all(self, dialog):
        if self.ping_all_dialog is not dialog or self.ping_all_stage != 'running':
            return None
        self.ping_all_cancel_requested = True
        self.ping_all_stage = 'stopping'
        self._paint_ping_all_dialog()

    
    def _paint_ping_all_dialog(self = None, *, report, error):
        pass
    # WARNING: Decompyle incomplete

    
    def _ping_all_authorization_failed(self):
        self.ping_all_cancel_requested = True
    # WARNING: Decompyle incomplete

    
    async def _ping_all(self, _event = (None,)):
        pass
    # WARNING: Decompyle incomplete

    
    def _overview(self):
        pass
    # WARNING: Decompyle incomplete

    
    def _device_list_control(self, cards, empty):
        if not self.narrow or cards:
            if not cards:
                cards
            return ft.Column(key = 'netwatch_monitor_device_list', spacing = SPACING_SM, horizontal_alignment = ft.CrossAxisAlignment.STRETCH, controls = [
                empty])
    # WARNING: Decompyle incomplete

    
    def _overview_information(self, display_rows):
        pass
    # WARNING: Decompyle incomplete

    
    def _device_list_heading(self, count):
