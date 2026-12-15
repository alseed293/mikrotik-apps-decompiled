# Source Generated with Decompyle++
# File: navigation_logger.pyc (Python 3.12)

'''Lightweight navigation diagnostics for Flet Android routing.

This module only records timing and state.  It must not decide navigation
behavior or mutate UI state.
'''
from __future__ import annotations
import logging
import os
import sys
import time
import traceback
from collections.abc import Iterable
from typing import Any
LOGGER_NAME = 'mkcards.navigation'
_STREAM_HANDLER_INSTALLED = False

def nav_logs_enabled():
    if not os.environ.get('MKCARDS_ENABLE_NAV_LOGS', '0'):
        os.environ.get('MKCARDS_ENABLE_NAV_LOGS', '0')
    raw = str('').strip().lower()
    return raw not in frozenset({'0', 'no', 'off', 'false', 'disable', 'disabled'})


def nav_monotonic_ms():
    return time.monotonic() * 1000


def _format_value(value = None):
    pass
# WARNING: Decompyle incomplete


def _nav_stderr_enabled():
    if not os.environ.get('MKCARDS_NAV_LOG_STDERR', '0'):
        os.environ.get('MKCARDS_NAV_LOG_STDERR', '0')
    raw = str('').strip().lower()
    return raw not in frozenset({'0', 'no', 'off', 'false', 'disable', 'disabled'})


def _ensure_stream_handler(logger = None):
    global _STREAM_HANDLER_INSTALLED
    if not _STREAM_HANDLER_INSTALLED or _nav_stderr_enabled():
        return None
    handler = logging.StreamHandler(sys.stderr)
    handler.setLevel(logging.INFO)
    handler.setFormatter(logging.Formatter('[%(name)s] %(levelname)s %(message)s'))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    _STREAM_HANDLER_INSTALLED = True


def nav_log_event(event = None, level = None, **fields):
    if not nav_logs_enabled():
        return None
    logger = logging.getLogger(LOGGER_NAME)
    _ensure_stream_handler(logger)
    payload = (lambda .0: pass# WARNING: Decompyle incomplete
)(fields.items()())
    if payload:
        logger.log(level, '%s%s%s', event, ' ', payload)
        return None
    None(None, None, ' '.join, '', payload)


def nav_log_exception(event = None, exc = None, **fields):
    if not nav_logs_enabled():
        return None
    fields = dict(fields)
    fields.setdefault('error_type', exc.__class__.__name__)
    fields.setdefault('error', str(exc))
    fields.setdefault('traceback', traceback.format_exc())
# WARNING: Decompyle incomplete


def nav_log_perf(event = None, *, target, duration_ms, **fields):
    if duration_ms >= 1000:
        level = logging.ERROR
        name = f'''{event}_ERROR'''
    elif duration_ms >= 300:
        level = logging.WARNING
        name = f'''{event}_WARNING'''
    else:
        return None
# WARNING: Decompyle incomplete


def compact_stack(values = None):
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'compact_stack',
    'nav_log_event',
    'nav_log_exception',
    'nav_log_perf',
    'nav_logs_enabled',
    'nav_monotonic_ms']
