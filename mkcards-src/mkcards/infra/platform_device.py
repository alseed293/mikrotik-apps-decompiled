# Source Generated with Decompyle++
# File: platform_device.pyc (Python 3.12)

from __future__ import annotations
import importlib.util as importlib
import json
import os
import re
import socket
import subprocess
import sys
from contextlib import suppress
from dataclasses import replace
from functools import lru_cache
from typing import Callable
from mkcards.application.platform_device_service import PlatformDeviceService
from mkcards.ports.platform_device import ClientDeviceMetadata

def clean_client_device_value(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
    if text.lower() in frozenset({'not available', 'none', 'null', 'unknown', 'unavailable'}):
        return None
    return text

_INVALID_DEVICE_IDENTIFIERS = {
    'DEFAULT STRING',
    'SYSTEM SERIAL NUMBER',
    'TO BE FILLED BY O.E.M.',
    '00000000-0000-0000-0000-000000000000',
    'FFFFFFFF-FFFF-FFFF-FFFF-FFFFFFFFFFFF',
    '0',
    '9774D56D682E549C'}

def clean_hardware_identifier(value = None):
    cleaned = clean_client_device_value(value)
# WARNING: Decompyle incomplete

_windows_device_identifier = (lambda : if not sys.platform.startswith('win'):
(None, None)powershell = os.getenv('SystemRoot', 'C:\\Windows') + '\\System32\\WindowsPowerShell\\v1.0\\powershell.exe'script = '$p=Get-CimInstance Win32_ComputerSystemProduct -ErrorAction SilentlyContinue;$b=Get-CimInstance Win32_BIOS -ErrorAction SilentlyContinue;[pscustomobject]@{uuid=$p.UUID;bios=$b.SerialNumber}|ConvertTo-Json -Compress'suppress(Exception)completed = subprocess.run([
powershell,
'-NoProfile',
'-NonInteractive',
'-Command',
script], capture_output = True, text = True, timeout = 5, check = False, creationflags = getattr(subprocess, 'CREATE_NO_WINDOW', 0))# WARNING: Decompyle incomplete
)()

class DefaultPlatformDeviceAdapter:
    
    def __init__(self = None, *, is_android_platform, get_page_platform):
        self._is_android_platform = is_android_platform
        self._get_page_platform = get_page_platform

    
    def resolve_client_device_metadata(self = None):
        is_android = self._is_android_platform()
        native_android_identifier_hash = clean_hardware_identifier(os.getenv('MKCARDS_ANDROID_HARDWARE_IDENTIFIER_HASH'))
        if not native_android_identifier_hash and re.fullmatch('[0-9a-fA-F]{64}', native_android_identifier_hash):
            native_android_identifier_hash = None
        configured_serial = clean_hardware_identifier(os.getenv('ANDROID_SERIAL') if is_android else os.getenv('DEVICE_SERIAL'))
        serial = native_android_identifier_hash if is_android else configured_serial
        serial_source = 'android_id' if serial else None
    # WARNING: Decompyle incomplete



class AndroidPlatformDeviceAdapter(DefaultPlatformDeviceAdapter):
    pass
# WARNING: Decompyle incomplete


def resolve_customer_hardware_metadata(metadata = None, *, is_android):
    '''Enrich only customer-auth binding; ordinary diagnostics keep prior metadata.'''
    if metadata.serial and metadata.serial_source:
        return metadata
    if None:
        return metadata
    (serial, serial_source) = None()
    if not serial or serial_source:
        return metadata
    return None(metadata, serial = serial, serial_source = serial_source)


def build_platform_device_service(*, is_android_platform, get_page_platform):
    return PlatformDeviceService(adapter = AndroidPlatformDeviceAdapter(is_android_platform = is_android_platform, get_page_platform = get_page_platform))

