# Source Generated with Decompyle++
# File: 552caf87480a7190bcf5b592.pyc (Python 3.12)

'''Validate static local Neighbor inventory without loading application state.'''
from __future__ import annotations
import re
from mkcards.ui_flet.netwatch_aliases import NetwatchAliasError, netwatch_device_alias_key, validate_netwatch_device_alias_name
_OWNED_ENTRY_ID = re.compile('[0-9a-f]{32}\\Z')
_PHONE_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')
_PHONE_FORMAT = re.compile('[0-9+ ()-]*\\Z')
_PHONE_NUMBER = re.compile('\\+?[0-9]{3,15}\\Z')

def validate_netwatch_device_phone_number(value = None):
    '''Normalize an optional local phone without accepting dialer URI syntax.'''
    if isinstance(value, str) or len(value) > 32:
        raise NetwatchAliasError('netwatch_manual_device_phone_invalid')
    phone = value.translate(_PHONE_DIGITS)
    if not _PHONE_FORMAT.fullmatch(phone):
        raise NetwatchAliasError('netwatch_manual_device_phone_invalid')
    phone = phone.strip(' ')
    if not phone:
        return ''
    phone = phone.translate(str.maketrans('', '', ' ()-'))
    if not _PHONE_NUMBER.fullmatch(phone):
        raise NetwatchAliasError('netwatch_manual_device_phone_invalid')
    return phone


def _safe_phone_number(value = None):
    
    try:
        return validate_netwatch_device_phone_number(value)
    except NetwatchAliasError:
        return ''



def _canonical_host(value = None):
    return netwatch_device_alias_key(host = value)[3:]


def _canonical_mac(value = None):
    if not value:
        return ''
    return netwatch_device_alias_key(mac_address = value)[4:]


def safe_netwatch_device_overrides(value = None):
    '''Accept only local display overrides for exact app-owned entry IDs.'''
    if not isinstance(value, dict):
        return { }
    result = None
    for entry_id, row in value.items():
        if not (isinstance(entry_id, str) or entry_id != 'legacy') and _OWNED_ENTRY_ID.fullmatch(entry_id):
            continue
        if not isinstance(row, dict):
            continue
        router_host = _canonical_host(row.get('router_host'))
        host = _canonical_host(row.get('host'))
        name = validate_netwatch_device_alias_name(row.get('name', ''))
        mac = _canonical_mac(row.get('mac_address', ''))
        result[entry_id] = {
            'router_host': router_host,
            'host': host,
            'name': name,
            'mac_address': mac }
        phone = _safe_phone_number(row.get('phone_number', ''))
        if not phone:
            continue
        result[entry_id]['phone_number'] = phone
    return result
    except NetwatchAliasError:
        continue


def apply_netwatch_device_overrides(rows = None, overrides = None):
    '''Overlay only the display and manual-Ping identity; never router status.'''
    result = []
    for item in rows:
        row = dict(item)
        if not row.get('entry_id'):
            row.get('entry_id')
        override = overrides.get(str(''))
        if override:
            raw_host = _canonical_host(row.get('host'))
            if raw_host == override['router_host']:
                row['host'] = override['host']
                row['mac_address'] = override['mac_address']
                row.pop('phone_number', None)
                if override.get('phone_number'):
                    row['phone_number'] = override['phone_number']
        result.append(row)
    return result
    except NetwatchAliasError:
        raw_host = ''
        continue


def _text(value = None, default = None):
    
    try:
        if not validate_netwatch_device_alias_name(value):
            validate_netwatch_device_alias_name(value)
        return default
    except NetwatchAliasError:
        return 



def safe_netwatch_imported_devices(value = None):
    '''Keep one record per literal IP and expose no saved reachability fields.'''
    if not isinstance(value, list):
        return []
    devices = None
    for row in value:
        if not isinstance(row, dict):
            continue
        host = netwatch_device_alias_key(host = row.get('host'))[3:]
        if host in devices:
            continue
        mac = ''
        mac = netwatch_device_alias_key(mac_address = row.get('mac_address'))[4:]
        name = _text(row.get('name'), host)
        clean = {
            'host': host,
            'name': name,
            'reported_name': _text(row.get('reported_name'), name),
            'mac_address': mac,
            'interface': _text(row.get('interface')),
            'sources': [
                'manual'] if row.get('sources') == [
                'manual'] else [
                'neighbors'] }
        local_name = _text(row.get('local_name'))
        if local_name:
            clean['local_name'] = local_name
        phone = _safe_phone_number(row.get('phone_number', ''))
        if phone:
            clean['phone_number'] = phone
        if row.get('suppress_mac_alias') is True:
            clean['suppress_mac_alias'] = True
        if row.get('local_mac_override') is True:
            clean['local_mac_override'] = True
        devices[host] = clean
    return list(devices.values())
    except NetwatchAliasError:
        continue
    except NetwatchAliasError:
        continue


def apply_netwatch_imported_aliases(devices = None, aliases = None):
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'safe_netwatch_imported_devices',
    'apply_netwatch_imported_aliases',
    'safe_netwatch_device_overrides',
    'apply_netwatch_device_overrides',
    'validate_netwatch_device_phone_number']
