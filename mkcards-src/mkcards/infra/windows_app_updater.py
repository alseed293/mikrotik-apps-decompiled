# Source Generated with Decompyle++
# File: windows_app_updater.pyc (Python 3.12)

'''Download, verify, and launch the native MKCards Windows updater.'''
from __future__ import annotations
from dataclasses import dataclass
import hashlib
import ipaddress
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Callable, ContextManager, Mapping, Protocol
from urllib import request
from urllib.parse import unquote, urlparse
import uuid
MAX_WINDOWS_INSTALLER_BYTES = 1073741824
_DOWNLOAD_CHUNK_BYTES = 262144
_SHA256_RE = re.compile('^[a-fA-F0-9]{64}$')
_WINDOWS_INSTALLER_SUFFIXES = frozenset({
    '.exe',
    '.msi'})
_MSI_MAGIC = bytes.fromhex('d0cf11e0a1b11ae1')

class WindowsAppUpdateError(RuntimeError):
    '''Base error shown as a generic Windows update failure.'''
    pass


class WindowsAppUpdateIntegrityError(WindowsAppUpdateError):
    '''The downloaded response is not the installer advertised by the server.'''
    pass


class _Response(Protocol):
    headers: 'object' = '_Response'
    
    def read(self = None, size = None):
        pass

    
    def geturl(self = None):
        pass


WindowsInstallerDownload = <NODE:12>()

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




def _installer_suffix(value = None):
    
    try:
        if not value:
            value
        path = unquote(urlparse(str('').strip()).path).lower()
        for suffix in _WINDOWS_INSTALLER_SUFFIXES:
            if not path.endswith(suffix):
                continue
            
            return _WINDOWS_INSTALLER_SUFFIXES, suffix
        return None
    except Exception:
        return None



def _safe_release_name(identity = None):
    if not identity:
        identity
    normalized = re.sub('[^a-zA-Z0-9._-]+', '-', str('latest').strip()).strip('-._')
    if not normalized:
        normalized
    return 'latest'[:80]


def _response_content_length(response = None):
    headers = getattr(response, 'headers', None)
# WARNING: Decompyle incomplete


def _open_download(opener = None, download_request = None, *, timeout_s):
    
    try:
        return opener(download_request, timeout = timeout_s)
    except TypeError:
        return 



def _validate_windows_installer(path = None, suffix = None):
    
    try:
        size_bytes = path.stat().st_size
        handle = path.open('rb')
        header = handle.read(64)
        if suffix == '.msi':
            if not header.startswith(_MSI_MAGIC):
                raise WindowsAppUpdateIntegrityError('response_is_not_windows_installer')
            
            try:
                None(None, None)
                return None
                if not len(header) < 64 or header.startswith(b'MZ'):
                    raise WindowsAppUpdateIntegrityError('response_is_not_windows_installer')
                pe_offset = int.from_bytes(header[60:64], byteorder = 'little', signed = False)
                if pe_offset < 64 and pe_offset > size_bytes - 4 or pe_offset > 67108864:
                    raise WindowsAppUpdateIntegrityError('response_is_not_windows_installer')
                handle.seek(pe_offset)
                if handle.read(4) != b'PE\x00\x00':
                    raise WindowsAppUpdateIntegrityError('response_is_not_windows_installer')
                
                try:
                    None(None, None)
                    return None
                    with None:
                        if not None:
                            pass
                    
                    try:
                        return None
                        
                        try:
                            pass
                        except WindowsAppUpdateIntegrityError:
                            raise 
                            except (OSError, ValueError):
                                exc = None
                                raise WindowsAppUpdateIntegrityError('response_is_not_windows_installer'), exc
                                exc = None
                                del exc







def windows_update_cache_dir(data_dir = None):
    '''Return the update cache below the persistent per-user MKCards directory.'''
    root = Path(data_dir).expanduser().resolve()
    destination = root / 'updates'
    destination.mkdir(parents = True, exist_ok = True)
    return destination


