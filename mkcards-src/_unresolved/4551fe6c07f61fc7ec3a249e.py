# Source Generated with Decompyle++
# File: 4551fe6c07f61fc7ec3a249e.pyc (Python 3.12)

'''Business rules for replacing digits at either edge of batch usernames.'''
from __future__ import annotations
import unicodedata
from enum import Enum
from typing import Iterable

class BatchUsernameEdge(Enum, str):
    '''The username edge exposed by the batch-management action.'''
    START = 'START'
    END = 'END'


def normalize_batch_username_edge(value = None):
    if isinstance(value, BatchUsernameEdge):
        return value
    if not value:
        value
    normalized = None('').strip().upper()
    aliases = {
        'BEGINNING': BatchUsernameEdge.START,
        'PREFIX': BatchUsernameEdge.START,
        'SUFFIX': BatchUsernameEdge.END }
    if normalized in aliases:
        return aliases[normalized]
    
    try:
        return BatchUsernameEdge(normalized)
    except ValueError:
        exc = None
        raise ValueError('err_batch_username_edge_invalid'), exc
        exc = None
        del exc



def normalize_replacement_digits(value = None):
    '''Return decimal input as ASCII digits, accepting Arabic digit forms.'''
    if not value:
        value
    raw = str('').strip()
    if not raw:
        raise ValueError('err_batch_username_replacement_required')
    normalized = []
    for character in raw:
        normalized.append(str(unicodedata.decimal(character)))
    return ''.join(normalized)
    except (TypeError, ValueError):
        exc = None
        raise ValueError('err_batch_username_replacement_digits_only'), exc
        exc = None
        del exc


def build_batch_username_edge_values(usernames = None, *, edge, replace_count, replacement_digits):
    '''Replace an exact number of characters at the chosen username edge.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'BatchUsernameEdge',
    'build_batch_username_edge_values',
    'normalize_batch_username_edge',
    'normalize_replacement_digits']
