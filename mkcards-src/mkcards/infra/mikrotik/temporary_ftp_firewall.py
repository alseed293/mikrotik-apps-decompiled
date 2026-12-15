# Source Generated with Decompyle++
# File: temporary_ftp_firewall.pyc (Python 3.12)

from __future__ import annotations
import ftplib
import ipaddress
import logging
import re
import secrets
import time
from contextlib import contextmanager, suppress
from typing import Any, Callable, Iterator, Mapping
from routeros_api import exceptions as ros_exceptions
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.routeros_api import is_routeros_connection_error
from mkcards.infra.mikrotik.usermanager_compat import is_no_such_command_error
_LOG = logging.getLogger('mkcards')
_RULE_PREFIX = 'MKCards temporary FTP IP:'
_STALE_RULE_SECONDS = 900
_RAW_COMMENT = re.compile(re.escape(_RULE_PREFIX) + '([1-9][0-9]*):[0-9a-f]{8}:(control|data:([1-9][0-9]{0,4}))')

class TemporaryFtpFirewallError(RuntimeError):
    pass


class FtpFirewallCandidateError(RuntimeError):
    '''FTP control or passive data path failed before file transfer began.'''
    pass


def _text(value = None):
    if isinstance(value, bytes):
        return value.decode('utf-8', errors = 'ignore').strip()
    if not value:
        value
    return None('').strip()


def _rows(value = None):
    if isinstance(value, Mapping):
        return [
            value]
# WARNING: Decompyle incomplete


def _value(row = None, name = None):
    if not row.get(name):
        row.get(name)
    return _text(row.get(name.encode('utf-8')))


def _row_id(row = None):
    if not _value(row, '.id'):
        _value(row, '.id')
    return _value(row, 'id')


def _truthy(value = None):
    return _text(value).casefold() in frozenset({'1', 'on', 'yes', 'true'})


def _ip_only(value = None):
    raw = _text(value)
    if not raw:
        return ''
    candidate = raw.strip('[]')
    
    try:
        return str(ipaddress.ip_address(candidate))
    except ValueError:
        pass

    if raw.startswith('[') and ']' in raw:
        candidate = raw[1:raw.index(']')]
    else:
        (candidate, separator, port) = raw.rpartition(':')
        if not separator or port.isdigit():
            return ''
    
    try:
        return str(ipaddress.ip_address(candidate))
    except ValueError:
        return ''



def _endpoint_port(value = None):
    raw = _text(value)
    if not raw:
        return None
    if raw.startswith('[') and ']:' in raw:
        raw_port = raw.rsplit(']:', 1)[1]
    else:
        (_host, separator, raw_port) = raw.rpartition(':')
        if not separator:
            return None
    
    try:
        port = int(raw_port)
        if  <= 1, port or 1, port <= 65535:
            return port
        return None
    except (TypeError, ValueError):
        return None



def _session_local_source(session = None):
    explicit = _ip_only(getattr(session, 'local_source_address', None))
    if explicit:
        return explicit
    
    try:
        pool = getattr(session, '_pool', None)
        socket_wrapper = getattr(pool, 'socket', None)
        raw_socket = getattr(socket_wrapper, 'socket', socket_wrapper)
        endpoint = raw_socket.getsockname()
        if isinstance(endpoint, tuple):
            return _ip_only(endpoint[0])
        return None(_ip_only)
    except Exception:
        return ''



def _router_host_is_private(router = None):
    
    try:
        return bool(ipaddress.ip_address(_text(router.host).strip('[]')).is_private)
    except ValueError:
        return False



def _api_service_ports(session = None, router = None):
    if not router.port:
        router.port
    ports = {
        int(8728)}
    
    try:
        for row in _rows(session.resource('/ip/service').get()):
            if _value(row, 'name').casefold() not in frozenset({'api-ssl', 'api'}):
                continue
            port = int(_value(row, 'port'))
            
            try:
                if  <= 1, port:
                    if not 1, port <= 65535:
                        continue
                        
                        try:
                            pass
                        continue
                        ports.add(port)
                        continue
                        return ports
                        except (TypeError, ValueError):
                            
                            try:
                                continue
                                
                                try:
                                    pass
                                except Exception:
                                    return ports







def _resolve_api_peer_source(session = None, router = None):
    local_source = _session_local_source(session)
    api_ports = _api_service_ports(session, router)
    candidates = set()
    
    try:
        connection_rows = _rows(session.resource('/ip/firewall/connection').get())
        for row in connection_rows:
            protocol = _value(row, 'protocol').casefold()
            if protocol and protocol != 'tcp':
                continue
            dst_port = int(_value(row, 'dst-port'))
            if dst_port not in api_ports:
                continue
            source = _ip_only(_value(row, 'src-address'))
            if not source:
                continue
            candidates.add(source)
        if local_source and local_source in candidates:
            return local_source
        if None(candidates) == 1:
            return next(iter(candidates))
        if None and _router_host_is_private(router):
            return local_source
    except Exception:
        connection_rows = []
        continue
        except (TypeError, ValueError):
            dst_port = _endpoint_port(_value(row, 'dst-address'))
            continue



def _remove_resource(resource = None, row_id = None):
    last_error = None
