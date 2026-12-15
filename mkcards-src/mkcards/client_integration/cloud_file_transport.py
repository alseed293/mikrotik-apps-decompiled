# Source Generated with Decompyle++
# File: cloud_file_transport.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import http.client as http
import os
import re
import secrets
import ssl
import threading
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Mapping, Protocol
from urllib import error as url_error
from runtime_bootstrap import apply_runtime_profile_to_environ
from mikrocards_client_api import MikroCardsClientAPI, MikroCardsClientAPIError
DEFAULT_CLOUD_FILE_BASE_URL = 'https://mkcards.net'
CLOUD_FILE_HTTP_TIMEOUT_SECONDS = 60
CLOUD_FILE_JOB_TIMEOUT_SECONDS = 900
CLOUD_FILE_STATUS_WAIT_SECONDS = 8
CLOUD_FILE_STATUS_RETRY_ATTEMPTS = 3
CLOUD_FILE_STATUS_RETRY_DELAY_SECONDS = 0.5
CLOUD_FILE_PENDING_JOB_TTL_SECONDS = 1800
_MAX_PENDING_DOWNLOADS = 16
_TERMINAL_JOB_STATUSES = frozenset({
    'failed',
    'cancelled',
    'succeeded'})
_VALID_JOB_STATUSES = None(frozenset)

class CloudFileTransportError(RuntimeError):
    pass
# WARNING: Decompyle incomplete


class _CloudFileJobWaitTimeout(CloudFileTransportError):
    """A local interrupted wait, distinct from a failed job's server reason."""
    pass

CloudFileJob = <NODE:12>()
CloudFileArtifact = <NODE:12>()
_PendingCloudDownload = <NODE:12>()

def _is_transient_cloud_transport_error(exc = dataclass(frozen = True, slots = True)):
    '''Recognize typed connection failures without retrying trust/HTTP denials.'''
    pending = [
        exc]
    seen = set()
    transient = False
# WARNING: Decompyle incomplete


class CloudFileApi(Protocol):
    
    def create_cloud_file_job(self = None, **kwargs):
        pass

    
    def get_cloud_file_job(self = None, **kwargs):
        pass

    
    def download_cloud_file_artifact(self = None, **kwargs):
        pass

    
    def deploy_cloud_hotspot_archive(self = None, **kwargs):
        pass

    
    def rollback_cloud_hotspot_pages(self = None, **kwargs):
        pass



