# Source Generated with Decompyle++
# File: change_batch_passwords.pyc (Python 3.12)

'''Business rules for changing the password category of an existing batch.'''
from __future__ import annotations
import secrets
from enum import Enum
from typing import Iterable
DEFAULT_PASSWORD_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
DIGITS_PASSWORD_ALPHABET = '0123456789'

class BatchPasswordMode(Enum, str):
    '''Password categories exposed by the batch-management action.'''
    EMPTY = 'EMPTY'
    SAME_AS_USERNAME = 'SAME_AS_USERNAME'
    RANDOM = 'RANDOM'
    FIXED = 'FIXED'


def normalize_batch_password_mode(value = None):
    if isinstance(value, BatchPasswordMode):
        return value
    if not value:
        value
    normalized = None('').strip().upper()
    aliases = {
        'EMPTY_PASSWORD': BatchPasswordMode.EMPTY,
        'SAME': BatchPasswordMode.SAME_AS_USERNAME,
        'EQUAL': BatchPasswordMode.SAME_AS_USERNAME,
        'DIFFERENT': BatchPasswordMode.RANDOM }
    if normalized in aliases:
        return aliases[normalized]
    
    try:
        return BatchPasswordMode(normalized)
    except ValueError:
        exc = None
        raise ValueError('err_batch_card_type_invalid'), exc
        exc = None
        del exc



def infer_batch_password_mode(credentials = None):
    pass
# WARNING: Decompyle incomplete


def build_batch_password_values(usernames = None, *, mode, fixed_password, password_length, alphabet):
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'BatchPasswordMode',
    'DEFAULT_PASSWORD_ALPHABET',
    'DIGITS_PASSWORD_ALPHABET',
    'build_batch_password_values',
    'infer_batch_password_mode',
    'normalize_batch_password_mode']
