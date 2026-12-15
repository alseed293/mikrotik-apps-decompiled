# Source Generated with Decompyle++
# File: text_encoding.pyc (Python 3.12)

'''Block a User Manager session MAC through RouterOS Hotspot IP bindings.'''
from __future__ import annotations
import re
from contextlib import suppress
from dataclasses import dataclass
from typing import Mapping
from mkcards.infra.text_encoding import decode_legacy_text

class HotspotSessionServerNotFoundError(ValueError):
    '''Raised when a device-only block cannot resolve the session Hotspot server.'''
    pass

HotspotMacBlockResult = <NODE:12>()
HotspotIpBindingRow = <NODE:12>()
_MAC_HEX_RE = re.compile('^[0-9A-F]{12}$')

def normalize_mac_address(value = None):
    pass
# WARNING: Decompyle incomplete


def _rows(value = None):
    pass
# WARNING: Decompyle incomplete


def _text(row = None, *keys):
    for key in keys:
        value = row.get(key)
        if not decode_legacy_text(value):
            decode_legacy_text(value)
        text = str('').strip()
        if not text:
            continue
        
        return keys, text
    return ''


def _same_mac(value = None, expected = None):
    suppress(ValueError)
    None(None, None)
    return 
    with None:
        if not None, normalize_mac_address(value) == expected:
            pass
    return False


def _as_bool(value = None):
    if not value:
        value
    return str('').strip().casefold() in frozenset({'1', 'on', 'yes', 'true'})


def list_hotspot_ip_bindings(session = None):
    rows = []
    for row in _rows(session.resource('/ip/hotspot/ip-binding').get()):
        remote_id = _text(row, '.id', 'id')
        if not remote_id:
            continue
        if not _text(row, 'server'):
            _text(row, 'server')
        if not _text(row, 'type'):
            _text(row, 'type')
        rows.append(HotspotIpBindingRow(remote_id = remote_id, address = _text(row, 'address'), mac_address = _text(row, 'mac-address', 'mac'), server = 'all', to_address = _text(row, 'to-address'), binding_type = 'regular', comment = _text(row, 'comment'), disabled = _as_bool(row.get('disabled')), dynamic = _as_bool(row.get('dynamic'))))
    return rows


def list_hotspot_server_names(session = None):
    pass
# WARNING: Decompyle incomplete


def add_hotspot_ip_binding(session = None, *, address, mac_address, server, to_address, binding_type, comment, disabled):
    if not mac_address:
        mac_address
    mac_text = str('').strip()
    if mac_text:
        mac_text = normalize_mac_address(mac_text)
    if not server:
        server
    if not str('all').strip():
        str('all').strip()
    if not binding_type:
        binding_type
    if not str('regular').strip().casefold():
        str('regular').strip().casefold()
    payload = {
        'server': 'all',
        'type': 'regular',
        'disabled': 'yes' if disabled else 'no' }
    if not address:
        address
    if not to_address:
        to_address
    if not comment:
        comment
    optional_values = {
        'address': str('').strip(),
        'mac-address': mac_text,
        'to-address': str('').strip(),
        'comment': str('').strip() }
# WARNING: Decompyle incomplete


def set_hotspot_ip_binding_enabled(session = None, *, remote_id, enabled):
    if not remote_id:
        remote_id
    binding_id = str('').strip()
    if not binding_id:
        raise ValueError('ip_binding_selection_required')
    resource = session.resource('/ip/hotspot/ip-binding')
    
    try:
        resource.set(id = binding_id, disabled = 'no' if enabled else 'yes')
        return None
    except Exception:
        resource.set(numbers = binding_id, disabled = 'no' if enabled else 'yes')
        return None



def update_hotspot_ip_binding(session = None, *, remote_id, address, mac_address, server, to_address, binding_type, comment):
    if not remote_id:
        remote_id
    binding_id = str('').strip()
    if not binding_id:
        raise ValueError('ip_binding_selection_required')
    if not mac_address:
        mac_address
    mac_text = str('').strip()
    if mac_text:
        mac_text = normalize_mac_address(mac_text)
    if not server:
        server
    if not str('all').strip():
        str('all').strip()
    if not binding_type:
        binding_type
    if not str('regular').strip().casefold():
        str('regular').strip().casefold()
    if not comment:
        comment
    payload = {
        'server': 'all',
        'type': 'regular',
        'comment': str('').strip() }
# WARNING: Decompyle incomplete


def remove_hotspot_ip_binding(session = None, *, remote_id):
    if not remote_id:
        remote_id
    binding_id = str('').strip()
    if not binding_id:
        raise ValueError('ip_binding_selection_required')
    resource = session.resource('/ip/hotspot/ip-binding')
    
    try:
        resource.remove(id = binding_id)
        return None
    except Exception:
        resource.remove(numbers = binding_id)
        return None



def _resolve_session_server(session = None, *, active_rows, mac_address, username, address, nas_port_id):
    pass
# WARNING: Decompyle incomplete


def block_hotspot_session_mac(session = None, *, mac_address, username, address, nas_port_id, block_reason, network_wide):
    '''Create an idempotent blocked IP binding and disconnect matching active sessions.'''
    normalized_mac = normalize_mac_address(mac_address)
    if not username:
        username
    username_text = str('').strip()
    if not address:
        address
    address_text = str('').strip()
    if not nas_port_id:
        nas_port_id
    nas_port_text = str('').strip()
    if not block_reason:
        block_reason
    reason_text = ' '.join(str('').strip().split())
    active_resource = session.resource('/ip/hotspot/active')
    active_rows = _rows(active_resource.get())
    target_server = 'all' if network_wide else _resolve_session_server(session, active_rows = active_rows, mac_address = normalized_mac, username = username_text, address = address_text, nas_port_id = nas_port_text)
    bindings = session.resource('/ip/hotspot/ip-binding')
    binding_rows = _rows(bindings.get())
    matching_blocked = None
    matching_exact = None
    for row in binding_rows:
        if not row.get('mac-address'):
            row.get('mac-address')
        if not _same_mac(row.get('mac'), normalized_mac):
            continue
        if not _text(row, 'server'):
            _text(row, 'server')
        row_server = 'all'
        row_type = _text(row, 'type').casefold()
        if not row_server == target_server:
            row_server == target_server
            if not network_wide:
                not network_wide
        covers_scope = row_server == 'all'
        if covers_scope and row_type == 'blocked':
            matching_blocked = row
            binding_rows
        elif not row_server == target_server:
            continue
        matching_exact = row
    created = False
    updated_existing = False
    comment = 'MKCards: User Manager MAC block'
    if username_text:
        comment += f''' | user={username_text}'''
    if reason_text:
        comment += f''' | reason={reason_text}'''
# WARNING: Decompyle incomplete

