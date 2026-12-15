# Source Generated with Decompyle++
# File: manual_ping.pyc (Python 3.12)

'''Bounded, user-initiated ICMP checks from RouterOS; no scheduler or storage.'''
from __future__ import annotations
import ipaddress
import re
import time
from collections.abc import Mapping, Sequence
from typing import Callable
from routeros_api.exceptions import RouterOsApiCommunicationError, RouterOsApiConnectionError
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.netwatch_devices import MAX_NETWATCH_DEVICES, _comment_value, _metadata, _owned_rows, _read_exact
from mkcards.infra.mikrotik.netwatch_telegram import _owned_row as _legacy_owned_row, _row_id, _status
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions
MANUAL_PING_ONLY = True
MAX_LOCAL_INVENTORY_HOSTS = 500
MAX_MANUAL_PING_HOSTS = MAX_LOCAL_INVENTORY_HOSTS + MAX_NETWATCH_DEVICES + 1
MANUAL_PING_BATCH_SIZE = 16
MANUAL_PING_INTERVAL = '1s'
MANUAL_PING_COMMAND = '/ping'
TRAP_REASONS = frozenset({
    'interrupted',
    'unrecognized',
    'argument_invalid',
    'permission_denied',
    'unknown_parameter',
    'device_mode_denied',
    'command_unsupported'})
PING_ARGUMENTS = frozenset({
    'count',
    'address',
    'interval'})
_INTER_REQUEST_PAUSE_SECONDS = 0.05
_BETWEEN_BATCH_PAUSE_SECONDS = 0.15
_DURATION_PART = re.compile('(\\d+(?:\\.\\d+)?)(ns|us|µs|ms|s)')
_CLOCK_DURATION = re.compile('(\\d+):([0-5]\\d):([0-5]\\d(?:\\.\\d+)?)')
_PERMISSION_TRAP = re.compile('(?:not enough permissions|permission denied|not permitted)(?: \\(\\d+\\))?', re.I)
_COMMAND_TRAP = re.compile('(?:no such command(?: prefix)?|unknown command(?: [\'\\"]?ping[\'\\"]?)?)')
_PARAMETER_TRAP = re.compile('(?:unknown (?:parameter|argument|property)|no such property)(?: [\'\\"]?(address|count|interval)[\'\\"]?)?')
_ARGUMENT_TRAP = re.compile('(?:invalid value(?: for (?:argument|parameter)| of)?|input does not match any value of)(?: [\'\\"]?(address|count|interval)[\'\\"]?)?')
REPLY_FAILURE_REASONS = frozenset({
    'timeout',
    'filtered',
    'no_reply',
    'no_route',
    'unreachable',
    'mtu_exceeded',
    'ttl_exceeded'})

class ManualPingError(RuntimeError):
    pass
# WARNING: Decompyle incomplete


def normalize_manual_ping_host(value = None):
    pass
# WARNING: Decompyle incomplete


def normalize_manual_ping_hosts(hosts = None):
    if not isinstance(hosts, (list, tuple)) or hosts:
        raise ManualPingError('netwatch_manual_ping_host_invalid')
    if len(hosts) > MAX_MANUAL_PING_HOSTS:
        raise ManualPingError('netwatch_manual_ping_limit_reached')
    unique = { }
    for item in hosts:
        unique[normalize_manual_ping_host(item)] = None
    return list(unique)


def _text(row = None, key = None):
    value = row.get(key, row.get(key.encode('ascii')))
    if isinstance(value, bytes):
        return value.decode('utf-8', 'replace').strip()
# WARNING: Decompyle incomplete


def _duration_ms(value = None):
    if not value:
        return None
    clock = _CLOCK_DURATION.fullmatch(value)
# WARNING: Decompyle incomplete


def _trap_details(exception = None):
    '''Reduce a RouterOS !trap message to fixed reason/argument values.

    routeros-api embeds the rendered command in str(exception), so only its
    bounded original_message is inspected locally. The dependency discards
    !trap.category; neither a category nor arbitrary message text is reported.
    '''
    if not isinstance(exception, RouterOsApiCommunicationError):
        return { }
    unknown = {
        None: 'unrecognized' }
    message = getattr(exception, 'original_message', None)
    if isinstance(message, (str, bytes)) or len(message) > 512:
        return unknown
    if None(message, bytes):
        
        try:
            message = message.decode('ascii')
        if not message.isascii():
            return unknown
        message = None.strip().lower()
        if message.startswith('failure: '):
            message = message[len('failure: '):]

    if _PERMISSION_TRAP.fullmatch(message):
        return {
            'trap_reason': 'permission_denied' }
    if None.fullmatch(message):
        return {
            'trap_reason': 'command_unsupported' }
