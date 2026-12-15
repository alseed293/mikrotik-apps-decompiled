# Source Generated with Decompyle++
# File: loader_bridge.pyc (Python 3.12)

'''Android facade for the server-unlocked batch creation implementation.'''
from __future__ import annotations
from dataclasses import dataclass
from mkcards.domain.entities import Batch, Plan, Voucher
from mkcards.domain.enums import PasswordMode
from mkcards.native.loader_bridge import ProtectedPayloadLoaderBridge, ProtectedPayloadRequest
ANDROID_PROTECTED_FACADE = 'mkcards-android-protected-facade-v1:create_batch'
CreateBatchRequest = <NODE:12>()
CreateBatchResult = <NODE:12>()

class CreateBatch:
    '''Load the proprietary implementation only after a trust permit exists.'''
    
    def __init__(self = None, **kwargs):
        module = ProtectedPayloadLoaderBridge().load_module(ProtectedPayloadRequest(module_id = 'a01', module_name = 'mkcards._protected.create_batch'))
    # WARNING: Decompyle incomplete

    
    def handle(self = None, req = None):
        result = self._implementation.handle(req)
        return CreateBatchResult(batch = result.batch, vouchers = list(result.vouchers), plan = result.plan)


__all__ = [
    'CreateBatch',
    'CreateBatchRequest',
    'CreateBatchResult']
