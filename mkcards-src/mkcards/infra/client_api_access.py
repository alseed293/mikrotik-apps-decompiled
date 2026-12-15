# Source Generated with Decompyle++
# File: client_api_access.pyc (Python 3.12)

'''
تكامل عميل MKCards مع الـ Client API الخارجي.

يوفّر هذا الملف طبقة صغيرة فوق `MikroCardsClientAPI` حتى يبقى استخدام
الـ API داخل التطبيق مركزياً: تفويض الدخول، نبض الجلسة، وتسجيل الخروج.
'''
from __future__ import annotations
from dataclasses import dataclass, field, replace
import json
import re
import ssl
from typing import Any
from urllib.error import URLError
from urllib.parse import urlsplit
from mkcards.client_integration.config import DEFAULT_API_BASE_URL
from mkcards.client_integration.cloud_client_api import _normalize_cloud_browser_address, _normalize_cloud_browser_port, _normalize_cloud_browser_session_id, _normalize_cloud_relay_token, _normalize_cloud_relay_request, _normalize_cloud_relay_headers, _cloud_relay_response_body
from mkcards.client_integration.mikrocards_client_api import API_CONNECTION_FAILED_REASON, AuthenticatedServerClock, MikroCardsClientAPI, MikroCardsClientAPIError, _normalize_request_proof_version
from mkcards.infra.access_policy import AccessPolicy, PolicyUnavailable, parse_access_policy
_IDENTIFIER_ONLY_TRIAL_CUSTOMER_NAME = 'MKCards Trial'

class ClientApiAccessError(ValueError):
    pass
# WARNING: Decompyle incomplete


class ClientApiSessionExpiredError(ClientApiAccessError):
    '''الجلسة لم تعد صالحة حسب رد الـ API.'''
    pass


class ClientApiHeartbeatTemporaryError(ClientApiAccessError):
    '''The heartbeat could not reach an available server; no rejection received.'''
    pass

ClientApiSettings = <NODE:12>()
ClientApiSession = <NODE:12>()
ClientApiCloudRouterProvision = <NODE:12>()
ClientApiCloudRouterDetails = <NODE:12>()
ClientApiCloudRouterConnectionRecovery = <NODE:12>()
ClientApiCloudDeviceBrowserSession = <NODE:12>()
ClientApiCloudDeviceRelaySession = <NODE:12>()
ClientApiCloudDeviceRelayResponse = <NODE:12>()

def _cloud_relay_failure(error = dataclass(frozen = True), fallback = dataclass(frozen = True)):
    detail = error.payload.get('detail')
    reason = error.payload.get('reason')
    if isinstance(detail, dict):
        reason = detail.get('reason', reason)
    elif isinstance(detail, str):
        reason = detail
    if not error.status_code in (404, 405):
        error.status_code in (404, 405)
        if isinstance(reason, str):
            isinstance(reason, str)
    unavailable = reason in frozenset({'cloud_relay_disabled', 'cloud_browser_disabled', 'cloud_browser_relay_disabled'})
    if unavailable:
        return ClientApiAccessError('cloud_relay_unavailable')
    return None(ClientApiAccessError)


def _validated_cloud_browser_session(response = dataclass(frozen = True), *, api_base_url, app_session_token):
    '''Accept only a short-lived capability on an isolated browser origin.'''
    pass
# WARNING: Decompyle incomplete

ClientApiAccountProfile = <NODE:12>()
ClientApiAdminContact = <NODE:12>()
ClientApiFeedbackItem = <NODE:12>()
ClientApiPurchaseRequestItem = <NODE:12>()
ClientApiRenewalInvoiceItem = <NODE:12>()
ClientApiUsageReportReceipt = <NODE:12>()

def _clean_text(value = dataclass(frozen = True)):
    if not value:
        value
    text = str('').strip()
    if not text:
        text

_SECURITY_REPORT_SECRET_KEYS = frozenset({
    'cookie',
    'password',
    'set_cookie',
    'access_token',
    'ipsec_secret',
    'trust_permit',
    'authorization',
    'l2tp_password',
    'radius_secret',
    'refresh_token',
    'router_secret',
    'session_token',
    'router_password',
    'l2tp_ipsec_secret',
    'play_integrity_token',
    'request_proof_secret'})
