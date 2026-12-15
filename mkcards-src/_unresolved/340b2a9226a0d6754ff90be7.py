# Source Generated with Decompyle++
# File: 340b2a9226a0d6754ff90be7.pyc (Python 3.12)

from __future__ import annotations
import re
from typing import Any
from urllib import parse
DEVICE_TYPE_MIKROTIK = 'mikrotik'
_USAGE_REPORT_QUOTA_CAPABILITY = 'usage_report_quota_v1'
_SHA256_RE = re.compile('[0-9a-f]{64}')

def _clean_text(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        text


def _card_addition_usage_fields(*, cards_count, usage_protocol, operation_id, manifest_sha256, attempted_count, succeeded_count, unknown_count):
    '''Validate optional quota fields carried by the usage-report request.

    Absence means the legacy statistics contract. Presence is deliberately
    all-or-nothing so a partially integrated caller cannot create an ambiguous
    quota row. The manifest is already a digest; card credentials and card
    identifiers are not accepted by this interface.
    '''
    values = (usage_protocol, operation_id, manifest_sha256, attempted_count, succeeded_count, unknown_count)
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(values()):
        return { }
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(values()):
        raise ValueError('client_api_usage_quota_fields_incomplete')
    if type(usage_protocol) is not int or usage_protocol != 1:
        raise ValueError('client_api_usage_protocol_invalid')
    resolved_operation_id = _clean_text(operation_id)
# WARNING: Decompyle incomplete


class ClientActionsMixin:
    
    def register_customer_account(self = None, *, full_name, email, phone, password, requested_mode, device_identifier, device_public_key, hardware_identifier_type, hardware_identifier_hash, hardware_binding_consent, platform, country, city, business_name, client_device_name, app_version):
        '''Submit the additive customer-account flow without touching legacy auth.'''
        pass
    # WARNING: Decompyle incomplete

    
    def request_customer_login_challenge(self = None, *, login, device_identifier, hardware_identifier_type, hardware_identifier_hash, app_version):
        return self._send_json('POST', '/api/client/v2/customer-auth/challenge', self._attach_client_build_payload({
            'login': login,
            'device_identifier': device_identifier,
            'hardware_identifier_type': hardware_identifier_type,
            'hardware_identifier_hash': hardware_identifier_hash,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'device_challenge_v1')))

    
    def enroll_admin_customer_device(self = None, *, login, password, device_identifier, device_public_key, hardware_identifier_type, hardware_identifier_hash, platform, device_proof_nonce, device_proof_signature, app_version):
        '''Bind the first device to an account already created by administration.'''
        return self._send_json('POST', '/api/client/v2/customer-auth/admin-enroll-device', self._attach_client_build_payload({
            'login': login,
            'password': password,
            'device_identifier': device_identifier,
            'device_public_key': device_public_key,
            'hardware_identifier_type': hardware_identifier_type,
            'hardware_identifier_hash': hardware_identifier_hash,
            'hardware_binding_consent': True,
            'platform': platform,
            'device_proof_nonce': device_proof_nonce,
            'device_proof_signature': device_proof_signature,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'customer_admin_device_enrollment_v1', 'device_challenge_v1')))

    
    def login_customer(self = None, *, login, password, device_identifier, hardware_identifier_type, hardware_identifier_hash, challenge_id, signature, biometric_key_id, biometric_signature, app_version):
        '''Complete password or biometric login after signing a server challenge.'''
        return self._send_json('POST', '/api/client/v2/customer-auth/login', self._attach_client_build_payload({
            'login': login,
            'password': password,
            'device_identifier': device_identifier,
            'hardware_identifier_type': hardware_identifier_type,
            'hardware_identifier_hash': hardware_identifier_hash,
            'challenge_id': challenge_id,
            'signature': signature,
            'biometric_key_id': biometric_key_id,
            'biometric_signature': biometric_signature,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'device_challenge_v1')))

    
    def enroll_customer_biometric(self = None, *, session_token, biometric_key_id, biometric_public_key, app_version):
        return self._send_json('POST', '/api/client/v2/customer-auth/biometric/enroll', self._attach_client_build_payload({
            'session_token': session_token,
            'biometric_key_id': biometric_key_id,
            'biometric_public_key': biometric_public_key,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'android_biometric_v1')))

    
    def authorize_customer_router(self = None, *, session_token, router_identifier_hash, router_name, app_version):
        '''Consume one customer router slot without transmitting router credentials.'''
        return self._send_json('POST', '/api/client/v2/customer-routers/authorize', self._attach_client_build_payload({
            'session_token': session_token,
            'router_identifier_hash': router_identifier_hash,
            'router_name': router_name,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'customer_router_slots_v1')))

    
    def list_customer_routers(self = None, *, session_token, app_version):
        return self._send_json('POST', '/api/client/v2/customer-routers/list', self._attach_client_build_payload({
            'session_token': session_token,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'customer_router_management_v1')))

    
    def remove_customer_router(self = None, *, session_token, binding_id, app_version):
        return self._send_json('POST', f'''/api/client/v2/customer-routers/{int(binding_id)}/remove''', self._attach_client_build_payload({
            'session_token': session_token,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'customer_router_management_v1')))

    
    def discover_customer_router_transfer_candidates(self = None, *, session_token, routers, app_version):
        return self._send_json('POST', '/api/client/v2/customer-router-transfers/candidates', self._attach_client_build_payload({
            'session_token': session_token,
            'routers': routers }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'customer_router_transfer_v1')))

    
    def create_customer_router_transfer_request(self = None, *, session_token, routers, app_version):
        return self._send_json('POST', '/api/client/v2/customer-router-transfers', self._attach_client_build_payload({
            'session_token': session_token,
            'routers': routers }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'customer_router_transfer_v1')))

    
    def change_customer_password(self = None, *, session_token, current_password, new_password, app_version):
        return self._send_json('POST', '/api/client/v2/customer-auth/change-password', self._attach_client_build_payload({
            'session_token': session_token,
            'current_password': current_password,
            'new_password': new_password,
            'app_version': app_version }, app_version = app_version, extra_capabilities = ('customer_auth_v2', 'customer_password_change_v1')))

    
    def logout_customer(self = None, *, session_token):
        return self._send_json('POST', '/api/client/v2/customer-auth/logout', self._attach_client_build_payload({
            'session_token': session_token }, extra_capabilities = ('customer_auth_v2',)))

    
    def check_account(self = None, *, raw_identifier, account_id_hash, app_version, client_device_name):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        mikrotik_device_id_hash = self.build_account_id_hash(raw_identifier) if raw_identifier else resolved_hash
        return self._send_json('POST', '/api/client/check-account', self._attach_client_build_payload({
            'account_id_hash': resolved_hash,
            'device_type': DEVICE_TYPE_MIKROTIK,
            'mikrotik_device_id_hash': mikrotik_device_id_hash,
            'app_version': app_version,
            'client_device_name': client_device_name }, app_version = app_version))

    
    def register_trial(self = None, *, device_type, customer_name, customer_phone, raw_identifier, account_id_hash, app_version, client_device_name):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        return self._send_json('POST', '/api/client/register-trial', self._attach_client_build_payload({
            'device_type': device_type,
            'account_id_hash': resolved_hash,
            'customer_name': customer_name,
            'customer_phone': customer_phone,
            'app_version': app_version,
            'client_device_name': client_device_name }, app_version = app_version))

    
    def heartbeat(self = None, session_token = None):
        return self._send_json('POST', '/api/session/heartbeat', self._attach_client_build_payload({
            'session_token': session_token }))

    
    def logout(self = None, session_token = None):
        _is_android_client_runtime = _is_android_client_runtime
        import mikrocards_client_api
        payload = {
            'session_token': session_token }
        if _is_android_client_runtime():
            payload = self._attach_client_build_payload(payload)
        return self._send_json('POST', '/api/session/logout', payload)

    
    def render_batch_pdf(self = None, *, session_token, render_payload, account_id_hash):
        if not session_token:
            session_token
        if not account_id_hash:
            account_id_hash
        if not str('').strip():
            str('').strip()
        return self._send_bytes('POST', '/api/client/render-batch-pdf', self._attach_client_build_payload({
            'session_token': str('').strip(),
            'account_id_hash': None,
            'render_payload': render_payload if isinstance(render_payload, dict) else { } }, extra_capabilities = self._render_payload_capabilities(render_payload)))

    
    def get_admin_contact(self = None):
        return self._send_json('GET', '/api/client/admin-contact')

    
    def fetch_app_update_manifest(self = None, path = None):
        '''Fetch the public update manifest through the existing pinned transport.'''
        if not path:
            path
        normalized_path = str('').strip()
        parsed_path = parse.urlsplit(normalized_path)
        if normalized_path.startswith('/') and normalized_path.startswith('//') and parsed_path.scheme and parsed_path.netloc or parsed_path.fragment:
            raise ValueError('app_update_manifest_path_invalid')
        return self._send_json('GET', normalized_path)

    
    def submit_feedback(self = None, *, session_token, message, raw_identifier, account_id_hash):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        return self._send_json('POST', '/api/client/feedback', self._attach_client_build_payload({
            'session_token': session_token,
            'account_id_hash': resolved_hash,
            'message': message }))

    
    def submit_purchase_request(self = None, *, session_token, raw_identifier, account_id_hash):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        return self._send_json('POST', '/api/client/purchase-request', self._attach_client_build_payload({
            'session_token': session_token,
            'account_id_hash': resolved_hash,
            'raw_identifier': raw_identifier }))

    
    def submit_usage_report(self = None, *, session_token, raw_identifier, account_id_hash, customer_name, customer_phone, plan_name, cards_count, print_date, note, usage_protocol, operation_id, manifest_sha256, attempted_count, succeeded_count, unknown_count):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        operation_fields = _card_addition_usage_fields(cards_count = int(cards_count), usage_protocol = usage_protocol, operation_id = operation_id, manifest_sha256 = manifest_sha256, attempted_count = attempted_count, succeeded_count = succeeded_count, unknown_count = unknown_count)
        payload = {
            'session_token': _clean_text(session_token),
            'raw_identifier': _clean_text(raw_identifier),
            'account_id_hash': resolved_hash,
            'customer_name': customer_name,
            'customer_phone': customer_phone,
            'plan_name': plan_name,
            'cards_count': int(cards_count),
            'print_date': print_date,
            'note': note }
        payload.update(operation_fields)
        if operation_fields:
            return self._send_json('POST', '/api/client/usage-report', self._attach_client_build_payload(payload, extra_capabilities = (_USAGE_REPORT_QUOTA_CAPABILITY,)))
        return self._send_json('POST', '/api/client/usage-report', None(self._attach_client_build_payload, extra_capabilities = payload))

    
    def submit_security_event(self = None, *, session_token, account_id_hash, report, app_version):
        '''Submit an event for the current router session using its request proof.'''
        return self._send_json('POST', '/api/client/security-event', self._attach_client_build_payload({
            'session_token': session_token,
            'account_id_hash': account_id_hash,
            'app_version': app_version,
            'security_report': dict(report) }, app_version = app_version))

    
    def submit_client_error(self = None, *, message, raw_identifier, account_id_hash, device_type, app_version, client_mobile_name, client_mobile_type, client_mobile_serial, context, error_code, details, stack_trace):
        resolved_hash = None
        if raw_identifier or account_id_hash:
            resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        session_token = self._request_proof_session_token_for_actions()
        return self._send_client_error_payload(self._attach_client_build_payload({
            'session_token': session_token,
            'account_id_hash': resolved_hash,
            'device_type': device_type,
            'app_version': app_version,
            'client_mobile_name': client_mobile_name,
            'client_mobile_type': client_mobile_type,
            'client_mobile_serial': client_mobile_serial,
            'context': context,
            'error_code': error_code,
            'message': message,
            'details': details,
            'stack_trace': stack_trace }, app_version = app_version))

    
    def create_windows_update_trace_session(self = None, *, setup_sha256, version_code):
        '''Issue a short-lived, telemetry-only token for the detached installer.'''
        _is_windows_client_runtime = _is_windows_client_runtime
        import mikrocards_client_api
        reporter = self
        if _is_windows_client_runtime():
            proof = self._diagnostic_request_proof()
            if not proof.get('session_token') and proof.get('secret') or proof.get('key_id'):
                return { }
            reporter = None.security_event_reporter_snapshot()
            reporter._security_event_request_proof = proof
        session_token = reporter._request_proof_session_token_for_actions()
        if not setup_sha256:
            setup_sha256
        return reporter._send_json('POST', '/api/client/windows-update-trace/session', self._attach_client_build_payload({
            'session_token': session_token,
            'setup_sha256': str('').strip().lower(),
            'version_code': int(version_code) }))

    
    def list_feedback(self = None, *, session_token, raw_identifier, account_id_hash):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        return self._send_json('POST', '/api/client/feedback/list', self._attach_client_build_payload({
            'session_token': session_token,
            'account_id_hash': resolved_hash }))

    
    def list_purchase_requests(self = None, *, session_token, raw_identifier, account_id_hash):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        return self._send_json('POST', '/api/client/purchase-request/list', self._attach_client_build_payload({
            'session_token': session_token,
            'account_id_hash': resolved_hash }))

    
    def list_renewal_invoices(self = None, *, session_token, raw_identifier, account_id_hash):
        resolved_hash = self.resolve_account_id_hash(raw_identifier = raw_identifier, account_id_hash = account_id_hash)
        return self._send_json('POST', '/api/client/renewal-invoice/list', self._attach_client_build_payload({
            'session_token': session_token,
            'account_id_hash': resolved_hash }))

    
    def login_existing_or_register_trial(self = None, *, device_type, raw_identifier, account_id_hash, customer_name, customer_phone, app_version, client_device_name):
        account_response = self.check_account(raw_identifier = raw_identifier, account_id_hash = account_id_hash, app_version = app_version, client_device_name = client_device_name)
        if account_response.get('found'):
            return account_response
        if None.get('reason') != 'account_not_found':
            return account_response
        if not None:
            raise ValueError('customer_name is required when account is not found')
        return self.register_trial(device_type = device_type, customer_name = customer_name, customer_phone = customer_phone, raw_identifier = raw_identifier, account_id_hash = account_id_hash, app_version = app_version, client_device_name = client_device_name)


