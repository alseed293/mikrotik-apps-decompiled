# Source Generated with Decompyle++
# File: android_app_updater.pyc (Python 3.12)

'''Download a trusted APK into app-owned storage and hand it to Android.'''
from __future__ import annotations
from dataclasses import dataclass
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import secrets
import tempfile
import time
from typing import Callable, ContextManager, Protocol
from urllib import request
from urllib.error import URLError
from urllib.parse import urlparse
APK_MIME_TYPE = 'application/vnd.android.package-archive'
MAX_APK_BYTES = 536870912
_DOWNLOAD_CHUNK_BYTES = 262144
_APK_ZIP_PREFIXES = (b'PK\x03\x04', b'PK\x05\x06', b'PK\x07\x08')
_SHA256_RE = re.compile('^[a-fA-F0-9]{64}$')
_INSTALLER_SUCCESS_STATUSES = frozenset({
    'installer_opened',
    'permission_required'})

class AndroidAppUpdateError(RuntimeError):
    '''Base error shown as a generic update download/install failure.'''
    pass


class AndroidAppUpdateIntegrityError(AndroidAppUpdateError):
    '''The downloaded response was not the APK advertised by the server.'''
    pass


class AndroidAppUpdateDownloadError(AndroidAppUpdateError):
    '''The trusted update URL could not complete its network transfer.'''
    pass


class _Response(Protocol):
    headers: 'object' = '_Response'
    
    def read(self = None, size = None):
        pass

    
    def geturl(self = None):
        pass


AndroidApkDownload = <NODE:12>()

def _is_safe_download_url(value = None):
    if not value:
        value
    text = str('').strip()
    
    try:
        parsed = urlparse(text)
        if not parsed.hostname:
            parsed.hostname
        host = str('').strip().lower()
        if host and parsed.username or parsed.password:
            return False
        if parsed.scheme.lower() == 'https':
            return True
        if parsed.scheme.lower() != 'http':
            return False
        if host == 'localhost':
            return True
        
        try:
            return ipaddress.ip_address(host).is_loopback
            except Exception:
                return False
        except ValueError:
            return False




def _safe_release_name(identity = None):
    if not identity:
        identity
    normalized = re.sub('[^a-zA-Z0-9._-]+', '-', str('latest').strip()).strip('-._')
    if not normalized:
        normalized
    return 'latest'[:80]


def _response_content_length(response = None):
    headers = getattr(response, 'headers', None)
    raw = None
# WARNING: Decompyle incomplete


def _open_download(opener = None, download_request = None, *, timeout_s):
    
    try:
        return opener(download_request, timeout = timeout_s)
    except TypeError:
        return 



def download_android_update_apk(download_url = None, *, destination_dir, release_identity, expected_sha256, progress_callback, timeout_s, max_bytes, opener):
    '''Stream and verify an APK, restarting once if the response ends early.'''
    pass
# WARNING: Decompyle incomplete


def android_update_cache_dir():
    '''Resolve the Android cache root already exposed by the app FileProvider.'''
    pass
# WARNING: Decompyle incomplete


def _launch_installer_via_file_bridge(apk_path = None, *, wait_timeout_s):
    """Ask Flutter's existing native bridge to launch Android's installer."""
    pass
# WARNING: Decompyle incomplete


def launch_android_apk_installer(apk_path = None):
    '''Ask the generated native Activity to open permission/settings or installer UI.'''
    path = Path(apk_path)
    if not path.is_file():
        raise AndroidAppUpdateError('apk_missing')
    file_bridge_error = None
    
    try:
        return _launch_installer_via_file_bridge(path)
    except AndroidAppUpdateError:
        exc = None
        file_bridge_error = exc
        exc = None
        del exc
    except:
        exc = None
        del exc

# WARNING: Decompyle incomplete