# WARNING: Decompyle incomplete


def _raw_rule_is_owned(row = None, *, source_address, control_port):
    pass
# WARNING: Decompyle incomplete


def _remove_rules_by_comment(resource = None, comments = None, *, row_is_owned):
    last_error = None
# WARNING: Decompyle incomplete


def _remove_owned_rules(session = None, comments = None, *, raw_enabled, source_address, control_port):
    pass
# WARNING: Decompyle incomplete


def _raw_firewall_resource(session = None):
    
    try:
        resource = session.resource('/ip/firewall/raw')
        resource.get()
        return resource
    except Exception:
        exc = None
        if isinstance(exc, ros_exceptions.RouterOsApiCommunicationError) and is_routeros_connection_error(exc) and is_no_such_command_error(exc):
            _LOG.info('temporary_ftp_firewall: RAW command unavailable; retaining FILTER fallback')
            exc = None
            del exc
            return None
        raise 
        exc = None
        del exc



def _remove_stale_rules(resource = None, *, now, raw):
    for row in _rows(resource.get()):
        if not raw and _raw_rule_is_owned(row):
            continue
        comment = _value(row, 'comment')
        if not comment.startswith(_RULE_PREFIX):
            continue
        timestamp_text = comment[len(_RULE_PREFIX):].split(':', 1)[0]
        created_at = int(timestamp_text)
        if now - created_at < _STALE_RULE_SECONDS:
            continue
        row_id = _row_id(row)
        if not row_id:
            continue
        suppress(Exception)
        _remove_resource(resource, row_id)
        None(None, None)
    return None
    except (TypeError, ValueError):
        continue
    with None:
        if not None:
            pass
    continue


def _first_active_rule_id(rows = None, *, chain):
    for row in rows:
        if not _value(row, 'chain').casefold() == chain:
            continue
        if not row.get('disabled'):
            row.get('disabled')
        if _truthy(row.get(b'disabled')):
            continue
        row_id = _row_id(row)
        if not row_id:
            continue
        
        return rows, row_id
    return ''


def _first_active_input_rule_id(rows = None):
    return _first_active_rule_id(rows, chain = 'input')


def _add_raw_port_rule(resource = None, *, source_address, port, comment):
    values = {
        'chain': 'prerouting',
        'action': 'accept',
        'protocol': 'tcp',
        'src-address': source_address,
        'dst-address-type': 'local',
        'dst-port': str(port),
        'disabled': 'no',
        'comment': comment }
    place_before = _first_active_rule_id(_rows(resource.get()), chain = 'prerouting')
    if place_before:
        values['place-before'] = place_before
# WARNING: Decompyle incomplete


class TemporaryFtpFirewallLease:
    '''Own exact, short-lived Passive FTP rules for one direct-IP operation.'''
    
    def __init__(self = None, *, router, source_address, base_comment, owned_comments, session_factory, raw_enabled):
        self.router = router
        self.source_address = source_address
        self.base_comment = base_comment
        self.owned_comments = owned_comments
        self.session_factory = session_factory
        self.raw_enabled = raw_enabled
        self._passive_ports = set()

    
    def allow_passive_port(self = None, port = None):
        '''Allow only the exact PASV port announced by this router.'''
        passive_port = int(port)
        if not  <= 1, passive_port or 1, passive_port <= 65535:
            raise TemporaryFtpFirewallError('temporary_ftp_firewall_passive_port_invalid')
        raise TemporaryFtpFirewallError('temporary_ftp_firewall_passive_port_invalid')
        if passive_port in self._passive_ports:
            return None
        self.owned_comments.add(comment)
    # WARNING: Decompyle incomplete



def install_ftp_passive_port_hook(ftp = None, lease = None):
    '''Open the exact PASV port before ftplib starts its data connection.'''
    pass
# WARNING: Decompyle incomplete


def probe_ftp_passive_data_path(ftp = None):
    '''Probe Passive FTP without downloading or modifying a customer file.'''
    
    try:
        ftp.retrlines('LIST /', (lambda _line: pass))
        return None
    except TemporaryFtpFirewallError:
        raise 
        except (ftplib.error_temp, OSError, EOFError):
            exc = None
            if not is_ftp_firewall_candidate(exc):
                raise 
            raise FtpFirewallCandidateError('ftp_passive_connection_failed'), exc
            exc = None
            del exc
        except Exception:
            return None



def is_ftp_firewall_candidate(exc = None):
    if getattr(exc, '_mkcards_ftp_control_channel_error', False):
        return False
    if not isinstance(exc, (FtpFirewallCandidateError, OSError, EOFError)):
        isinstance(exc, (FtpFirewallCandidateError, OSError, EOFError))
        if isinstance(exc, ftplib.error_temp):
            isinstance(exc, ftplib.error_temp)
    return str(exc).startswith('425')

temporary_ftp_firewall_access = (lambda *: pass# WARNING: Decompyle incomplete
)()
__all__ = [
    'FtpFirewallCandidateError',
    'TemporaryFtpFirewallLease',
    'TemporaryFtpFirewallError',
    'install_ftp_passive_port_hook',
    'is_ftp_firewall_candidate',
    'probe_ftp_passive_data_path',
    'temporary_ftp_firewall_access']
