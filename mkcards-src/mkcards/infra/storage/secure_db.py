# Source Generated with Decompyle++
# File: secure_db.pyc (Python 3.12)

from __future__ import annotations
from cryptography.exceptions import InvalidTag
from sqlalchemy.types import Text, TypeDecorator
from mkcards.security.crypto import is_sealed_value, open_sealed_text, seal_text

def EncryptedString():
    '''EncryptedString'''
    pass
# WARNING: Decompyle incomplete

EncryptedString = <NODE:27>(EncryptedString, 'EncryptedString', TypeDecorator[str])

class UnreadableEncryptedValue(str):
    '''Keep the original sealed bytes in ORM state until credentials are replaced.

    Repositories must turn this into an explicit unavailable field in domain
    objects; it must never be offered to a connection as a password.
    '''
    
    def __repr__(self = None):
        return '<unreadable encrypted value>'



class RecoverableEncryptedString(EncryptedString):
    pass
# WARNING: Decompyle incomplete

