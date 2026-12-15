# Source Generated with Decompyle++
# File: cloud_router_config.pyc (Python 3.12)

from __future__ import annotations
import ipaddress
import socket
import time
from dataclasses import dataclass
from typing import Any, Iterable
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, extract_routeros_add_result_id
CLOUD_INTERFACE_NAME = 'mkcards-cloud'
CLOUD_INTERFACE_COMMENT = 'MKCards Cloud managed L2TP client'
CLOUD_FIREWALL_COMMENT = 'MKCards Cloud private API and file gateway'
DEFAULT_CLOUD_TUNNEL_VERIFY_TIMEOUT_SECONDS = 90

class CloudRouterConfigurationError(RuntimeError):
    pass


class CloudRouterTunnelPendingError(CloudRouterConfigurationError):
    '''The managed interface exists, but RouterOS has not connected it yet.'''
    pass


class CloudRouterServicePortsRequired(CloudRouterConfigurationError):
    pass
# WARNING: Decompyle incomplete

CloudRouterTunnelSettings = <NODE:12>()
CloudRouterServicePorts = <NODE:12>()

def _rows(value = None):
    if isinstance(value, dict):
        return [
            value]
# WARNING: Decompyle incomplete


def _internal_id(row = None):
    if not _row_text(row, '.id'):
        _row_text(row, '.id')
        if not _row_text(row, 'id'):
            _row_text(row, 'id')


def _row_text(row = None, key = None):
    if not isinstance(row, dict):
        return ''
    value = row.get(key)
# WARNING: Decompyle incomplete


def _find_named(rows = None, name = None):
    pass
# WARNING: Decompyle incomplete


def _service_port(row = None, *, fallback):
    
    try:
        if not _row_text(row, 'port'):
            _row_text(row, 'port')
        port = int(fallback)
        if  <= 1, port or 1, port <= 65535:
            return port
        return int(fallback)
    except (TypeError, ValueError):
        continue



def _explicit_service_port(row = None):
    pass
# WARNING: Decompyle incomplete


def _private_source_network(value = None):
    if not value:
        value
    normalized = str('').strip()
    if not normalized:
        return None
    
    try:
        address = ipaddress.ip_address(normalized)
        if not isinstance(address, ipaddress.IPv4Address) or address.is_private:
            raise CloudRouterConfigurationError('cloud_private_source_address_invalid')
        return ipaddress.ip_network(f'''{address}/32''', strict = False)
    except ValueError:
        exc = None
        raise CloudRouterConfigurationError('cloud_private_source_address_invalid'), exc
        exc = None
        del exc



def _service_address_with_private_source(row = None, source_network = None):
    '''Append the CHR tunnel address only when RouterOS already has an allowlist.'''
    pass
# WARNING: Decompyle incomplete


def _service_ports_from_rows(rows = None, *, api_fallback, ftp_fallback, source):
    if not source:
        source
    return CloudRouterServicePorts(api_port = _service_port(_find_named(rows, 'api'), fallback = api_fallback), ftp_port = _service_port(_find_named(rows, 'ftp'), fallback = ftp_fallback), source = str('router'))


def discover_mkcards_cloud_router_service_ports(*, router, saved_ports, require_complete):
    '''Read the actual private API/FTP targets before reserving the gateway mapping.'''
    session = RouterOsApiSession(router = router)
    service_rows = _rows(session.resource('/ip/service').get())
    None(None, None)
# WARNING: Decompyle incomplete


def _validate_settings(settings = None):
    if not settings.l2tp_server:
        settings.l2tp_server
    if not str('').strip():
        raise CloudRouterConfigurationError('cloud_l2tp_server_required')
    if not settings.l2tp_username:
        settings.l2tp_username
    if str('').strip():
        if not settings.l2tp_password:
            settings.l2tp_password
        if not str(''):
            raise CloudRouterConfigurationError('cloud_l2tp_credentials_required')
        if settings.use_ipsec:
            if not settings.ipsec_secret:
                settings.ipsec_secret
            if not str(''):
                raise CloudRouterConfigurationError('cloud_l2tp_ipsec_secret_required')
            return None


def _resolve_l2tp_server_address(server = None):
    '''Resolve the public Cloud name before sending it to older RouterOS clients.

    RouterOS 6.x models ``connect-to`` as an IP address.  The application and
    server can continue to use the Cloud domain as the stable public setting,
    while the actual L2TP client receives the current IPv4 address resolved at
    provisioning time.
    '''
    if not server:
        server
    raw_server = str('').strip()
    candidate = raw_server.strip('[]')
    
    try:
        return str(ipaddress.ip_address(candidate))
    except ValueError:
        pass

    
    try:
        answers = socket.getaddrinfo(raw_server.rstrip('.'), 1701, family = socket.AF_INET, type = socket.SOCK_DGRAM)
    except (OSError, UnicodeError):
        exc = None
        raise CloudRouterConfigurationError('cloud_l2tp_server_resolve_failed'), exc
        exc = None
        del exc

    for answer in answers:
        address = str(answer[4][0]).strip()
        
        return answers, str(ipaddress.ip_address(address))
        except (IndexError, TypeError, ValueError):
            continue
    raise CloudRouterConfigurationError('cloud_l2tp_server_resolve_failed')


def configure_mkcards_cloud_router(*, router, settings, service_ports_fallback, verify_timeout_seconds):
    '''Create an owned L2TP interface and narrow input rules without changing local access.'''
    _validate_settings(settings)
    private_source_network = _private_source_network(settings.private_source_address)
    l2tp_server_address = _resolve_l2tp_server_address(settings.l2tp_server)
    created_interface_id = None
    created_firewall_id = None
    service_address_restores = []
    configuration_stage = 'interface'
    session = RouterOsApiSession(router = router)
    interfaces = session.resource('/interface/l2tp-client')
    existing = _find_named(_rows(interfaces.get()), CLOUD_INTERFACE_NAME)
# WARNING: Decompyle incomplete


def verify_mkcards_cloud_endpoint(*, router, attempts, retry_delay_seconds):
    '''Confirm that the assigned public Cloud endpoint reaches RouterOS.'''
    last_error = None
    total_attempts = max(1, int(attempts))
    for attempt in range(total_attempts):
        session = RouterOsApiSession(router = router)
        session.resource('/system/identity').get()
        None(None, None)
        range(total_attempts)
        return None
    raise CloudRouterConfigurationError('cloud_gateway_verification_failed'), last_error
    with None:
        if not None:
            pass
    return None
    except Exception:
        exc = None
        last_error = exc
        if attempt + 1 < total_attempts:
            time.sleep(max(0, float(retry_delay_seconds)))
        exc = None
        del exc
        continue
        exc = None
        del exc

__all__ = [
    'CloudRouterConfigurationError',
    'CloudRouterTunnelPendingError',
    'CloudRouterServicePortsRequired',
    'CloudRouterServicePorts',
    'CloudRouterTunnelSettings',
    'DEFAULT_CLOUD_TUNNEL_VERIFY_TIMEOUT_SECONDS',
    'configure_mkcards_cloud_router',
    'discover_mkcards_cloud_router_service_ports',
    'verify_mkcards_cloud_endpoint']
