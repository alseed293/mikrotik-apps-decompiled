# Source Generated with Decompyle++
# File: netwatch_devices.pyc (Python 3.12)

'''Named, router-owned device monitoring with explicit passive discovery.

The application configures and reads RouterOS; it never starts a polling loop,
scans a subnet, or sends monitoring data to the MkCards server.
'''
from __future__ import annotations
import base64
import ipaddress
import json
import re
import unicodedata
import uuid
from dataclasses import dataclass, field, replace
from typing import Any, Mapping
from urllib.parse import urlencode
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.netwatch_telegram import NETWATCH_TELEGRAM_COMMENT, NetwatchTelegramConfig, NetwatchTelegramError, _fetch_parameters, _routeros_literal, _row_id, _rows, _seconds, _status, _value, validate_netwatch_telegram_config
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions, extract_routeros_add_result_id
from mkcards.infra.mikrotik.routeros_version import parse_routeros_version
NETWATCH_DEVICES_PREFIX = 'MKCards Netwatch Devices v2:'
MAX_NETWATCH_DEVICES = 64
MAX_DISCOVERED_DEVICES = 500
_ENTRY_RE = re.compile('[0-9a-f]{32}\\Z')
_MAC_RE = re.compile('(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\\Z')
_STATUS_FIELDS = '.id,comment,host,interval,timeout,type,port,status,since,disabled,ignore-initial-up,ignore-initial-down,thr-tcp-conn-time'
_CONFIG_FIELDS = _STATUS_FIELDS + ',up-script,down-script,test-script'
_DISCOVERY_SOURCES = {
    'arp': ('/ip/arp', 'address,mac-address,interface,comment,status,complete,invalid,disabled'),
    'dhcp': ('/ip/dhcp-server/lease', 'address,active-address,mac-address,active-mac-address,host-name,comment,status,server,active-server'),
    'neighbors': ('/ip/neighbor', 'address,address4,address6,identity,mac-address,interface'),
    'hotspot': ('/ip/hotspot/host', 'address,mac-address,authorized,bypassed,server,uptime,bytes-in,bytes-out') }

class NetwatchDeviceError(RuntimeError):
    pass
# WARNING: Decompyle incomplete

NetwatchDeviceConfig = <NODE:12>()

def _invalid(part = None):
    return NetwatchDeviceError(f'''netwatch_devices_{part}_invalid''')


def _label(value = None, *, field_name, maximum, required):
    if not isinstance(value, str):
        raise _invalid(field_name)
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(value()):
        raise _invalid(field_name)
    value = value.strip()
    if required or value or len(value) > maximum:
        raise _invalid(field_name)
    return value


def _host(value = None):
    pass
# WARNING: Decompyle incomplete


def _vlan_pair(vlan_id = None, vlan_interface = None):
    pass
# WARNING: Decompyle incomplete


def validate_netwatch_device_config(config = None):
    if not isinstance(config, NetwatchDeviceConfig):
        raise _invalid('options')
    host = _host(config.host)
    name = _label(config.name, field_name = 'name', maximum = 80, required = True)
    group = _label(config.group, field_name = 'group', maximum = 40)
    (vlan_id, vlan_interface) = _vlan_pair(config.vlan_id, config.vlan_interface)
    if not config.mac_address:
        config.mac_address
    mac = str('').strip().upper().replace('-', ':')
    if not mac and _MAC_RE.fullmatch(mac):
        raise _invalid('mac')
    if not type(config.interval_seconds) is not int:
        if not  <= 60, config.interval_seconds or 60, config.interval_seconds <= 86400:
            raise _invalid('interval')
    raise _invalid('interval')
    if not type(config.timeout_seconds) is not int:
        if not  <= 1, config.timeout_seconds or 1, config.timeout_seconds <= 10:
            raise _invalid('timeout')
    raise _invalid('timeout')
    if config.probe_type not in frozenset({'simple', 'tcp-conn'}):
        raise _invalid('probe')
    if not type(config.port) is not int:
        if not  <= 1, config.port or 1, config.port <= 65535:
            raise _invalid('port')
    raise _invalid('port')
    if (lambda .0: pass# WARNING: Decompyle incomplete
)((config.enabled, config.telegram_enabled, config.notify_up, config.notify_down)()) or config.language not in frozenset({'ar', 'en'}):
        raise _invalid('options')
    if not config.bot_token:
        config.bot_token
    if not config.chat_id:
        config.chat_id
    str('').strip() = str('').strip()
    if config.telegram_enabled:
        
        try:
            legacy = validate_netwatch_telegram_config(NetwatchTelegramConfig(host = host, interval_seconds = config.interval_seconds, bot_token = token, chat_id = chat_id, notify_up = config.notify_up, notify_down = config.notify_down, language = config.language))
            chat_id = legacy.chat_id
            token = legacy.bot_token
            return replace(config, host = host, name = name, group = group, mac_address = mac, bot_token = token, chat_id = chat_id, vlan_id = vlan_id, vlan_interface = vlan_interface)
        except NetwatchTelegramError:
            error = None
            raise NetwatchDeviceError(error.code.replace('netwatch_telegram_', 'netwatch_devices_')), None
            error = None
            del error



