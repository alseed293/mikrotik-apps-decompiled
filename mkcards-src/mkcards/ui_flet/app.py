# Source Generated with Decompyle++
# File: app.pyc (Python 3.12)

'''
نقطة تشغيل واجهة Flet الحالية.

نعرض السبلاش كاملاً أولاً، ثم ننشئ `AppController` ونستدعي `run()`.
'''
from __future__ import annotations
import asyncio
from importlib import import_module
import flet as ft
from mkcards.startup_diagnostics import mark_startup_stage
from mkcards.ui_flet.startup_bootstrap import paint_startup_bootstrap_frame

def _load_app_controller_type():
    """Import the large controller module without blocking Flet's event loop."""
    return import_module('mkcards.ui_flet.controller').AppController


async def main(page = None, *, bootstrap_painted):
    '''الدالة التي يستدعيها Flet عند تشغيل التطبيق.'''
    pass
# WARNING: Decompyle incomplete