_SECURITY_REPORT_SUMMARY_KEYS = ('security_event_id', 'risk_level', 'risk_score', 'customer_name', 'customer_phone', 'router_identity', 'router_uid', 'router_name', 'router_host', 'router_username', 'router_password_present', 'router_credentials_unreadable', 'event_context')

def _normalize_report_key(value = dataclass(frozen = True)):
    if not value:
        value
    raw = str('').strip()
    with_word_boundaries = re.sub('([a-z0-9])([A-Z])', '\\1_\\2', raw)
    return re.sub('[^a-z0-9]+', '_', with_word_boundaries.lower()).strip('_')


def _sanitize_security_report(value = None):
    '''Remove credential material before either security telemetry transport.'''
    if isinstance(value, dict):
        sanitized = { }
        for key, item in value.items():
            normalized_key = _normalize_report_key(key)
            if normalized_key in _SECURITY_REPORT_SECRET_KEYS or normalized_key.endswith(('_password', '_secret', '_token')):
                continue
            sanitized[key] = _sanitize_security_report(item)
        return sanitized
# WARNING: Decompyle incomplete


def _bounded_security_report_summary(report = None):
    summary = { }
# WARNING: Decompyle incomplete


def _response_detail(payload = None, default = None):
    if not _clean_text(payload.get('detail')):
        _clean_text(payload.get('detail'))
        if not _clean_text(payload.get('message')):
            _clean_text(payload.get('message'))
            if not _clean_text(payload.get('reason')):
                _clean_text(payload.get('reason'))
    return default


def _response_request_proof(payload = None):
    nested = payload.get('request_proof') if isinstance(payload.get('request_proof'), dict) else { }
    if not _clean_text(nested.get('secret')):
        _clean_text(nested.get('secret'))
        if not _clean_text(nested.get('request_proof_secret')):
            _clean_text(nested.get('request_proof_secret'))
            if not _clean_text(payload.get('request_proof_secret')):
                _clean_text(payload.get('request_proof_secret'))
    secret = _clean_text(payload.get('request_hash_secret'))
    if not _clean_text(nested.get('key_id')):
        _clean_text(nested.get('key_id'))
        if not _clean_text(nested.get('request_proof_key_id')):
            _clean_text(nested.get('request_proof_key_id'))
            if not _clean_text(payload.get('request_proof_key_id')):
                _clean_text(payload.get('request_proof_key_id'))
    key_id = _clean_text(payload.get('request_hash_key_id'))
    return (key_id, secret)


def _response_request_proof_version(payload = None):
    nested = payload.get('request_proof') if isinstance(payload.get('request_proof'), dict) else { }
    if not nested.get('version'):
        nested.get('version')
    return _clean_text(payload.get('request_proof_version'))


def _response_access_policy(payload = None, *, previous_policy, previous_plan, preserve_omitted):
    '''Merge business policy without treating schema errors as session expiry.'''
    pass
# WARNING: Decompyle incomplete


def is_client_api_profile_account_missing(profile = None):
    reason = _clean_text(profile.reason)
    if not bool(profile.found):
        not bool(profile.found)
    return reason in frozenset({None, 'account_not_found'})


def is_client_api_profile_access_denied(profile = None):
    if not bool(profile.allowed):
        not bool(profile.allowed)
    return not is_client_api_profile_account_missing(profile)