def download_windows_update_installer(download_url = None, *, destination_dir, release_identity, expected_sha256, progress_callback, timeout_s, max_bytes, opener):
    '''Stream a Windows installer atomically and verify its type and SHA-256.'''
    if not _is_safe_download_url(download_url):
        raise WindowsAppUpdateError('unsafe_download_url')
    suffix = _installer_suffix(download_url)
# WARNING: Decompyle incomplete


def launch_windows_update_installer(installer_path = None, *, parent_pid, trace_session, installer_sha256, version_code, platform_name, popen):
    '''Launch the verified installer detached so it survives the app closing.'''
    if not platform_name:
        platform_name
    platform_value = str(sys.platform).strip().lower()
    if not platform_value.startswith('win'):
        raise WindowsAppUpdateError('windows_installer_platform_invalid')
    path = Path(installer_path).expanduser().resolve()
    if not path.is_file():
        raise WindowsAppUpdateError('windows_installer_missing')
    suffix = path.suffix.lower()
    if suffix not in _WINDOWS_INSTALLER_SUFFIXES:
        raise WindowsAppUpdateError('windows_installer_extension_invalid')
    _validate_windows_installer(path, suffix)
    if not parent_pid:
        parent_pid
    resolved_parent_pid = int(os.getpid())
    if suffix == '.exe':
        command = [
            str(path),
            '--update',
            '--parent-pid',
            str(resolved_parent_pid)]
    else:
        command = [
            'msiexec.exe',
            '/i',
            str(path),
            '/passive',
            '/norestart']
    launch_environment = os.environ.copy()
    if trace_session and suffix == '.exe':
        if not trace_session.get('ingest_url'):
            trace_session.get('ingest_url')
        trace_url = str('').strip()
        if not trace_session.get('trace_id'):
            trace_session.get('trace_id')
        trace_id = str('').strip()
        if not trace_session.get('trace_token'):
            trace_session.get('trace_token')
        trace_token = str('').strip()
        if not installer_sha256:
            installer_sha256
        normalized_sha256 = str('').strip().lower()
        
        try:
            if not version_code:
                version_code
            normalized_version_code = int(0)
            uuid.UUID(trace_id)
            parsed_trace_url = urlparse(trace_url)
            if _is_safe_download_url(trace_url) and parsed_trace_url.query and parsed_trace_url.fragment and parsed_trace_url.path.endswith('/updates/windows/trace') and _SHA256_RE.fullmatch(normalized_sha256) and normalized_version_code <= 0 and trace_token or len(trace_token) > 4096:
                raise WindowsAppUpdateError('windows_update_trace_session_invalid')
            launch_environment.update({
                'MKCARDS_UPDATE_TRACE_URL': trace_url,
                'MKCARDS_UPDATE_TRACE_ID': trace_id,
                'MKCARDS_UPDATE_TRACE_TOKEN': trace_token,
                'MKCARDS_UPDATE_TRACE_SETUP_SHA256': normalized_sha256,
                'MKCARDS_UPDATE_TRACE_VERSION_CODE': str(normalized_version_code) })
            creationflags = int(getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)) | int(getattr(subprocess, 'DETACHED_PROCESS', 0))
            
            try:
                process = popen(command, close_fds = True, creationflags = creationflags, cwd = str(path.parent), env = launch_environment)
                if not getattr(process, 'pid', 0):
                    getattr(process, 'pid', 0)
                return int(0)
                except (TypeError, ValueError, AttributeError):
                    exc = None
                    raise WindowsAppUpdateError('windows_update_trace_session_invalid'), exc
                    exc = None
                    del exc
            except Exception:
                exc = None
                raise WindowsAppUpdateError('windows_installer_launch_failed'), exc
                exc = None
                del exc



__all__ = [
    'MAX_WINDOWS_INSTALLER_BYTES',
    'WindowsAppUpdateError',
    'WindowsAppUpdateIntegrityError',
    'WindowsInstallerDownload',
    'download_windows_update_installer',
    'launch_windows_update_installer',
    'windows_update_cache_dir']
