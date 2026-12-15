# Source Generated with Decompyle++
# File: hotspot_maintenance.pyc (Python 3.12)

'''Select Hotspot maintenance targets without closing the management path.'''
from __future__ import annotations
from dataclasses import dataclass
import ipaddress
import re
from typing import Any

class HotspotMaintenancePreflightError(RuntimeError):
    '''No Hotspot write was attempted because connection evidence was unsafe.'''
    pass


def _text(value = None):
    if isinstance(value, bytes):
        return value.decode('utf-8').strip()
# WARNING: Decompyle incomplete


def _value(row = None, key = None):
    return _text(row.get(key, row.get(key.encode())))


def _ip(value = None):
    
    try:
        return str(ipaddress.ip_address(_text(value).strip('[]')))
    except ValueError:
        return ''



def _local_source(session = None):
    source = _ip(getattr(session, 'local_source_address', None))
    if source:
        return source
    
    try:
        transport = getattr(getattr(session, '_pool', None), 'socket', None)
        raw_socket = getattr(transport, 'socket', transport)
        return _ip(raw_socket.getsockname()[0])
    except Exception:
        return ''



def _rows(session = None, path = None):
    
    try:
        rows = session.resource(path).get()
        if isinstance(rows, list) or (lambda .0: pass# WARNING: Decompyle incomplete
)(rows()):
            raise HotspotMaintenancePreflightError(f'''Invalid connection evidence: {path}''')
        return rows
    except Exception:
        exc = None
        raise HotspotMaintenancePreflightError(f'''Connection evidence unavailable: {path}'''), exc
        exc = None
        del exc



def _disabled(row = None):
    value = _value(row, 'disabled').lower()
    if value in frozenset({'1', 'on', 'yes', 'true'}):
        return True
    if value in frozenset({'0', 'no', 'off', 'false'}):
        return False
    raise HotspotMaintenancePreflightError('Missing or invalid Hotspot state')


def _server_id(row = None):
    if not _value(row, '.id'):
        _value(row, '.id')
    server_id = _value(row, 'id')
    if not re.fullmatch('\\*[0-9A-Fa-f]+', server_id):
        raise HotspotMaintenancePreflightError('Invalid Hotspot internal ID')
    return server_id.upper()


def _lan_interfaces(session = None):
    pass
# WARNING: Decompyle incomplete

HotspotDisablePlan = <NODE:12>()

def build_hotspot_disable_plan(session = None, *, router):
    """Use router-observed API peers to distinguish local and remote access.

    A remote peer outside the router's connected networks needs no exception.
    Socket addresses are additional protection; they are not evidence of remote
    access because upstream NAT can change them before they reach the router.
    """
    pass
# WARNING: Decompyle incomplete

