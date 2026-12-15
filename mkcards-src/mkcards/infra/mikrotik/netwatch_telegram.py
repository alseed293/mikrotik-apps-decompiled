# Source Generated with Decompyle++
# File: netwatch_telegram.pyc (Python 3.12)

'''Router-owned Netwatch notifications; no application server or polling loop.'''
from __future__ import annotations
import ipaddress
import json
import re
from dataclasses import dataclass, field, replace
from typing import Any, Mapping
from urllib.parse import urlencode
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, RouterOsOptions, extract_routeros_add_result_id
from mkcards.infra.mikrotik.routeros_version import parse_routeros_version
NETWATCH_TELEGRAM_COMMENT = 'MKCards Netwatch Telegram v1'
_STATUS_FIELDS = '.id,comment,host,interval,status,since,disabled'
_CONFIG_FIELDS = _STATUS_FIELDS + ',timeout,up-script,down-script,type,test-script'
_TOKEN_RE = re.compile('[1-9][0-9]{4,15}:[A-Za-z0-9_-]{20,128}\\Z')
_CHAT_RE = re.compile('(?:-?[1-9][0-9]{0,19}|@[A-Za-z][A-Za-z0-9_]{4,31})\\Z')
_DURATION_RE = re.compile('(?:(\\d+)d)?(?:(\\d+)h)?(?:(\\d+)m)?(?:(\\d+)s)?\\Z')

class NetwatchTelegramError(RuntimeError):
    pass
# WARNING: Decompyle incomplete

NetwatchTelegramConfig = <NODE:12>()

def validate_netwatch_telegram_config(config = None):
    '''Validate literal IP targets and credentials before connecting to RouterOS.'''
    pass
# WARNING: Decompyle incomplete


def _text(value = None):
    if isinstance(value, bytes):
        return value.decode('utf-8', errors = 'replace')
# WARNING: Decompyle incomplete


def _value(row = None, key = None):
    return _text(row.get(key, row.get(key.encode('utf-8')))).strip()


def _rows(value = None):
    if isinstance(value, Mapping):
        return [
            value]
# WARNING: Decompyle incomplete


def _owned_row(resource = None, *, include_scripts):
    rows = resource.call('print', {
        '.proplist': _CONFIG_FIELDS if include_scripts else _STATUS_FIELDS }, {
        'comment': NETWATCH_TELEGRAM_COMMENT })
# WARNING: Decompyle incomplete


def _seconds(value = None):
    raw = _text(value).strip()
    if raw.isdecimal():
        return int(raw)
    if None in raw:
        pieces = raw.split(':')
        if len(pieces) == 3 and (lambda .0: pass# WARNING: Decompyle incomplete
)(pieces()):
            (hours, minutes, seconds) = map(int, pieces)
            if minutes < 60 and seconds < 60:
                return hours * 3600 + minutes * 60 + seconds
            match = all.fullmatch(raw)
            if match and raw:
                (days, hours, minutes, seconds) = match.groups()()
                return days * 86400 + hours * 3600 + minutes * 60 + seconds


def _status(row = None):
    status = _value(row, 'status').lower()
    return {
        'host': _value(row, 'host'),
        'interval_seconds': _seconds(_value(row, 'interval')),
        'status': status if status in frozenset({'up', 'down'}) else 'unknown',
        'since': _value(row, 'since'),
        'disabled': _value(row, 'disabled').lower() in frozenset({'1', 'yes', 'true'}) }


def _row_id(row = None):
    if not _value(row, '.id'):
        _value(row, '.id')
    identifier = _value(row, 'id')
    if not identifier:
        raise NetwatchTelegramError('netwatch_telegram_read_failed')
    return identifier


def _assert_target_supported(session = None, config = None):
    if ipaddress.ip_address(config.host).version != 6:
        return None
    rows = _rows(session.resource('/system/resource').call('print', {
        '.proplist': 'version' }))
    version = parse_routeros_version(_value(rows[0], 'version') if rows else '')
# WARNING: Decompyle incomplete


def _routeros_literal(value = None):
    '''Quote UTF-8 bytes, including RouterOS interpolation and syntax characters.'''
    return ''.join + (lambda .0: pass# WARNING: Decompyle incomplete
)(value.encode('utf-8')()) + '"'


def _message(router = None, config = None, event = None):
    if not router.name:
        router.name
    label = str('MikroTik')[:128]
    if config.language == 'ar':
        event_label = {
            'up': 'عاد الوصول إلى الهدف',
            'down': 'تعذّر الوصول إلى الهدف',
            'test': 'رسالة اختبار إشعارات' }[event]
        return f'''MKCards | {event_label}\nالراوتر: {label}\nالهدف: {config.host}'''
    event_label = {
        'up': None,
        'down': 'Target unreachable',
        'test': 'Notification test' }[event]
    return f'''MKCards | {event_label}\nRouter: {label}\nTarget: {config.host}'''


def _fetch_parameters(router = None, config = None, event = None):
    return {
        'url': f'''https://api.telegram.org/bot{config.bot_token}/sendMessage''',
        'http-method': 'post',
        'http-header-field': 'Content-Type:application/x-www-form-urlencoded',
        'http-data': urlencode({
            'chat_id': config.chat_id,
            'text': _message(router, config, event) }),
        'check-certificate': 'yes',
        'output': 'none',
        'keep-result': 'no',
        'idle-timeout': '5s',
        'http-max-redirect-count': '0' }


def _notification_script(router = None, config = None, event = None):
    parameters = _fetch_parameters(router, config, event)
    command = ' '.join + (lambda .0: pass# WARNING: Decompyle incomplete
)(parameters.items()())
    return ':do { ' + command + '; } on-error={ :log warning "MKCards Telegram delivery failed"; }'


def get_netwatch_telegram_status(*, router):
    pass
# WARNING: Decompyle incomplete


def configure_netwatch_telegram(*, router, config):
    pass
# WARNING: Decompyle incomplete


def remove_netwatch_telegram(*, router):
    pass
# WARNING: Decompyle incomplete


def test_netwatch_telegram(*, router, config):
    '''Send once from the router on an explicit test action, without installing.'''
    config = validate_netwatch_telegram_config(config)
    parameters = _fetch_parameters(router, config, 'test')
    parameters['output'] = 'user'
    
    try:
        session = RouterOsApiSession(router = router, options = RouterOsOptions(socket_timeout = 10))
        result = session.resource('/tool').call('fetch', parameters)
        for row in _rows(result):
            raw = _value(row, 'data')
            if len(raw) > 65536:
                continue
            response = json.loads(raw) if raw else None
            if not isinstance(response, dict):
                continue
            if not response.get('ok') is True:
                continue
            _rows(result)
            
            try:
                None(None, None)
                return None
                raise NetwatchTelegramError('netwatch_telegram_test_failed')
                with None:
                    if not None:
                        pass
                
                try:
                    return None
                    
                    try:
                        pass
                    except NetwatchTelegramError:
                        raise 
                        except Exception:
                            raise NetwatchTelegramError('netwatch_telegram_test_failed'), None





test_netwatch_telegram.__test__ = False