# WARNING: Decompyle incomplete


def _ping_command_error_code(exception = None):
    '''Expose fixed actionable codes without copying RouterOS trap text.'''
    reason = _trap_details(exception).get('trap_reason')
    if reason == 'permission_denied':
        return 'netwatch_manual_ping_permission_denied'
    if reason == 'command_unsupported':
        return 'netwatch_manual_ping_command_unsupported'
    if reason in frozenset({'argument_invalid', 'unknown_parameter'}):
        return 'netwatch_manual_ping_arguments_invalid'
    if isinstance(exception, (RouterOsApiConnectionError, TimeoutError, ConnectionError)):
        return 'netwatch_manual_ping_connection_failed'
    return 'netwatch_manual_ping_read_failed'


def _add_diagnostic(diagnostics = None, *, code, stage, exception):
    '''Return bounded metadata for the existing authenticated error reporter.

    Never copy an exception message, traceback, target, Router, or API reply.
    A command trap contributes only allowlisted reason/argument values.
    The controller owns reporting and deduplicates each user operation.
    '''
    pass
# WARNING: Decompyle incomplete


def _ping_result(host = None, status = None, *, latency_ms, error, reply_failure_reason):
    result = {
        'host': host,
        'status': status,
        'latency_ms': latency_ms,
        'checked_at': time.time(),
        'error': error }
    if reply_failure_reason in REPLY_FAILURE_REASONS:
        result['reply_failure_reason'] = reply_failure_reason
    return result


def _reply_failure_reason(state = None):
    '''Keep a fixed local reason, never an arbitrary RouterOS status or IP.'''
    if 'timeout' in state:
        return 'timeout'
    if state == 'no route to host':
        return 'no_route'
    if 'unreachable' in state:
        return 'unreachable'
    if state in frozenset({'admin prohibited', 'administratively prohibited'}):
        return 'filtered'
    if state == 'ttl exceeded':
        return 'ttl_exceeded'
    if state in frozenset({'fragmentation needed and df set', 'packet too large and cannot be fragmented'}):
        return 'mtu_exceeded'


def _completed_terminal_ping_reply(response = None):
    '''Accept a final one-packet reply summary only after command completion.'''
    if getattr(response, 'done', False) is not True or getattr(response, 'error', None):
        return None
    summary = getattr(response, 'done_message', None)
    if not isinstance(summary, Mapping):
        return None
    received = _text(summary, 'received')
    sent = _text(summary, 'sent')
    if sent.isdecimal() and received.isdecimal() and len(sent) > 9 and len(received) > 9 and int(sent) != 1 or int(received) != 1:
        return None
    if _text(summary, 'status').lower() not in frozenset({'', 'echo reply'}):
        return None
    loss = _text(summary, 'packet-loss')
# WARNING: Decompyle incomplete


def parse_manual_ping_result(host = None, response = None):
    '''Recognize a reply, a RouterOS failure row, or an unrecognizable result.'''
    pass
# WARNING: Decompyle incomplete


def _report(results = None, total = None, *, attempted, cancelled, diagnostics):
    report = {
        'results': sum,
        'total': (lambda .0: pass# WARNING: Decompyle incomplete
)(results()),
        'completed': None,
        'attempted': sum,
        'not_checked': (lambda .0: pass# WARNING: Decompyle incomplete
)(results()),
        'up': None,
        'down': sum,
        'errors': (lambda .0: pass# WARNING: Decompyle incomplete
)(results()),
        'cancelled': cancelled }
    if diagnostics:
        report['diagnostics'] = diagnostics
    return report


def ping_router_hosts(*, router, hosts, progress, cancelled):
    '''Use one API session, one ICMP request per canonical IP, serially.'''
    pass
# WARNING: Decompyle incomplete


def disable_owned_periodic_netwatch(*, router):
    '''Stop only exact MKCards v2 and legacy Netwatch rows, preserving their setup.'''
    attempted = False
    changed = 0
# WARNING: Decompyle incomplete

__all__ = [
    'MAX_LOCAL_INVENTORY_HOSTS',
    'MAX_MANUAL_PING_HOSTS',
    'MANUAL_PING_BATCH_SIZE',
    'MANUAL_PING_INTERVAL',
    'MANUAL_PING_COMMAND',
    'TRAP_REASONS',
    'PING_ARGUMENTS',
    'REPLY_FAILURE_REASONS',
    'ManualPingError',
    'normalize_manual_ping_host',
    'normalize_manual_ping_hosts',
    'parse_manual_ping_result',
    'ping_router_hosts',
    'disable_owned_periodic_netwatch']
