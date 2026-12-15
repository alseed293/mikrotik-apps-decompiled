# Source Generated with Decompyle++
# File: 2130f5bdd6a7a464b05a72e6.pyc (Python 3.12)

'''Presentation for explicit VLAN snapshots; this module performs no router reads.'''
from __future__ import annotations
import ipaddress
from collections.abc import Callable, Mapping, Sequence
from typing import Any
import flet as ft
from mkcards.infra.mikrotik.manual_ping import ManualPingError, normalize_manual_ping_host
from mkcards.ui_flet.wallet_theme import WALLET_READABLE_FONT_FAMILY, WalletColorTokens

def vlan_interface_host_options(row = None):
    """Return actual interface IPs for an explicit choice, not remote devices.

    Only the snapshot's address records supply options. Network prefixes never
    imply a gateway or a device address, and the caller keeps the input empty
    until the user selects an option.
    """
    if not isinstance(row, Mapping):
        return []
    addresses = None.get('addresses')
    if not isinstance(addresses, (list, tuple)):
        return []
    hosts = None()
    for value in addresses:
        if not isinstance(value, str):
            continue
        address = ipaddress.ip_interface(value.strip())
        hosts.add(normalize_manual_ping_host(str(address).split('/', 1)[0]))
    return sorted(hosts, key = (lambda host: (ipaddress.ip_address(host).version, int(ipaddress.ip_address(host)))))
    except (ValueError, ManualPingError):
        continue


def _bytes_text(value = None):
    pass
# WARNING: Decompyle incomplete


def _counter_display(value = None):
    display = _bytes_text(value)
    if display == '—':
        return display
    return f'''{display}⁩'''


def build_netwatch_vlan_report(*, rows, t, tokens, rtl, narrow, row_actions, summary_rows):
    '''Build stat tiles and a VLAN table with caller-owned row actions.

    ``t`` receives ``vlans_*`` suffixes for the Netwatch translation namespace.
    The caller filters and pages ``rows``. ``summary_rows`` can supply the full
    filtered snapshot for counts, without changing which rows are rendered.
    '''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_netwatch_vlan_report',
    'vlan_interface_host_options']