def _entry_id(value = None):
    if not (isinstance(value, str) or value != 'legacy') and _ENTRY_RE.fullmatch(value):
        raise _invalid('entry')
    return value


def _comment(entry_id = None, config = None):
    metadata = {
        'n': config.name,
        'g': config.group,
        'm': config.mac_address,
        't': config.telegram_enabled,
        'u': config.notify_up,
        'd': config.notify_down }
# WARNING: Decompyle incomplete


def _comment_value(row = None):
    value = row.get('comment', row.get(b'comment', ''))
    if isinstance(value, bytes):
        return value.decode('utf-8', errors = 'replace')
    if not value:
        value
    return None('')


def _metadata(row = None):
    pass
# WARNING: Decompyle incomplete


def _owned_rows(resource = None):
    pass
# WARNING: Decompyle incomplete


def _find(rows = None, entry_id = None):
    for row in rows:
        if not _metadata(row)['entry_id'] == entry_id:
            continue
        
        return rows, row
    raise NetwatchDeviceError('netwatch_devices_entry_missing')


def _read_exact(resource = None, row = None, *, scripts):
    comment = _comment_value(row)
# WARNING: Decompyle incomplete


def _device(row = None):
    pass
# WARNING: Decompyle incomplete


def list_netwatch_devices(*, router):
    pass
# WARNING: Decompyle incomplete


def _version(session = None):
    
    try:
        rows = _rows(session.resource('/system/resource').call('print', {
            '.proplist': 'version' }))
        version = parse_routeros_version(_value(rows[0], 'version') if rows else '')
        if not version.major:
            version.major
        if not version.minor:
            version.minor
        return (0, 0)
    except Exception:
        return (0, 0)



def _target(row = None):
    if not _value(row, 'type'):
        _value(row, 'type')
    probe = 'simple'
    port = _value(row, 'port')
    
    try:
        host = str(ipaddress.ip_address(_value(row, 'host')))
        if probe == 'tcp-conn' and port.isdecimal():
            return (host, probe, int(port))
        return (None, host, probe)
    except ValueError:
        host = _value(row, 'host')
        continue



def _notification_script(router = None, config = None, event = None):
    legacy = NetwatchTelegramConfig(host = config.host, interval_seconds = config.interval_seconds, bot_token = config.bot_token, chat_id = config.chat_id, notify_up = config.notify_up, notify_down = config.notify_down, language = config.language)
    parameters = _fetch_parameters(router, legacy, event)
    if config.language == 'ar':
        title = 'عاد الوصول إلى الجهاز' if event == 'up' else 'تعذّر الوصول إلى الجهاز'
        if not router.name:
            router.name
        text = f'''MKCards | {title}\nالراوتر: {str('MikroTik')[:128]}\nالجهاز: {config.name}\nالهدف: {config.host}'''
        if config.group:
            text += f'''\nالمجموعة: {config.group}'''
        elif event == 'up':
            pass
        
    title = 'Device unreachable'
    if not router.name:
        router.name
    text = f'''MKCards | {title}\nRouter: {str('MikroTik')[:128]}\nDevice: {config.name}\nTarget: {config.host}'''
    if config.group:
        text += f'''\nGroup: {config.group}'''
    parameters['http-data'] = urlencode({
        'chat_id': config.chat_id,
        'text': text })
# WARNING: Decompyle incomplete


def configure_netwatch_device(*, router, config, entry_id):
    pass
# WARNING: Decompyle incomplete


