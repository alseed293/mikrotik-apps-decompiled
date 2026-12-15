# Source Generated with Decompyle++
# File: netwatch_neighbor_entry.pyc (Python 3.12)

'''Pure display and form-prefill helpers for existing Neighbor snapshots.'''
from __future__ import annotations
import ipaddress
from collections.abc import Mapping
from mkcards.ui_flet.netwatch_aliases import NetwatchAliasError, netwatch_device_alias_key

def neighbor_monitoring_prefill(row = None):
    '''Copy reported identity fields without inferring an IP or VLAN.'''
    pass
# WARNING: Decompyle incomplete


def neighbor_display_identity(row = None, aliases = None):
    '''Apply a local alias to the displayed identity without changing a row.'''
    if aliases:
        prefill = neighbor_monitoring_prefill(row)
        for host, mac in ((prefill['host'], ''), ('', prefill['mac_address'])):
            key = netwatch_device_alias_key(host, mac)
            alias = aliases.get(key)
            if isinstance(alias, str) and alias.strip():
                
                return ((prefill['host'], ''), ('', prefill['mac_address'])), alias
    if not row.get('identity'):
        row.get('identity')
    return str('-')
    except NetwatchAliasError:
        continue

__all__ = [
    'neighbor_monitoring_prefill',
    'neighbor_display_identity']
