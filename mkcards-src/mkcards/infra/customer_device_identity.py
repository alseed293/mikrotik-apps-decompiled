# Source Generated with Decompyle++
# File: customer_device_identity.pyc (Python 3.12)

from __future__ import annotations
import base64
import hashlib
from dataclasses import dataclass
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from mkcards.infra.storage.secret_store import SecretStore
_PRIVATE_KEY_NAME = 'customer_auth_device_private_key_v1'
CustomerDeviceIdentity = <NODE:12>()

class EncryptedCustomerDeviceIdentityProvider:
    '''Cross-platform installation identity stored through the encrypted SecretStore.

    Android backup is disabled by the hardened project, while the separate
    biometric signing key is non-exportable and remains in Android Keystore.
    '''
    
    def __init__(self = None, secret_store = None):
        self._secret_store = secret_store

    
    def get_or_create(self = None):
        private_key = self._load_private_key()
    # WARNING: Decompyle incomplete

    
    def sign_challenge(self = None, challenge = None):
        private_key = self._load_private_key()
    # WARNING: Decompyle incomplete

    
    def sign_utf8_message(self = None, message = None):
        '''Sign an exact UTF-8 protocol message with the MKD identity key.'''
        private_key = self._load_private_key()
    # WARNING: Decompyle incomplete

    
    def _load_private_key(self = None):
        raw = self._secret_store.get_text(_PRIVATE_KEY_NAME)
        if not raw:
            return None
        
        try:
            key = serialization.load_pem_private_key(raw.encode('ascii'), password = None)
            if not isinstance(key, ec.EllipticCurvePrivateKey) or isinstance(key.curve, ec.SECP256R1):
                raise ValueError('customer_device_identity_unsupported')
            return key
        except Exception:
            exc = None
            raise ValueError('customer_device_identity_corrupt'), exc
            exc = None
            del exc


    _identity = (lambda private_key = None: pass# WARNING: Decompyle incomplete
)()

