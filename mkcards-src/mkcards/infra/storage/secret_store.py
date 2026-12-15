# Source Generated with Decompyle++
# File: secret_store.pyc (Python 3.12)

from __future__ import annotations
import base64
import hashlib
import secrets
from dataclasses import dataclass, field
from typing import Any, Callable, Protocol
from mkcards.infra.customer_device_identity import EncryptedCustomerDeviceIdentityProvider
from mkcards.infra.customer_hardware_binding import CustomerHardwareBinding, CustomerHardwareBindingPort
from mkcards.infra.storage.secret_store import SecretStore
_ADMIN_DEVICE_ENROLLMENT_PROOF_CONTEXT = 'MKCARDS-ADMIN-DEVICE-ENROLLMENT-V1'

class CustomerAuthAPI(Protocol):
    
    def register_customer_account(self = None, **kwargs):
        pass

    
    def request_customer_login_challenge(self = None, **kwargs):
        pass

    
    def enroll_admin_customer_device(self = None, **kwargs):
        pass

    
    def login_customer(self = None, **kwargs):
        pass

    
    def authorize_customer_router(self = None, **kwargs):
        pass

    
    def list_customer_routers(self = None, **kwargs):
        pass

    
    def remove_customer_router(self = None, **kwargs):
        pass

    
    def discover_customer_router_transfer_candidates(self = None, **kwargs):
        pass

    
    def create_customer_router_transfer_request(self = None, **kwargs):
        pass

    
    def change_customer_password(self = None, **kwargs):
        pass

    
    def logout_customer(self = None, **kwargs):
        pass

    
    def enroll_customer_biometric(self = None, **kwargs):
        pass

    
    def configure_customer_request_proof(self = None, **kwargs):
        pass


CustomerAuthSession = <NODE:12>()

