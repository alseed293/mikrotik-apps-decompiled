# Source Generated with Decompyle++
# File: 7761b6229ffda19fc2740694.pyc (Python 3.12)

from __future__ import annotations
import base64
import ipaddress
import json
import re
import uuid
from pathlib import Path
from typing import Any, Callable
_CLOUD_FILE_JOBS_PATH = '/api/client/cloud-files/jobs'
_CLOUD_FILE_JOB_STATUS_PATH = '/api/client/cloud-files/jobs/status'
_CLOUD_FILE_ARTIFACT_PATH = '/api/client/cloud-files/jobs/artifact'
_CLOUD_FILE_HOTSPOT_DEPLOY_PATH = '/api/client/cloud-files/hotspot/deploy'
_CLOUD_FILE_HOTSPOT_ROLLBACK_PATH = '/api/client/cloud-files/hotspot/rollback'
_CLOUD_ROUTER_PROVISION_PATH = '/api/client/cloud/routers/provision'
_CLOUD_ROUTER_DETAILS_PATH = '/api/client/cloud/routers/details'
_CLOUD_ROUTER_RECOVER_CONNECTION_PATH = '/api/client/cloud/routers/recover-connection'
_CLOUD_BROWSER_SESSIONS_PATH = '/api/client/cloud-browser/sessions'
_CLOUD_BROWSER_REVOKE_PATH = '/api/client/cloud-browser/sessions/revoke'
_CLOUD_BROWSER_RELAY_SESSIONS_PATH = '/api/client/cloud-browser/relay/sessions'
_CLOUD_BROWSER_RELAY_REQUESTS_PATH = '/api/client/cloud-browser/relay/requests'
_CLOUD_BROWSER_RELAY_REVOKE_PATH = '/api/client/cloud-browser/relay/sessions/revoke'
_CLOUD_BROWSER_RELAY_PATHS = frozenset({
    _CLOUD_BROWSER_RELAY_SESSIONS_PATH,
    _CLOUD_BROWSER_RELAY_REQUESTS_PATH,
    _CLOUD_BROWSER_RELAY_REVOKE_PATH})
