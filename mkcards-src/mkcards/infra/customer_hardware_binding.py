# Source Generated with Decompyle++
# File: customer_hardware_binding.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import re
import unicodedata
from dataclasses import dataclass
from typing import Callable, Protocol
from mkcards.ports.platform_device import ClientDeviceMetadata
ALLOWED_HARDWARE_IDENTIFIER_TYPES = frozenset({
    'android_id',
    'android_serial',
    'configured_serial',
    'windows_bios_serial',
    'windows_smbios_uuid',
    'windows_machine_guid'})
CustomerHardwareBinding = <NODE:12>()

class CustomerHardwareBindingPort(Protocol):
    
    def resolve(self = None):
        pass



class CustomerHardwareBindingProvider:
    '''Build a non-reversible binding without sending the raw system identifier.'''
    
    def __init__(self = None, metadata_resolver = None):
        self._metadata_resolver = metadata_resolver

    
    def resolve(self = None):
        metadata = self._metadata_resolver()
        if not metadata.serial_source:
            metadata.serial_source
        identifier_type = str('').strip().lower()
        if identifier_type not in ALLOWED_HARDWARE_IDENTIFIER_TYPES:
            raise ValueError('customer_hardware_binding_unavailable')
        if not metadata.serial:
            metadata.serial
        raw_identifier = unicodedata.normalize('NFKC', str(''))
        normalized = ' '.join(raw_identifier.strip().split()).upper()
        compact = re.sub('[^A-Z0-9]', '', normalized)
        if len(normalized) < 4 and compact and set(compact) <= {
            '0'} or set(compact) <= {
            'F'}:
            raise ValueError('customer_hardware_binding_unavailable')
        material = f'''mkcards-customer-hardware-v1\x00{identifier_type}\x00{normalized}'''
        return CustomerHardwareBinding(identifier_type = identifier_type, identifier_hash = hashlib.sha256(material.encode('utf-8')).hexdigest())