class ClientApiAccessGate:
    '''واجهة موحدة لتفويض جهاز التطبيق عبر الـ Client API.'''
    
    def __init__(self = None, settings = None):
        self._settings = settings.normalized()
        if not self._settings.base_url:
            self._settings.base_url
        self._api = MikroCardsClientAPI(DEFAULT_API_BASE_URL, timeout = self._settings.request_timeout_sec, tls_sha256_pins = self._settings.tls_sha256_pins, tls_spki_sha256_pins = self._settings.tls_spki_sha256_pins, tls_ca_cert_pem = self._settings.tls_ca_cert_pem)

    settings = (lambda self = None: self._settings)()
    enabled = (lambda self = None: self._settings.enabled)()
    
    def register_customer_account(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def request_customer_login_challenge(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def enroll_admin_customer_device(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def login_customer(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def configure_customer_request_proof(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def authorize_customer_router(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def change_customer_password(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def enroll_customer_biometric(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def logout_customer(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def create_windows_update_trace_session(self = None, **kwargs):
        pass
    # WARNING: Decompyle incomplete

    
    def session_from_customer_router_authorization(self = None, *, raw_identifier, response):
        '''Adapt v2 verification to the existing post-login session contract.'''
        return self._session_from_response(raw_identifier, response)

    
    def authorize(self = None, *, raw_identifier, customer_name, customer_phone, app_version, client_device_name):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        identifier = _clean_text(raw_identifier)
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
        if not _clean_text(customer_name):
            _clean_text(customer_name)
            if not self._settings.customer_name:
                self._settings.customer_name
        resolved_customer_name = identifier
        if not _clean_text(customer_phone):
            _clean_text(customer_phone)
        resolved_customer_phone = self._settings.customer_phone
        
        try:
            if self._settings.auto_trial:
                response = self._api.login_existing_or_register_trial(device_type = self._settings.device_type, raw_identifier = identifier, customer_name = resolved_customer_name, customer_phone = resolved_customer_phone, app_version = app_version, client_device_name = client_device_name)
            else:
                response = self._api.check_account(raw_identifier = identifier, app_version = app_version, client_device_name = client_device_name)
            return self._session_from_response(identifier, response)
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex
            except ValueError:
                ex = None
                raise ClientApiAccessError(str(ex)), ex
                ex = None
                del ex


    
    def register_trial_access(self = None, *, raw_identifier, customer_name, customer_phone, app_version, client_device_name):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        identifier = _clean_text(raw_identifier)
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
        if not _clean_text(customer_name):
            _clean_text(customer_name)
            if not self._settings.customer_name:
                self._settings.customer_name
        resolved_customer_name = identifier
        if not resolved_customer_name:
            raise ClientApiAccessError('customer_name is required when account is not found')
        if not _clean_text(customer_phone):
            _clean_text(customer_phone)
        resolved_customer_phone = self._settings.customer_phone
        
        try:
            response = self._api.register_trial(device_type = self._settings.device_type, raw_identifier = identifier, customer_name = resolved_customer_name, customer_phone = resolved_customer_phone, app_version = app_version, client_device_name = client_device_name)
            return self._session_from_response(identifier, response)
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex
            except ValueError:
                ex = None
                raise ClientApiAccessError(str(ex)), ex
                ex = None
                del ex


    
    def register_identifier_only_trial_access(self = None, *, raw_identifier, app_version, client_device_name):
        '''Register a single-router trial without collecting personal details.

        The legacy server contract still requires a customer name, so the new
        client sends a fixed non-personal technical label.  Deliberately do not
        consult ``settings.customer_name`` or ``settings.customer_phone``.
        '''
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        identifier = _clean_text(raw_identifier)
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
        
        try:
            response = self._api.register_trial(device_type = self._settings.device_type, raw_identifier = identifier, customer_name = _IDENTIFIER_ONLY_TRIAL_CUSTOMER_NAME, customer_phone = None, app_version = app_version, client_device_name = client_device_name)
            return self._session_from_response(identifier, response)
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex
            except ValueError:
                ex = None
                raise ClientApiAccessError(str(ex)), ex
                ex = None
                del ex


    
    def heartbeat(self = None, session_token = None):
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
    # WARNING: Decompyle incomplete

    refresh_session_security = (lambda session = None, response = None: if not isinstance(response, dict):
sessionprevious_policy = None.access_policy# WARNING: Decompyle incomplete
)()
    
    def logout(self = None, session_token = None):
        token = _clean_text(session_token)
        if not token:
            return { }
        
        try:
            return self._api.logout(token)
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex


    
    def for_detached_session(self = None, session = None):
        '''Capture cleanup/recovery credentials without replacing active state.'''
        self._api.adopt_server_clock(getattr(session, 'server_clock', None))
        api = self._api.detached_session_snapshot(session_token = session.session_token, secret = session.request_proof_secret, key_id = session.request_proof_key_id, version = session.request_proof_version, account_id_hash = session.account_id_hash)
        if api is self._api:
            return self
        detached = None(self._settings)
        detached._api = api
        return detached

    
    def create_cloud_device_browser_session(self = None, *, session_token, router_uid, address, port):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        if not router_uid:
            router_uid
        normalized_uid = str('').strip().casefold()
        if not normalized_uid:
            raise ClientApiAccessError('cloud_router_uid_required')
        
        try:
            normalized_address = _normalize_cloud_browser_address(address)
            normalized_port = _normalize_cloud_browser_port(port)
            
            try:
                response = self._api.create_cloud_device_browser_session(session_token = token, router_uid = normalized_uid, address = normalized_address, port = normalized_port)
                if not self._settings.base_url:
                    self._settings.base_url
                return _validated_cloud_browser_session(response, api_base_url = '', app_session_token = token)
                except ValueError:
                    ex = None
                    raise ClientApiAccessError(str(ex)), None
                    ex = None
                    del ex
            except MikroCardsClientAPIError:
                ex = None
                reason = ex.payload.get('reason')
                detail = ex.payload.get('detail')
                if isinstance(detail, dict):
                    reason = detail.get('reason', reason)
                elif detail == 'cloud_browser_disabled':
                    reason = detail
                if not ex.status_code in (404, 405):
                    ex.status_code in (404, 405)
                unavailable = reason == 'cloud_browser_disabled'
                if unavailable:
                    raise ClientApiAccessError('cloud_browser_unavailable'), None
                raise ClientApiAccessError('cloud_browser_session_failed'), None
                ex = None
                del ex
                except ValueError:
                    raise ClientApiAccessError('cloud_browser_session_failed'), None



    
    def revoke_cloud_device_browser_session(self = None, *, session_token, session_id):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        
        try:
            normalized_id = _normalize_cloud_browser_session_id(session_id)
            
            try:
                response = self._api.revoke_cloud_device_browser_session(session_token = token, session_id = normalized_id)
                if isinstance(response, dict) or response.get('revoked') is not True:
                    raise ClientApiAccessError('cloud_browser_revoke_failed')
                return {
                    'session_id': normalized_id,
                    'revoked': True }
                except ValueError:
                    ex = None
                    raise ClientApiAccessError(str(ex)), None
                    ex = None
                    del ex
            except (MikroCardsClientAPIError, ValueError):
                raise ClientApiAccessError('cloud_browser_revoke_failed'), None



    
    def create_cloud_device_relay_session(self = None, *, session_token, router_uid, address, port):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        if not router_uid:
            router_uid
        uid = str('').strip().casefold()
        if not uid:
            raise ClientApiAccessError('cloud_router_uid_required')
        
        try:
            address = _normalize_cloud_browser_address(address)
            port = _normalize_cloud_browser_port(port)
            if port != 80:
                raise ValueError('cloud_relay_port_invalid')
            
            try:
                response = self._api.create_cloud_device_relay_session(session_token = token, router_uid = uid, address = address, port = port)
                
                try:
                    session_id = _normalize_cloud_browser_session_id(response['session_id'])
                    capability = _normalize_cloud_relay_token(response['relay_token'])
                    expires = response['expires_in']
                    if not response['session_id'] != session_id and capability == token and type(expires) is not int:
                        if not  <= 1, expires or 1, expires <= 900:
                            raise ValueError('cloud_relay_response_invalid')
                    raise ValueError('cloud_relay_response_invalid')
                    return ClientApiCloudDeviceRelaySession(session_id, capability, expires)
                    except ValueError:
                        raise ClientApiAccessError(str(exc)), None
                        None = None
                        del exc
                    except MikroCardsClientAPIError:
                        exc = None
                        raise _cloud_relay_failure(exc, 'cloud_relay_session_failed'), None
                        exc = None
                        del exc
                    except ValueError:
                        raise ClientApiAccessError('cloud_relay_session_failed'), None
                except (KeyError, TypeError, ValueError, AttributeError):
                    raise ClientApiAccessError('cloud_relay_response_invalid'), None




    
    def request_cloud_device_relay(self = None, *, session_token, session_id, relay_token, method, path, headers, body):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        
        try:
            session_id = _normalize_cloud_browser_session_id(session_id)
            relay_token = _normalize_cloud_relay_token(relay_token)
            if relay_token == token:
                raise ValueError('cloud_relay_token_invalid')
            (method, path, headers, body) = _normalize_cloud_relay_request(method, path, headers, body)
            
            try:
                response = self._api.request_cloud_device_relay(session_token = token, session_id = session_id, relay_token = relay_token, method = method, path = path, headers = headers, body = body)
                
                try:
                    status = response['status_code']
                    if not type(status) is not int:
                        if not  <= 200, status or 200, status <= 599:
                            raise ValueError('cloud_relay_response_invalid')
                    raise ValueError('cloud_relay_response_invalid')
                    _cloud_relay_response_body(response['body_base64']) = _normalize_cloud_relay_headers(response['headers'])
                    return None(tuple, (lambda .0: pass# WARNING: Decompyle incomplete
)(pairs()), data)
                    except ValueError:
                        exc = ClientApiCloudDeviceRelayResponse
                        raise ClientApiAccessError(str(exc)), None
                        exc = None
                        del exc
                    except MikroCardsClientAPIError:
                        exc = ClientApiCloudDeviceRelayResponse
                        raise _cloud_relay_failure(exc, 'cloud_relay_request_failed'), None
                        exc = None
                        del exc
                    except ValueError:
                        raise ClientApiAccessError('cloud_relay_request_failed'), None
                except (KeyError, TypeError, ValueError, AttributeError):
                    raise ClientApiAccessError('cloud_relay_response_invalid'), None




    
    def revoke_cloud_device_relay_session(self = None, *, session_token, session_id, relay_token):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        
        try:
            session_id = _normalize_cloud_browser_session_id(session_id)
            relay_token = _normalize_cloud_relay_token(relay_token)
            if relay_token == token:
                raise ValueError('cloud_relay_token_invalid')
            
            try:
                response = self._api.revoke_cloud_device_relay_session(session_token = token, session_id = session_id, relay_token = relay_token)
                if isinstance(response, dict) and response.get('revoked') is not True or response.get('session_id') != session_id:
                    raise ClientApiAccessError('cloud_relay_revoke_failed')
                return {
                    'session_id': session_id,
                    'revoked': True }
                except ValueError:
                    exc = None
                    raise ClientApiAccessError(str(exc)), None
                    exc = None
                    del exc
            except MikroCardsClientAPIError:
                exc = None
                raise _cloud_relay_failure(exc, 'cloud_relay_revoke_failed'), None
                exc = None
                del exc
                except ValueError:
                    raise ClientApiAccessError('cloud_relay_revoke_failed'), None



    
    def provision_cloud_router(self = None, *, session_token, router_uid, router_username, router_password, routeros_api_port, routeros_ftp_port):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        
        try:
            response = self._api.provision_cloud_router(session_token = token, router_uid = router_uid, router_username = router_username, router_password = router_password, routeros_api_port = routeros_api_port, routeros_ftp_port = routeros_ftp_port)
            payload = response.get('cloud_router')
            if not isinstance(payload, dict):
                raise ClientApiAccessError('cloud_router_response_invalid', payload = response)
            
            try:
                if not payload.get('private_source_address'):
                    payload.get('private_source_address')
                if not str('').strip():
                    str('').strip()
                if not payload.get('l2tp_ipsec_secret'):
                    payload.get('l2tp_ipsec_secret')
                if not str('').strip():
                    str('').strip()
                result = ClientApiCloudRouterProvision(router_uid = str(payload['router_uid']).strip().casefold(), vpn_ip = str(payload['vpn_ip']).strip(), gateway_host = str(payload['cloud_api_host']).strip(), external_api_port = int(payload['external_api_port']), private_source_address = None, l2tp_server = str(payload['l2tp_server']).strip(), l2tp_username = str(payload['l2tp_username']).strip(), l2tp_password = str(payload['l2tp_password']), l2tp_use_ipsec = bool(payload.get('l2tp_use_ipsec', False)), l2tp_ipsec_secret = None, status = str(payload['status']).strip().casefold(), transfer_completed = bool(payload.get('transfer_completed', False)), response = dict(response))
                if result.gateway_host or result.external_api_port <= 0:
                    raise ClientApiAccessError('cloud_router_response_invalid', payload = response)
                return result
                except (MikroCardsClientAPIError, ValueError):
                    ex = None
                    payload = ex.payload if isinstance(ex, MikroCardsClientAPIError) else None
                    raise ClientApiAccessError(str(ex), payload = payload), ex
                    ex = None
                    del ex
            except (KeyError, TypeError, ValueError):
                ex = None
                raise ClientApiAccessError('cloud_router_response_invalid', payload = response), ex
                ex = None
                del ex



    
    def get_cloud_router_details(self = None, *, session_token, router_uid):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        
        try:
            response = self._api.get_cloud_router_details(session_token = token, router_uid = router_uid)
            payload = response.get('cloud_router')
            if not isinstance(payload, dict):
                raise ClientApiAccessError('cloud_router_response_invalid', payload = response)
            
            try:
                if not payload.get('routeros_api_port'):
                    payload.get('routeros_api_port')
                result = ClientApiCloudRouterDetails(router_uid = str(payload['router_uid']).strip().casefold(), vpn_ip = str(payload['vpn_ip']).strip(), gateway_host = str(payload['cloud_api_host']).strip(), external_api_port = int(payload['external_api_port']), routeros_api_port = int(8728), router_username = str(payload['router_username']).strip(), router_password = str(payload['router_password']), l2tp_server = str(payload['l2tp_server']).strip(), status = str(payload['status']).strip().casefold(), response = dict(response))
                if not result.gateway_host and result.external_api_port <= 0 or result.router_uid:
                    raise ClientApiAccessError('cloud_router_response_invalid', payload = response)
                return result
                except (MikroCardsClientAPIError, ValueError):
                    ex = None
                    payload = ex.payload if isinstance(ex, MikroCardsClientAPIError) else None
                    raise ClientApiAccessError(str(ex), payload = payload), ex
                    ex = None
                    del ex
            except (KeyError, TypeError, ValueError):
                ex = None
                raise ClientApiAccessError('cloud_router_response_invalid', payload = response), ex
                ex = None
                del ex



    
    def recover_cloud_router_connection(self = None, *, session_token, router_uid, router_username, router_password, routeros_api_port):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_session_missing')
        
        try:
            response = self._api.recover_cloud_router_connection(session_token = token, router_uid = router_uid, router_username = router_username, router_password = router_password, routeros_api_port = routeros_api_port)
            
            try:
                result = ClientApiCloudRouterConnectionRecovery(router_uid = str(response['router_uid']).strip().casefold(), gateway_host = str(response['gateway_host']).strip(), external_api_port = int(response['external_api_port']), routeros_api_port = int(response['routeros_api_port']), routeros_ftp_port = int(response['routeros_ftp_port']), status = str(response['status']).strip().casefold(), response = dict(response))
                if result.router_uid and result.gateway_host:
                    if  <= 1, result.external_api_port or 1, result.external_api_port <= 65535:
                        pass
                    
                elif  <= 1, result.routeros_api_port or 1, result.routeros_api_port <= 65535:
                    pass
                
            if not  <= 1, result.routeros_ftp_port or 1, result.routeros_ftp_port <= 65535:
                pass
            

            raise ClientApiAccessError('cloud_router_response_invalid', payload = response)
            return result
        except (MikroCardsClientAPIError, ValueError):
            ex.payload if isinstance(ex, MikroCardsClientAPIError) else None = None
            raise ClientApiAccessError(str(ex), payload = payload), ex
            ex = None
            del ex
            except (KeyError, TypeError, ValueError):
                ex = None
                raise ClientApiAccessError('cloud_router_response_invalid', payload = response), ex
                ex = None
                del ex


    
    def render_batch_pdf(self = None, *, session_token, render_payload, account_id_hash):
        token = _clean_text(session_token)
        if not token:
            raise ClientApiSessionExpiredError('client_api_remote_render_session_required')
        resolved_hash = _clean_text(account_id_hash)
        if not resolved_hash:
            raise ClientApiAccessError('client_api_identifier_required')
        
        try:
            return self._api.render_batch_pdf(session_token = token, account_id_hash = resolved_hash, render_payload = render_payload)
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex


    
    def fetch_account_profile(self = None, *, raw_identifier, app_version, client_device_name, keep_session):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        identifier = _clean_text(raw_identifier)
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
    # WARNING: Decompyle incomplete

    
    def fetch_admin_contact(self = None):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        
        try:
            response = self._api.get_admin_contact()
            if not response.get('hotspot_wallet_network_code_url'):
                response.get('hotspot_wallet_network_code_url')
                if not response.get('wallet_network_code_url'):
                    response.get('wallet_network_code_url')
            return ClientApiAdminContact(whatsapp_number = _clean_text(response.get('whatsapp_number')), whatsapp_url = _clean_text(response.get('whatsapp_url')), telegram_url = _clean_text(response.get('telegram_url')), facebook_url = _clean_text(response.get('facebook_url')), instagram_url = _clean_text(response.get('instagram_url')), purchase_copy_message = _clean_text(response.get('purchase_copy_message')), purchase_copy_price = _clean_text(response.get('purchase_copy_price')), purchase_copy_currency_code = _clean_text(response.get('purchase_copy_currency_code')), hotspot_wallet_network_code_url = _clean_text(response.get('network_code_url')), response = dict(response))
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex


    
    def fetch_app_update_manifest(self = None, path = None):
        '''Load update metadata without requiring a customer session.'''
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        
        try:
            return dict(self._api.fetch_app_update_manifest(path))
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex
            except ValueError:
                ex = None
                raise ClientApiAccessError(str(ex)), ex
                ex = None
                del ex


    
    def submit_feedback(self = None, *, session_token, raw_identifier, message):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        identifier = _clean_text(raw_identifier)
        note_message = _clean_text(message)
        if not token:
            raise ClientApiAccessError('client_api_session_missing')
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
        if not note_message:
            raise ClientApiAccessError('client_feedback_message_required')
        
        try:
            response = self._api.submit_feedback(session_token = token, raw_identifier = identifier, message = note_message)
            return self._feedback_item_from_response(identifier, response)
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex


    
    def submit_purchase_request(self = None, *, session_token, raw_identifier):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        identifier = _clean_text(raw_identifier)
        if not token:
            raise ClientApiAccessError('client_api_session_missing')
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
        
        try:
            response = self._api.submit_purchase_request(session_token = token, raw_identifier = identifier)
            return self._purchase_request_item_from_response(identifier, response)
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex


    
    def capture_security_event_reporter(self):
        '''Capture before clearing local session state; use in the report worker.'''
        gate = ClientApiAccessGate(self._settings)
        gate._api = self._api.security_event_reporter_snapshot()
        return gate.report_security_event

    
    def report_security_event(self = None, *, session_token, account_id_hash, report, app_version):
        '''Use authenticated reporting, retaining telemetry on older servers.'''
        if not self.enabled:
            return False
        token = _clean_text(session_token)
        account_hash = _clean_text(account_id_hash)
        if not token or account_hash:
            return False
        sanitized_report = _sanitize_security_report(report)
        if not isinstance(sanitized_report, dict):
            return False
        
        try:
            response = self._api.submit_security_event(session_token = token, account_id_hash = account_hash, report = sanitized_report, app_version = app_version)
            return response.get('success') is True
        except MikroCardsClientAPIError:
            ex = None
            if ex.status_code in frozenset({401, 404, 405}):
                details = dict(sanitized_report)
                if not details.get('detected_indicators'):
                    details.get('detected_indicators')
                indicators = list([])[:32]
                details['detected_indicators'] = indicators
                serialized = json.dumps(details, ensure_ascii = False, separators = (',', ':'))
                if len(serialized) > 3900 and indicators:
                    indicators.pop()
                    serialized = json.dumps(details, ensure_ascii = False, separators = (',', ':'))
                    if len(serialized) > 3900 and indicators:
                        continue
                if len(serialized) > 3900:
                    serialized = _bounded_security_report_summary(details)
                del ex
                return None
            raise None(str(ex), payload = ex.payload), ex
            None = None
            del ex


    
    def flush_deferred_windows_errors(self = None, session = None):
        self._api.adopt_server_clock(getattr(session, 'server_clock', None))
        return self._api.flush_deferred_windows_errors(session_token = session.session_token, secret = session.request_proof_secret, key_id = session.request_proof_key_id, version = session.request_proof_version, account_id_hash = session.account_id_hash)

    
    def flush_deferred_android_errors(self = None, session = None):
        self._api.adopt_server_clock(getattr(session, 'server_clock', None))
        return self._api.flush_deferred_android_errors(session_token = session.session_token, secret = session.request_proof_secret, key_id = session.request_proof_key_id, version = session.request_proof_version, account_id_hash = session.account_id_hash)

    
    def report_client_error(self = None, *, message, raw_identifier, account_id_hash, context, error_code, details, stack_trace, app_version, client_mobile_name, client_mobile_type, client_mobile_serial):
        if not self.enabled:
            return False
        note_message = _clean_text(message)
        if not note_message:
            return False
        identifier = _clean_text(raw_identifier)
        resolved_hash = _clean_text(account_id_hash)
        
        try:
            response = self._api.submit_client_error(raw_identifier = identifier, account_id_hash = resolved_hash, device_type = self._settings.device_type, app_version = app_version, client_mobile_name = client_mobile_name, client_mobile_type = client_mobile_type, client_mobile_serial = client_mobile_serial, context = context, error_code = error_code, message = note_message, details = _clean_text(details), stack_trace = stack_trace)
            return bool(response.get('success', True))
        except MikroCardsClientAPIError:
            ex = None
            raise ClientApiAccessError(str(ex), payload = ex.payload), ex
            ex = None
            del ex


    
    def submit_usage_report(self = None, *, raw_identifier, plan_name, cards_count, print_date, session_token, customer_name, customer_phone, note, usage_protocol, operation_id, manifest_sha256, attempted_count, succeeded_count, unknown_count):
        pass
    # WARNING: Decompyle incomplete

    
    def list_feedback(self = None, *, session_token, raw_identifier):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        identifier = _clean_text(raw_identifier)
        if not token:
            raise ClientApiAccessError('client_api_session_missing')
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
    # WARNING: Decompyle incomplete

    
    def list_purchase_requests(self = None, *, session_token, raw_identifier):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        identifier = _clean_text(raw_identifier)
        if not token:
            raise ClientApiAccessError('client_api_session_missing')
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
    # WARNING: Decompyle incomplete

    
    def list_renewal_invoices(self = None, *, session_token, raw_identifier):
        if not self.enabled:
            raise ClientApiAccessError('client_api_disabled')
        token = _clean_text(session_token)
        identifier = _clean_text(raw_identifier)
        if not token:
            raise ClientApiAccessError('client_api_session_missing')
        if not identifier:
            raise ClientApiAccessError('client_api_identifier_required')
    # WARNING: Decompyle incomplete

    
    def _session_from_response(self = None, raw_identifier = None, response = None):
        if response.get('allowed') is not True:
            raise ClientApiAccessError(_response_detail(response, 'client_api_access_denied'), payload = dict(response))
        session_token = _clean_text(response.get('session_token'))
        if not session_token:
            raise ClientApiAccessError(_response_detail(response, 'client_api_session_missing'), payload = dict(response))
        (request_proof_key_id, request_proof_secret) = _response_request_proof(response)
        (plan_type, access_policy) = _response_access_policy(response)
        if not _clean_text(response.get('router_identifier_hash')):
            _clean_text(response.get('router_identifier_hash'))
            if not _clean_text(response.get('account_id_hash')):
                _clean_text(response.get('account_id_hash'))
        server_account_id_hash = self._api.build_account_id_hash(raw_identifier)
    # WARNING: Decompyle incomplete

    
    def _feedback_item_from_response(self = None, raw_identifier = None, response = None):
        if not _clean_text(response.get('account_id_hash')):
            _clean_text(response.get('account_id_hash'))
        account_id_hash = self._api.build_account_id_hash(raw_identifier)
        if not _clean_text(response.get('status')):
            _clean_text(response.get('status'))
        status = 'open'
        resolved = bool(response.get('resolved'))
        if resolved and status.lower() == 'resolved':
            resolved = True
        if not response.get('id'):
            response.get('id')
        if not _clean_text(response.get('message')):
            _clean_text(response.get('message'))
        return ClientApiFeedbackItem(id = int(0), raw_identifier = raw_identifier, account_id_hash = account_id_hash, customer_name = _clean_text(response.get('customer_name')), customer_phone = _clean_text(response.get('customer_phone')), message = '', status = status, resolved = resolved, resolved_at = _clean_text(response.get('resolved_at')), created_at = _clean_text(response.get('created_at')), updated_at = _clean_text(response.get('updated_at')), response = dict(response))

    
    def _purchase_request_item_from_response(self = None, raw_identifier = None, response = None):
        if not response.get('id'):
            response.get('id')
        if not _clean_text(response.get('raw_identifier')):
            _clean_text(response.get('raw_identifier'))
        if not _clean_text(response.get('account_id_hash')):
            _clean_text(response.get('account_id_hash'))
        if not _clean_text(response.get('customer_name')):
            _clean_text(response.get('customer_name'))
        if not _clean_text(response.get('customer_phone')):
            _clean_text(response.get('customer_phone'))
        if not _clean_text(response.get('status')):
            _clean_text(response.get('status'))
        return ClientApiPurchaseRequestItem(id = int(0), raw_identifier = raw_identifier, account_id_hash = self._api.build_account_id_hash(raw_identifier), customer_name = '', customer_phone = '', status = 'pending', completion_source = _clean_text(response.get('completion_source')), admin_note = _clean_text(response.get('admin_note')), completed_at = _clean_text(response.get('completed_at')), rejected_at = _clean_text(response.get('rejected_at')), created_at = _clean_text(response.get('created_at')), updated_at = _clean_text(response.get('updated_at')), response = dict(response))