def set_netwatch_device_enabled(*, router, entry_id, enabled):
    entry_id = _entry_id(entry_id)
    if type(enabled) is not bool:
        raise _invalid('options')
    
    try:
        session = RouterOsApiSession(router = router, options = RouterOsOptions(socket_timeout = 10))
        resource = session.resource('/tool/netwatch')
        row = _read_exact(resource, _find(_owned_rows(resource), entry_id))
        if _status(row)['disabled'] is enabled:
            resource.set(id = _row_id(row), disabled = 'no' if enabled else 'yes')
        result = _device(_read_exact(resource, row))
        if result['disabled'] is enabled:
            raise NetwatchDeviceError('netwatch_devices_configure_failed')
        
        try:
            None(None, None)
            return 
            with None:
                if not None, result:
                    pass
            
            try:
                return None
                
                try:
                    pass
                except NetwatchDeviceError:
                    raise 
                    except Exception:
                        raise NetwatchDeviceError('netwatch_devices_configure_failed'), None






def remove_netwatch_device(*, router, entry_id):
    entry_id = _entry_id(entry_id)
# WARNING: Decompyle incomplete


def _discovered_label(value = None):
    pass
# WARNING: Decompyle incomplete


def _truth(value = None):
    return value.lower() in frozenset({'1', 'yes', 'true'})


def _discovered_device(source = None, row = None):
    if source == 'dhcp' and _value(row, 'status').lower() != 'bound':
        return None
    if source == 'arp':
        if not _truth(_value(row, 'invalid')) and _truth(_value(row, 'disabled')) and _value(row, 'status').lower() in frozenset({'failed', 'incomplete'}) and _value(row, 'complete').lower() in frozenset({'0', 'no', 'false'}) or _value(row, 'mac-address'):
            return None
    addresses = [
        _value(row, 'address')]
    if source == 'dhcp':
        addresses.insert(0, _value(row, 'active-address'))
    elif source == 'neighbors':
        addresses = None[_value(row, 'address6')]
    host = ''
    for address in addresses:
        host = _host(address)
        addresses
    if not host:
        return None
    mac = _value(row, 'mac-address') if not source == 'dhcp' or _value(row, 'active-mac-address') else _value(row, 'mac-address')
    mac = mac.upper().replace('-', ':')
    if not _MAC_RE.fullmatch(mac):
        mac = ''
    if source == 'dhcp':
        if not _value(row, 'comment'):
            _value(row, 'comment')
        name = _value(row, 'host-name')
    elif source == 'neighbors':
        name = _value(row, 'identity')
    else:
        name = _value(row, 'comment')
    if not _discovered_label(name):
        _discovered_label(name)
    if not _value(row, 'interface'):
        _value(row, 'interface')
    device = {
        'host': host,
        'name': host,
        'mac_address': mac,
        'interface': _discovered_label(_value(row, 'server')),
        'sources': [
            source],
        'hotspot_status': '',
        'uptime': '',
        'bytes_in': None,
        'bytes_out': None,
        'mac_addresses': [
            mac] if mac else [],
        'mac_conflict': False }
    device['source_evidence'] = [
        {
            'source': source,
            'name': device['name'],
            'mac_address': mac,
            'interface': device['interface'] }]
    if source == 'hotspot':
        authorized = _value(row, 'authorized')
        bypassed = _value(row, 'bypassed')
        if authorized or bypassed:
            if _truth(authorized):
                pass
            elif _truth(bypassed):
                pass
            
            device['hotspot_status'] = 'unauthorized'
        device['uptime'] = _value(row, 'uptime')
        for destination, key in (('bytes_in', 'bytes-in'), ('bytes_out', 'bytes-out')):
            raw = _value(row, key)
            if not raw.isdecimal():
                continue
            device[destination] = int(raw)
    return device
    except NetwatchDeviceError:
        continue


def _discovery_sources(sources = None):
    if isinstance(sources, (tuple, list)) and sources or (lambda .0: pass# WARNING: Decompyle incomplete
)(sources()):
        raise _invalid('sources')
    return tuple(dict.fromkeys(sources))


def _merge_candidate(current = None, candidate = None, source = None):
    if source not in current['sources']:
        current['sources'].append(source)
    if current['name'] == current['host'] and candidate['name'] != candidate['host']:
        current['name'] = candidate['name']
    mac = candidate['mac_address']
    if mac and mac not in current['mac_addresses']:
        if len(current['mac_addresses']) < 8:
            current['mac_addresses'].append(mac)
        if current['mac_address'] and current['mac_address'] != mac:
            current['mac_conflict'] = True
    if len(current['mac_addresses']) > 1:
        current['mac_conflict'] = True
    if current['mac_conflict']:
        current['mac_address'] = ''
    elif current['mac_address'] and mac:
        current['mac_address'] = mac
    if current['interface'] and candidate['interface']:
        current['interface'] = candidate['interface']
    evidence = candidate['source_evidence'][0]
    if evidence not in current['source_evidence'] and len(current['source_evidence']) < 8:
        current['source_evidence'].append(evidence)
    if source == 'hotspot':
        for key in ('hotspot_status', 'uptime', 'bytes_in', 'bytes_out'):
            current[key] = candidate[key]
        return None


