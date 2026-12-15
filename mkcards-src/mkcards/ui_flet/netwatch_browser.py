# Source Generated with Decompyle++
# File: netwatch_browser.pyc (Python 3.12)

'''Open devices directly or through a temporary authenticated loopback relay.'''
from __future__ import annotations
import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import suppress
from functools import partial
from typing import Any, Callable
import flet as ft
from mkcards.infra.mikrotik.manual_ping import ManualPingError, normalize_manual_ping_host
from mkcards.infra.cloud_device_relay import LocalCloudDeviceRelay
_CANCELLED_RESULT_CLEANUP = ThreadPoolExecutor(max_workers = 2, thread_name_prefix = 'mkcards-relay-cleanup')

def _show_failure(ctrl = None, code = None):
    suppress(Exception)
    ctrl.show_snack(ctrl.t(code), error = True)
    None(None, None)
    return None
    with None:
        if not None:
            pass


def _begin_required_background(label = None):
    begin_required_android_background_operation = begin_required_android_background_operation
    import mkcards.infra.android_background_operation
    return begin_required_android_background_operation(label)


async def _await_owned_result(function, cleanup, *args, **kwargs):
    '''Clean up a newly allocated resource even if its await is cancelled.'''
    pass
# WARNING: Decompyle incomplete


async def _launch(ctrl = None, url = None, current = None):
    pass
# WARNING: Decompyle incomplete


async def open_netwatch_device_browser(ctrl = None, host = None, *, router_id, is_current):
    """Request the external browser without probing or changing the device.

    Flet 0.84 does not return the platform's launch result. Completion does not
    establish that the browser opened or that the device's web service is reachable.
    """
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'open_netwatch_device_browser']
