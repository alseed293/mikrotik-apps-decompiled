# Source Generated with Decompyle++
# File: android_persistent_export.pyc (Python 3.12)

"""Persistent Android export-directory access through the native SAF bridge.

Android does not grant Python a durable filesystem path for a directory chosen
with the Storage Access Framework.  The generated Flutter/Android host keeps
the persisted ``content://`` grant and performs the actual copy on behalf of
the Python application.  Bridge failures are deliberately returned as status
values so exports can fall back to Flet's regular picker on older builds.
"""
from __future__ import annotations
from dataclasses import dataclass
import json
import mimetypes
import os
from pathlib import Path
import secrets
import time
from mkcards.android_security_bridge import android_security_bridge_root
from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ
AndroidExportResult = <NODE:12>()

def _is_native_android_runtime():
    apply_runtime_profile_to_environ()
    if not os.environ.get('MKCARDS_PLATFORM'):
        os.environ.get('MKCARDS_PLATFORM')
        if not os.environ.get('FLET_PLATFORM'):
            os.environ.get('FLET_PLATFORM')
    platform = str('').strip().lower()
    return platform == 'android'


def _queue_export_request(payload = None, *, wait_timeout_s):
    if not _is_native_android_runtime():
        return AndroidExportResult('bridge_unavailable')
    bridge_root = None()
# WARNING: Decompyle incomplete


def select_android_export_directory(*, wait_timeout_s):
    '''Ask once for an Android directory and persist its URI permission.'''
    return _queue_export_request({
        'request_type': 'select_export_directory' }, wait_timeout_s = wait_timeout_s)


def write_file_to_android_export_directory(source_path = None, *, file_name, mime_type, wait_timeout_s):
    '''Copy an app-private file into the previously authorized SAF directory.'''
    source = Path(source_path)
    if not source.is_file():
        return AndroidExportResult('source_missing')
    if not file_name:
        file_name
    if not None(str(source.name)).name.strip():
        None(str(source.name)).name.strip()
    resolved_name = source.name
    if not mime_type:
        mime_type
    resolved_mime = str('').strip()
    if not resolved_mime:
        if not mimetypes.guess_type(resolved_name)[0]:
            mimetypes.guess_type(resolved_name)[0]
        resolved_mime = 'application/octet-stream'
    return _queue_export_request({
        'request_type': 'write_export_file',
        'source_path': str(source.resolve()),
        'file_name': resolved_name,
        'mime_type': resolved_mime }, wait_timeout_s = wait_timeout_s)


def open_android_exported_file(content_uri = None, *, mime_type, wait_timeout_s):
    '''Open the exact SAF document URI returned by the native export bridge.'''
    if not content_uri:
        content_uri
    resolved_uri = str('').strip()
    if not resolved_uri.startswith('content://'):
        return AndroidExportResult('invalid_content_uri')
    if not mime_type:
        mime_type
    if not None('').strip():
        None('').strip()
    resolved_mime = 'application/octet-stream'
    return _queue_export_request({
        'request_type': 'open_exported_file',
        'content_uri': resolved_uri,
        'mime_type': resolved_mime }, wait_timeout_s = wait_timeout_s)


def open_android_private_pdf(source_path = None, *, wait_timeout_s):
    '''Open an app-private temporary PDF through the native FileProvider bridge.

    Card-design previews are intentionally not exported through SAF.  The
    Android host stages the private file in its cache and launches the same
    ``ACTION_VIEW`` document path used for an exported Add Cards PDF.
    '''
    source = Path(source_path)
    if not source.is_file():
        return AndroidExportResult('source_missing')
    return None({
        'request_type': 'open_private_pdf',
        'source_path': str(source.resolve()),
        'mime_type': 'application/pdf' }, wait_timeout_s = wait_timeout_s)

