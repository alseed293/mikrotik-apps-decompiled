# Source Generated with Decompyle++
# File: dialogs_single_card_service.pyc (Python 3.12)

'''Shared dialog for the compact-system ``Add one card`` service.'''
from __future__ import annotations
from contextlib import suppress
from typing import TYPE_CHECKING, Literal
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.wallet_theme import wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
SingleCardSystem = Literal[('usermanager', 'hotspot')]

def normalize_single_card_number(value = None):
    '''Accept the same decimal-only card number used by router-card search.'''
    if not value:
        value
    raw_number = str('').strip()
    if not raw_number and len(raw_number) > 128 or (lambda .0: pass# WARNING: Decompyle incomplete
)(raw_number()):
        return ''
    
    try:
        return (lambda .0: pass# WARNING: Decompyle incomplete
)(raw_number())
    except (TypeError, ValueError):
        return ''



def show_single_card_service_dialog(ctrl = None, *, system):
    '''Open the standalone single-card flow without consulting a sync guard.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'normalize_single_card_number',
    'show_single_card_service_dialog']
