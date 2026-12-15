# Source Generated with Decompyle++
# File: netwatch_aliases.pyc (Python 3.12)

'''Pure local alias validation; no application bootstrap or router access.'''
from __future__ import annotations
import ipaddress
import re
import unicodedata
_MAC_RE = re.compile('(?:[0-9A-F]{2}:){5}[0-9A-F]{2}\\Z')

class NetwatchAliasError(RuntimeError):
    pass
# WARNING: Decompyle incomplete


def netwatch_device_alias_key(host = None, mac_address = None):
    '''Prefer a device MAC so its local label survives an IP address change.'''
    pass
# WARNING: Decompyle incomplete


def validate_netwatch_device_alias_name(name = None):
    if isinstance(name, str) or (lambda .0: pass# WARNING: Decompyle incomplete
)(name()):
        raise NetwatchAliasError('netwatch_monitor_alias_name_invalid')
    clean = name.strip()
    if len(clean) > 80:
        raise NetwatchAliasError('netwatch_monitor_alias_name_invalid')
    return clean


def safe_netwatch_device_aliases(value = None):
    '''Expose only canonical identity keys and valid nonempty local labels.'''
    if not isinstance(value, dict):
        return { }
    result = None
    for key, name in value.items():
        if not isinstance(key, str):
            continue
        (prefix, separator, identity) = key.partition(':')
        if separator or prefix not in frozenset({'ip', 'mac'}):
            continue
        canonical = netwatch_device_alias_key(identity if prefix == 'ip' else '', identity if prefix == 'mac' else '')
        clean = validate_netwatch_device_alias_name(name)
        if not key == canonical:
            continue
        if not clean:
            continue
        result[key] = clean
    return result
    except NetwatchAliasError:
        continue

__all__ = [
    'NetwatchAliasError',
    'netwatch_device_alias_key',
    'validate_netwatch_device_alias_name',
    'safe_netwatch_device_aliases']
