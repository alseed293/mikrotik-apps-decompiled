# Source Generated with Decompyle++
# File: provision_batch.pyc (Python 3.12)

'''Android facade for the server-unlocked provisioning implementation.'''
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable
from mkcards.native.loader_bridge import ProtectedPayloadLoaderBridge, ProtectedPayloadRequest
from mkcards.ports.voucher_backend import ProvisioningReport
ANDROID_PROTECTED_FACADE = 'mkcards-android-protected-facade-v1:provision_batch'
ProvisionBatchRequest = <NODE:12>()

class ProvisionBatch:
    '''Load the router-provisioning implementation only after server unlock.'''
    
    def __init__(self = None, **kwargs):
        module = ProtectedPayloadLoaderBridge().load_module(ProtectedPayloadRequest(module_id = 'a02', module_name = 'mkcards._protected.provision_batch'))
    # WARNING: Decompyle incomplete

    
    def handle(self = None, req = None, *, progress):
        return self._implementation.handle(req, progress = progress)


__all__ = [
    'ProvisionBatch',
    'ProvisionBatchRequest']