def _clean_text(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        text


def _pins_from_env(*names):
    pins = []
# WARNING: Decompyle incomplete


class CloudFileTransport:
    '''Transfer router file artifacts through the authenticated MKCards gateway.

    The desktop/mobile client never receives a VPN target address and never opens
    FTP in cloud mode. It identifies the router only by ``router_uid``; the
    gateway owns the router-to-L2TP mapping and performs the private FTP work.
    '''
    
    def __init__(self = None, api = None, *, poll_interval_seconds, job_timeout_seconds, max_download_bytes, max_upload_bytes, status_retry_attempts, status_retry_delay_seconds, pending_job_ttl_seconds):
        self.api = api
        self.poll_interval_seconds = max(0.05, float(poll_interval_seconds))
        self.job_timeout_seconds = max(1, float(job_timeout_seconds))
        self.max_download_bytes = max(1024, int(max_download_bytes))
        self.max_upload_bytes = max(1024, int(max_upload_bytes))
        self.status_retry_attempts = max(1, min(5, int(status_retry_attempts)))
        self.status_retry_delay_seconds = max(0, min(5, float(status_retry_delay_seconds)))
        self.pending_job_ttl_seconds = max(1, min(1800, float(pending_job_ttl_seconds)))
        self._pending_downloads = { }
        self._pending_downloads_lock = threading.RLock()

    from_client_api_settings = (lambda cls = None, settings = None, *, base_url, resolved_base_url = None: apply_runtime_profile_to_environ()if not _clean_text(base_url):
_clean_text(base_url)if not _clean_text(os.environ.get('MKCARDS_CLOUD_FILE_BASE_URL')):
_clean_text(os.environ.get('MKCARDS_CLOUD_FILE_BASE_URL'))if not _clean_text(os.environ.get('MKCARDS_CLOUD_FILE_DEFAULT_BASE_URL')):
_clean_text(os.environ.get('MKCARDS_CLOUD_FILE_DEFAULT_BASE_URL'))resolved_base_url = DEFAULT_CLOUD_FILE_BASE_URLcloud_leaf_pins = _pins_from_env('MKCARDS_CLOUD_FILE_TLS_PINS', 'MKCARDS_CLOUD_FILE_DEFAULT_TLS_PINS')cloud_spki_pins = _pins_from_env('MKCARDS_CLOUD_FILE_TLS_SPKI_PINS', 'MKCARDS_CLOUD_FILE_DEFAULT_TLS_SPKI_PINS')if not getattr(settings, 'tls_sha256_pins', ()):
getattr(settings, 'tls_sha256_pins', ())fallback_leaf_pins = tuple(())if not getattr(settings, 'tls_spki_sha256_pins', ()):
getattr(settings, 'tls_spki_sha256_pins', ())fallback_spki_pins = tuple(())if not getattr(settings, 'request_timeout_sec', 12):
getattr(settings, 'request_timeout_sec', 12)timeout = float(12)if not cloud_leaf_pins:
cloud_leaf_pinsif not cloud_spki_pins:
cloud_spki_pinsapi = MikroCardsClientAPI(base_url = resolved_base_url, timeout = max(CLOUD_FILE_HTTP_TIMEOUT_SECONDS, timeout), reuse_http_connections = True, tls_sha256_pins = fallback_leaf_pins, tls_spki_sha256_pins = fallback_spki_pins, tls_ca_cert_pem = _clean_text(getattr(settings, 'tls_ca_cert_pem', None)))cls(api))()
    _required = (lambda value = None, reason = None, *, lower, text = None: text = _clean_text(value)# WARNING: Decompyle incomplete
)()
    
    def _wait_for_job(self = None, *, session_token, initial_job, progress, expected_operation):
        job = initial_job
        if not expected_operation:
            expected_operation
        expected_operation = initial_job.operation
        deadline = time.monotonic() + self.job_timeout_seconds
        failures = 0
        delay = self.poll_interval_seconds
    # WARNING: Decompyle incomplete

    
    def _download_snapshot(self = None, *, session_token, router_uid, operation, destination, progress, profile_id, profile_name):
        pass
    # WARNING: Decompyle incomplete

    
    def _download_job_artifact(self = None, *, session_token, job, destination):
        target = Path(destination)
        target.parent.mkdir(parents = True, exist_ok = True)
        temporary = target.with_name(f'''.{target.name}.{secrets.token_hex(6)}.part''')
        download_started_at = time.monotonic()
        download_attempts = 1
    # WARNING: Decompyle incomplete

    
    def download_usermanager_snapshot(self = None, *, session_token, router_uid, destination, progress):
        token = self._required(session_token, 'cloud_session_token_required')
        uid = self._required(router_uid, 'cloud_router_uid_required', lower = True)
        return self._download_snapshot(session_token = token, router_uid = uid, operation = 'usermanager_snapshot', destination = Path(destination), progress = progress)

    
    def download_hotspot_snapshot(self = None, *, session_token, router_uid, profile_id, profile_name, destination, progress):
        token = self._required(session_token, 'cloud_session_token_required')
        uid = self._required(router_uid, 'cloud_router_uid_required', lower = True)
        profile = self._required(profile_id, 'cloud_hotspot_profile_id_required')
        return self._download_snapshot(session_token = token, router_uid = uid, operation = 'hotspot_snapshot', destination = Path(destination), profile_id = profile, profile_name = _clean_text(profile_name), progress = progress)

    
    def deploy_hotspot_archive(self = None, *, session_token, router_uid, profile_id, profile_name, expected_remote_directory, archive_path, progress):
        token = self._required(session_token, 'cloud_session_token_required')
        uid = self._required(router_uid, 'cloud_router_uid_required', lower = True)
        profile = self._required(profile_id, 'cloud_hotspot_profile_id_required')
        path = Path(archive_path)
        if not path.is_file():
            raise CloudFileTransportError('cloud_hotspot_archive_not_found')
        archive_size = path.stat().st_size
        if archive_size <= 0:
            raise CloudFileTransportError('cloud_hotspot_archive_empty')
        if archive_size > self.max_upload_bytes:
            raise CloudFileTransportError('cloud_hotspot_archive_too_large', payload = {
                'max_bytes': self.max_upload_bytes,
                'actual': archive_size })
        archive_bytes = path.read_bytes()
        digest = hashlib.sha256(archive_bytes).hexdigest()
        initial = CloudFileJob.from_payload(self.api.deploy_cloud_hotspot_archive(session_token = token, router_uid = uid, profile_id = profile, profile_name = _clean_text(profile_name), expected_remote_directory = _clean_text(expected_remote_directory), archive_name = path.name, archive_bytes = archive_bytes, archive_sha256 = digest))
        return self._wait_for_job(session_token = token, initial_job = initial, progress = progress)

    
    def rollback_hotspot_pages(self = None, *, session_token, router_uid, profile_id, deployment_id, progress):
        token = self._required(session_token, 'cloud_session_token_required')
        uid = self._required(router_uid, 'cloud_router_uid_required', lower = True)
        profile = self._required(profile_id, 'cloud_hotspot_profile_id_required')
        initial = CloudFileJob.from_payload(self.api.rollback_cloud_hotspot_pages(session_token = token, router_uid = uid, profile_id = profile, deployment_id = _clean_text(deployment_id)))
        return self._wait_for_job(session_token = token, initial_job = initial, progress = progress)


__all__ = [
    'CloudFileArtifact',
    'CloudFileJob',
    'CloudFileTransport',
    'CloudFileTransportError',
    'DEFAULT_CLOUD_FILE_BASE_URL']
