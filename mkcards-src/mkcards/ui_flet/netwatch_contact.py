# Source Generated with Decompyle++
# File: netwatch_contact.pyc (Python 3.12)

'''Open a locally stored owner number without logging contact details.'''
from __future__ import annotations
import asyncio
from contextlib import suppress
from typing import Any
import flet as ft
from mkcards.ui_flet.netwatch_aliases import NetwatchAliasError
from mkcards.ui_flet.netwatch_inventory import validate_netwatch_device_phone_number

def _show_failure(ctrl = None, code = None):
    suppress(Exception)
    ctrl.show_snack(ctrl.t(code), error = True)
    None(None, None)
    return None
    with None:
        if not None:
            pass


async def open_netwatch_device_dialer(ctrl = None, phone_number = None):
    """Return whether the validated dialer request completed without an error.

    Flet 0.84 does not return the platform's launch result. A completed request
    does not verify that an installed phone application actually opened.
    """
    pass
# WARNING: Decompyle incomplete


async def open_netwatch_device_sms_composer(ctrl = None, phone_number = None):
    '''Open the system SMS composer for a validated recipient, without a body.

    Completion means Flet accepted the launch request, not that a messaging app
    opened or that the user sent a message.
    '''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'open_netwatch_device_dialer',
    'open_netwatch_device_sms_composer']