_CLOUD_RELAY_MAX_REQUEST_BYTES = 1048576
_CLOUD_RELAY_MAX_RESPONSE_BYTES = 16777216
_CLOUD_RELAY_MAX_HEADER_BYTES = 65536
_CLOUD_RELAY_MAX_JSON_BYTES = ((_CLOUD_RELAY_MAX_RESPONSE_BYTES + 2) // 3) * 4 + _CLOUD_RELAY_MAX_HEADER_BYTES * 6 + 4096
_CLOUD_FILE_ENVELOPE_MAGIC = b'MKCARDS-CLOUD-FILE-V1\n'
CLOUD_FILE_DOWNLOAD_CHUNK_SIZE = 4194304
_CLOUD_BROWSER_PRIVATE_NETWORKS = (lambda .0: pass# WARNING: Decompyle incomplete
)(('10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16')())

def _normalize_cloud_browser_address(address = None):
    '''Keep browser targets inside explicit RFC1918 IPv4 ranges.'''
    pass
# WARNING: Decompyle incomplete


def _normalize_cloud_browser_port(port = None):
    if isinstance(port, bool) or str(port).strip() not in frozenset({'80', '443'}):
        raise ValueError('cloud_browser_port_invalid')
    return int(port)


def _normalize_cloud_browser_session_id(session_id = None):
    if not session_id:
        session_id
    normalized = str('').strip()
# WARNING: Decompyle incomplete


def _normalize_cloud_relay_token(value = None):
    pass
# WARNING: Decompyle incomplete


def _normalize_cloud_relay_request(method = None, path = None, headers = None, body = ('method', 'str', 'path', 'str', 'headers', 'object', 'body', 'bytes', 'return', 'tuple[str, str, list[list[str]], bytes]')):
    if isinstance(method, str) or method.upper() not in frozenset({'GET', 'PUT', 'HEAD', 'POST', 'PATCH', 'DELETE', 'OPTIONS'}):
        raise ValueError('cloud_relay_method_invalid')
    if isinstance(path, str) and path.startswith('/') and path.startswith('//') and len(path) > 8192 and path.isascii() and (lambda .0: pass# WARNING: Decompyle incomplete
)(path()) and '\\' in path or '#' in path:
        raise ValueError('cloud_relay_path_invalid')
    normalized_headers = _normalize_cloud_relay_headers(headers)
    if isinstance(body, bytes) or len(body) > _CLOUD_RELAY_MAX_REQUEST_BYTES:
        raise ValueError('cloud_relay_request_body_invalid')
    return (method.upper(), path, normalized_headers, body)


def _normalize_cloud_relay_headers(headers = None):
    if isinstance(headers, (list, tuple)) or len(headers) > 128:
        raise ValueError('cloud_relay_headers_invalid')
    normalized = []
    total = 0
# WARNING: Decompyle incomplete


def _cloud_relay_response_body(value = None):
    limit = ((_CLOUD_RELAY_MAX_RESPONSE_BYTES + 2) // 3) * 4
    if isinstance(value, str) or len(value) > limit:
        raise ValueError('cloud_relay_response_body_invalid')
    
    try:
        decoded = base64.b64decode(value, validate = True)
        if len(decoded) > _CLOUD_RELAY_MAX_RESPONSE_BYTES or base64.b64encode(decoded).decode('ascii') != value:
            raise ValueError('cloud_relay_response_body_invalid')
        return decoded
    except (ValueError, TypeError):
        raise ValueError('cloud_relay_response_body_invalid'), None



def _read_cloud_relay_json_response(response = None, path = None):
    '''Bound and strictly parse only the new relay JSON transport.'''
    limit = _CLOUD_RELAY_MAX_JSON_BYTES if path == _CLOUD_BROWSER_RELAY_REQUESTS_PATH else 65536
    headers = getattr(response, 'headers', None)
# WARNING: Decompyle incomplete


def _cloud_file_binary_envelope(*, metadata, file_name, file_bytes):
    '''Encode authenticated metadata and a ZIP without putting secrets in headers.'''
    if not file_name:
        file_name
    if not Path(str('hotspot-pages.zip')).name:
        Path(str('hotspot-pages.zip')).name
    raw_file_name = 'hotspot-pages.zip'
    if not (lambda .0: pass# WARNING: Decompyle incomplete
)(raw_file_name()).strip('._'):
        (lambda .0: pass# WARNING: Decompyle incomplete
)(raw_file_name()).strip('._')
    safe_file_name = 'hotspot-pages.zip'
    envelope_metadata = dict(metadata)
    envelope_metadata['archive_name'] = safe_file_name
    metadata_bytes = json.dumps(envelope_metadata, ensure_ascii = False, separators = (',', ':'), sort_keys = True).encode('utf-8')
    if len(metadata_bytes) > 65536:
        raise ValueError('cloud_file_metadata_too_large')
    return b''.join((_CLOUD_FILE_ENVELOPE_MAGIC, len(metadata_bytes).to_bytes(4, byteorder = 'big', signed = False), metadata_bytes, bytes(file_bytes)))


class CloudClientAPIMixin:
    '''Cloud endpoints kept separate so the protected core stays below trial limits.'''
    
    def create_cloud_device_relay_session(self = None, *, session_token, router_uid, address, port):
        if not router_uid:
            router_uid
        uid = str('').strip().casefold()
        if not uid:
            raise ValueError('cloud_router_uid_required')
        normalized_port = _normalize_cloud_browser_port(port)
        if normalized_port != 80:
            raise ValueError('cloud_relay_port_invalid')
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_BROWSER_RELAY_SESSIONS_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': uid,
            'address': _normalize_cloud_browser_address(address),
            'port': normalized_port }))

    
    def request_cloud_device_relay(self = None, *, session_token, session_id, relay_token, method, path, headers, body):
        (method, path, headers, body) = _normalize_cloud_relay_request(method, path, headers, body)
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_BROWSER_RELAY_REQUESTS_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'session_id': _normalize_cloud_browser_session_id(session_id),
            'relay_token': _normalize_cloud_relay_token(relay_token),
            'method': method,
            'path': path,
            'headers': headers,
            'body_base64': base64.b64encode(body).decode('ascii') }))

    
    def revoke_cloud_device_relay_session(self = None, *, session_token, session_id, relay_token):
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_BROWSER_RELAY_REVOKE_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'session_id': _normalize_cloud_browser_session_id(session_id),
            'relay_token': _normalize_cloud_relay_token(relay_token) }))

    
    def create_cloud_device_browser_session(self = None, *, session_token, router_uid, address, port):
        if not router_uid:
            router_uid
        normalized_uid = str('').strip().casefold()
        if not normalized_uid:
            raise ValueError('cloud_router_uid_required')
        normalized_address = _normalize_cloud_browser_address(address)
        normalized_port = _normalize_cloud_browser_port(port)
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_BROWSER_SESSIONS_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': normalized_uid,
            'address': normalized_address,
            'port': normalized_port }))

    
    def revoke_cloud_device_browser_session(self = None, *, session_token, session_id):
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_BROWSER_REVOKE_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'session_id': _normalize_cloud_browser_session_id(session_id) }))

    
    def create_cloud_file_job(self = None, *, session_token, router_uid, operation, profile_id, profile_name, idempotency_key):
        if not operation:
            operation
        normalized_operation = str('').strip().lower()
        if normalized_operation not in frozenset({'hotspot_snapshot', 'usermanager_snapshot'}):
            raise ValueError('cloud_file_operation_invalid')
        if not router_uid:
            router_uid
        normalized_router_uid = str('').strip().lower()
        if not normalized_router_uid:
            raise ValueError('cloud_router_uid_required')
        if not session_token:
            session_token
        if not profile_id:
            profile_id
        if not str('').strip():
            str('').strip()
        if not profile_name:
            profile_name
        if not str('').strip():
            str('').strip()
        if not idempotency_key:
            idempotency_key
        if not str('').strip():
            str('').strip()
        return self._send_json('POST', _CLOUD_FILE_JOBS_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': normalized_router_uid,
            'operation': normalized_operation,
            'profile_id': None,
            'profile_name': None,
            'idempotency_key': uuid.uuid4().hex }))

    
    def provision_cloud_router(self = None, *, session_token, router_uid, router_username, router_password, routeros_api_port, routeros_ftp_port):
        if not router_uid:
            router_uid
        normalized_uid = str('').strip().casefold()
        if not router_username:
            router_username
        normalized_username = str('').strip()
        if not normalized_uid:
            raise ValueError('cloud_router_uid_required')
        if not normalized_username:
            raise ValueError('cloud_router_username_required')
        if not router_password:
            router_password
        if not str(''):
            raise ValueError('cloud_router_password_required')
        normalized_api_port = int(routeros_api_port)
        normalized_ftp_port = int(routeros_ftp_port)
        if not  <= 1, normalized_api_port or 1, normalized_api_port <= 65535:
            raise ValueError('cloud_router_api_port_invalid')
        raise ValueError('cloud_router_api_port_invalid')
        if not  <= 1, normalized_ftp_port or 1, normalized_ftp_port <= 65535:
            raise ValueError('cloud_router_ftp_port_invalid')
        raise ValueError('cloud_router_ftp_port_invalid')
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_ROUTER_PROVISION_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': normalized_uid,
            'router_username': normalized_username,
            'router_password': str(router_password),
            'routeros_api_port': normalized_api_port,
            'routeros_ftp_port': normalized_ftp_port }))

    
    def get_cloud_router_details(self = None, *, session_token, router_uid):
        if not router_uid:
            router_uid
        normalized_uid = str('').strip().casefold()
        if not normalized_uid:
            raise ValueError('cloud_router_uid_required')
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_ROUTER_DETAILS_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': normalized_uid }))

    
    def recover_cloud_router_connection(self = None, *, session_token, router_uid, router_username, router_password, routeros_api_port):
        if not router_uid:
            router_uid
        normalized_uid = str('').strip().casefold()
        if not router_username:
            router_username
        normalized_username = str('').strip()
        normalized_api_port = int(routeros_api_port)
        if not normalized_uid:
            raise ValueError('cloud_router_uid_required')
        if not normalized_username:
            raise ValueError('cloud_router_username_required')
        if not router_password:
            router_password
        if not str(''):
            raise ValueError('cloud_router_password_required')
        if not  <= 1, normalized_api_port or 1, normalized_api_port <= 65535:
            raise ValueError('cloud_router_api_port_invalid')
        raise ValueError('cloud_router_api_port_invalid')
        if not session_token:
            session_token
        return self._send_json('POST', _CLOUD_ROUTER_RECOVER_CONNECTION_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': normalized_uid,
            'router_username': normalized_username,
            'router_password': str(router_password),
            'routeros_api_port': normalized_api_port }))

    
    def get_cloud_file_job(self = None, *, session_token, job_id, wait_seconds, request_deadline):
        if not job_id:
            job_id
        normalized_job_id = str('').strip()
        if not normalized_job_id:
            raise ValueError('cloud_file_job_id_required')
    # WARNING: Decompyle incomplete

    
    def download_cloud_file_artifact(self = None, *, session_token, job_id, max_bytes):
        if not job_id:
            job_id
        normalized_job_id = str('').strip()
        if not normalized_job_id:
            raise ValueError('cloud_file_job_id_required')
        if not session_token:
            session_token
        return self._send_bytes('POST', _CLOUD_FILE_ARTIFACT_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'job_id': normalized_job_id }), accept = 'application/zip, application/octet-stream', max_response_bytes = max(1, int(max_bytes)))

    
    def download_cloud_file_artifact_to_path(self = None, *, session_token, job_id, max_bytes, destination, expected_size, progress):
        '''Stream a Cloud artifact to disk without buffering it in RAM.'''
        if not job_id:
            job_id
        normalized_job_id = str('').strip()
        if not normalized_job_id:
            raise ValueError('cloud_file_job_id_required')
        if not session_token:
            session_token
    # WARNING: Decompyle incomplete

    
    def deploy_cloud_hotspot_archive(self = None, *, session_token, router_uid, profile_id, profile_name, expected_remote_directory, archive_name, archive_bytes, archive_sha256, idempotency_key):
        if not router_uid:
            router_uid
        normalized_router_uid = str('').strip().lower()
        if not profile_id:
            profile_id
        normalized_profile_id = str('').strip()
        if not normalized_router_uid:
            raise ValueError('cloud_router_uid_required')
        if not normalized_profile_id:
            raise ValueError('cloud_hotspot_profile_id_required')
        if not session_token:
            session_token
        if not profile_name:
            profile_name
        if not str('').strip():
            str('').strip()
        if not expected_remote_directory:
            expected_remote_directory
        if not str('').strip():
            str('').strip()
        if not archive_sha256:
            archive_sha256
        if not idempotency_key:
            idempotency_key
        if not str('').strip():
            str('').strip()
        metadata = self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': normalized_router_uid,
            'profile_id': normalized_profile_id,
            'profile_name': None,
            'expected_remote_directory': None,
            'archive_sha256': str('').strip().lower(),
            'idempotency_key': uuid.uuid4().hex })
        if not self._attach_session_binding_payload(metadata):
            self._attach_session_binding_payload(metadata)
        metadata = metadata
        body = _cloud_file_binary_envelope(metadata = metadata, file_name = archive_name, file_bytes = archive_bytes)
        raw_response = self._send_bytes('POST', _CLOUD_FILE_HOTSPOT_DEPLOY_PATH, raw_body = body, content_type = 'application/vnd.mkcards.cloud-file.v1+zip', accept = 'application/json', max_response_bytes = 1048576)
        return self._parse_response_body(raw_response.decode('utf-8', errors = 'replace'))

    
    def rollback_cloud_hotspot_pages(self = None, *, session_token, router_uid, profile_id, deployment_id, idempotency_key):
        if not router_uid:
            router_uid
        normalized_router_uid = str('').strip().lower()
        if not profile_id:
            profile_id
        normalized_profile_id = str('').strip()
        if not normalized_router_uid:
            raise ValueError('cloud_router_uid_required')
        if not normalized_profile_id:
            raise ValueError('cloud_hotspot_profile_id_required')
        if not session_token:
            session_token
        if not deployment_id:
            deployment_id
        if not str('').strip():
            str('').strip()
        if not idempotency_key:
            idempotency_key
        if not str('').strip():
            str('').strip()
        return self._send_json('POST', _CLOUD_FILE_HOTSPOT_ROLLBACK_PATH, self._attach_client_build_payload({
            'session_token': str('').strip(),
            'router_uid': normalized_router_uid,
            'profile_id': normalized_profile_id,
            'deployment_id': None,
            'idempotency_key': uuid.uuid4().hex }))