def _discover_in_session(session = None, sources = None, *, accept):
    failed_sources = []
    discovered = { }
    seen = set()
    truncated = False
# WARNING: Decompyle incomplete


def discover_netwatch_devices(*, router, sources):
    sources = _discovery_sources(sources)
    
    try:
        session = RouterOsApiSession(router = router, options = RouterOsOptions(socket_timeout = 10))
        
        try:
            None(None, None)
            return 
            with None:
                if not None, _discover_in_session(session, sources):
                    pass
            
            try:
                return None
                
                try:
                    pass
                except NetwatchDeviceError:
                    raise 
                    except Exception:
                        raise NetwatchDeviceError('netwatch_devices_discovery_failed'), None





_VLAN_FIELDS = '.id,name,vlan-id,interface,disabled,running'
_ADDRESS_FIELDS = 'address,interface,actual-interface,disabled,invalid'
_INTERFACE_STATS_FIELDS = 'name,disabled,running,rx-byte,tx-byte'

def _vlan_definition(row = None):
    raw_id = _value(row, 'vlan-id')
    name = _value(row, 'name')
    if not raw_id.isdecimal():
        return None
    
    try:
        (vlan_id, name) = _vlan_pair(int(raw_id), name)
        running = _value(row, 'running')
        disabled = _value(row, 'disabled')
        if _truth(disabled):
            pass
        elif _truth(running):
            pass
        elif disabled or running:
            pass
        
        status = 'unknown'
        return {
            'name': name,
            'vlan_interface': name,
            'vlan_id': vlan_id,
            'parent_interface': _value(row, 'interface'),
            'status': status,
            'download_bytes': None,
            'upload_bytes': None,
            'addresses': [],
            'networks': [] }
    except NetwatchDeviceError:
        return None



def _selected_vlan(session = None, interface = None):
    rows = _rows(session.resource('/interface/vlan').call('print', {
        '.proplist': _VLAN_FIELDS }, {
        'name': interface }))
# WARNING: Decompyle incomplete


def _local_addresses(session = None, *, ipv6):
    path = '/ipv6/address' if ipv6 else '/ip/address'
    local = set()
    for row in _rows(session.resource(path).call('print', {
        '.proplist': 'address' })):
        local.add(str(ipaddress.ip_interface(_value(row, 'address')).ip))
    return local
    except ValueError:
        continue


def _assert_vlan_target(session = None, config = None):
    
    try:
        vlan = _selected_vlan(session, config.vlan_interface)
        if vlan['vlan_id'] != config.vlan_id:
            raise _invalid('vlan')
        own = _local_addresses(session)
        if ipaddress.ip_address(config.host).version == 6:
            own.update(_local_addresses(session, ipv6 = True))
        if config.host in own:
            raise NetwatchDeviceError('netwatch_devices_vlan_target_local')
        return None
    except NetwatchDeviceError:
        raise 
        except Exception:
            raise NetwatchDeviceError('netwatch_devices_read_failed'), None



def discover_netwatch_vlans(*, router):
    """Read VLAN definitions, local networks and existing byte counters once.

    A running VLAN interface is its RouterOS interface state. It is not a remote
    device's reachability; local addresses are context, never probe suggestions.
    """
    pass
# WARNING: Decompyle incomplete


def discover_netwatch_vlan_devices(*, router, vlan_interface, sources):
    '''Bind candidate devices using exact interface/service evidence, not CIDRs.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'NetwatchDeviceConfig',
    'NetwatchDeviceError',
    'MAX_NETWATCH_DEVICES',
    'MAX_DISCOVERED_DEVICES',
    'validate_netwatch_device_config',
    'list_netwatch_devices',
    'configure_netwatch_device',
    'set_netwatch_device_enabled',
    'remove_netwatch_device',
    'discover_netwatch_devices',
    'discover_netwatch_vlans',
    'discover_netwatch_vlan_devices']