class CustomerAuthCoordinator:
    _SESSION_KEY = 'customer_auth_session_v2'
    
    def __init__(self = None, api = None, secret_store = None, *, identity_provider, hardware_binding_provider):
        self._api = api
        self._secret_store = secret_store
        if not identity_provider:
            identity_provider
        self._identity = EncryptedCustomerDeviceIdentityProvider(secret_store)
        self._hardware_binding_provider = hardware_binding_provider

    
    def _configure_session_proof(self = None, session = None):
        configure = getattr(self._api, 'configure_customer_request_proof', None)
    # WARNING: Decompyle incomplete

    
    def _hardware_binding(self = None):
        pass
    # WARNING: Decompyle incomplete

    device_identifier = (lambda self = None: self._identity.get_or_create().device_identifier)()
    
    def replace_api(self = None, api = None):
        '''Use refreshed transport settings without replacing local identity/session state.'''
        self._api = api
        self.load_session()

    
    def register(self = None, *, platform, hardware_binding_consent, app_version, **customer):
        if not hardware_binding_consent:
            raise ValueError('customer_hardware_binding_consent_required')
        identity = self._identity.get_or_create()
        hardware = self._hardware_binding()
    # WARNING: Decompyle incomplete

    
    def login(self = None, *, login, password, app_version, platform):
        pass
    # WARNING: Decompyle incomplete

    _admin_device_enrollment_proof_message = (lambda *: if not login:
loginif not device_identifier:
device_identifierif not hardware_identifier_type:
hardware_identifier_typeif not hardware_identifier_hash:
hardware_identifier_hashif not platform:
platformif not device_proof_nonce:
device_proof_nonce'\n'.join((_ADMIN_DEVICE_ENROLLMENT_PROOF_CONTEXT, str('').strip().lower(), str('').strip().upper(), str('').strip().lower(), str('').strip().lower(), str('').strip().lower(), str('').strip())))()
    _error_has_reason = (lambda error = None, expected = None: pass# WARNING: Decompyle incomplete
)()
    _platform_for_hardware_binding = (lambda binding = None, *, preferred: if not preferred:
preferrednormalized = str('').strip().lower()if normalized in frozenset({'android', 'windows'}):
normalizedif not binding.identifier_type:
binding.identifier_typeidentifier_type = None('').strip().lower()if identifier_type.startswith('android_'):
'android''windows')()
    
    def login_with_biometric(self = None, *, login, biometric_key_id, biometric_signer, app_version, progress):
        pass
    # WARNING: Decompyle incomplete

    _session_from_response = (lambda response = None, fallback_device_identifier = None: proof = response.get('request_proof')proof = proof if isinstance(proof, dict) else { }if not response.get('session_token'):
response.get('session_token')if not response.get('customer_id'):
response.get('customer_id')if not response.get('customer_name'):
response.get('customer_name')if not response.get('account_mode'):
response.get('account_mode')if not response.get('max_routers'):
response.get('max_routers')if not response.get('device_identifier'):
response.get('device_identifier')if not response.get('expires_at'):
response.get('expires_at')if not proof.get('key_id'):
proof.get('key_id')if not str('').strip():
str('').strip()if not proof.get('secret'):
proof.get('secret')if not str('').strip():
str('').strip()if not proof.get('version'):
proof.get('version')if not str('').strip():
str('').strip()session = CustomerAuthSession(session_token = str(''), customer_id = int(0), customer_name = str(''), account_mode = str('single'), max_routers = max(1, int(1)), device_identifier = str(fallback_device_identifier), expires_at = str(''), request_proof_key_id = None, request_proof_secret = None, request_proof_version = None)if session.session_token or session.customer_id <= 0:
raise ValueError('customer_auth_response_invalid')session)()
    
    def load_session(self = None):
        payload = self._secret_store.get_json(self._SESSION_KEY)
        if not payload:
            self._configure_session_proof(None)
            return None
    # WARNING: Decompyle incomplete

    
    def clear_session(self = None):
        self._secret_store.delete(self._SESSION_KEY)
        self._configure_session_proof(None)

    
    def authorize_router(self = None, session = None, *, raw_router_identifier, router_name, app_version):
        if not raw_router_identifier:
            raw_router_identifier
        normalized = str('').strip()
        if not normalized:
            raise ValueError('customer_router_identifier_required')
        router_identifier_hash = hashlib.sha256(normalized.encode('utf-8')).hexdigest()
        if not router_name:
            router_name
        if not str('').strip():
            str('').strip()
        return self._api.authorize_customer_router(session_token = session.session_token, router_identifier_hash = router_identifier_hash, router_name = None, app_version = app_version)

    _router_transfer_payload = (lambda routers = None: payload = []seen = set()for raw_identifier, router_name in routers:
if not raw_identifier:
raw_identifiernormalized = str('').strip()if not normalized:
continuerouter_hash = hashlib.sha256(normalized.encode('utf-8')).hexdigest()if router_hash in seen:
continueseen.add(router_hash)if not router_name:
router_nameif not str('').strip():
str('').strip()payload.append({
'router_identifier_hash': router_hash,
'router_name': None })payload)()
    
    def discover_router_transfer_candidates(self = None, session = None, *, routers, app_version):
        payload = self._router_transfer_payload(routers)
        if not payload:
            return {
                'available_slots': session.max_routers,
                'active_routers': 0,
                'pending_routers': 0,
                'max_routers': session.max_routers,
                'candidates': [] }
        return None._api.discover_customer_router_transfer_candidates(session_token = session.session_token, routers = payload, app_version = app_version)

    
    def create_router_transfer_request(self = None, session = None, *, routers, app_version):
        payload = self._router_transfer_payload(routers)
        if not payload:
            raise ValueError('customer_router_transfer_empty')
        return self._api.create_customer_router_transfer_request(session_token = session.session_token, routers = payload, app_version = app_version)

    
    def list_routers(self = None, session = None, *, app_version):
        return self._api.list_customer_routers(session_token = session.session_token, app_version = app_version)

    
    def remove_router(self = None, session = None, *, binding_id, app_version):
        return self._api.remove_customer_router(session_token = session.session_token, binding_id = int(binding_id), app_version = app_version)

    
    def change_password(self = None, session = None, *, current_password, new_password, app_version):
        return self._api.change_customer_password(session_token = session.session_token, current_password = current_password, new_password = new_password, app_version = app_version)

    
    def logout(self = None, session = None):
        
        try:
            self.clear_session()
            return self._api.logout_customer(session_token = session.session_token)
        except:
            self.clear_session()


    
    def enroll_biometric(self = None, session = None, *, biometric_key_id, biometric_public_key, app_version):
        return self._api.enroll_customer_biometric(session_token = session.session_token, biometric_key_id = biometric_key_id, biometric_public_key = biometric_public_key, app_version = app_version)


