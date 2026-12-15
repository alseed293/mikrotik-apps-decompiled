# Source Generated with Decompyle++
# File: 01841f7916ce8990ebaa2005.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import logging
import os
import secrets
import shutil
from contextlib import suppress
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import readable_text_on, wallet_text_style
from mkcards.application.create_batch import CreateBatchRequest
from mkcards.domain.enums import AuthMode, PasswordMode
from mkcards.ui_flet.views.hotspot_add_cards.component_base import _ComponentBase, _ElapsedTimer
from mkcards.ui_flet.views.hotspot_add_cards.constants import _DIGITS_ALPHABET, build_generation_alphabet
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_SAFE_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
_AFFIX_DIGIT_MAP = str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')
_MISSING_ADD_RECEIPT_ERROR = 'add_script: missing_remote_id'

def _normalize_code_affix(raw = None):
    if not raw:
        raw
    return str('').strip().translate(_AFFIX_DIGIT_MAP)


def _code_affix_has_invalid_chars(value = None):
    if not value:
        value
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(str('')())


def _batch_add_receipt_integrity(report = None, expected_total = None):
    '''Return confirmed receipt count and the expected full-batch count.'''
    
    try:
        if not getattr(report, 'total', 0):
            getattr(report, 'total', 0)
        report_total = max(0, int(0))
        
        try:
            if not expected_total:
                expected_total
            requested_total = max(0, int(0))
            expected = max(requested_total, report_total)
            if not getattr(report, 'remote_ids', { }):
                getattr(report, 'remote_ids', { })
            raw_remote_ids = { }
            if not isinstance(raw_remote_ids, dict):
                return (0, expected)
            confirmed_usernames = None()
            confirmed_ids = set()
            for raw_username, raw_remote_id in raw_remote_ids.items():
                if not raw_username:
                    raw_username
                username = str('').strip()
                if not raw_remote_id:
                    raw_remote_id
                remote_id = str('').strip()
                if not username or remote_id:
                    continue
                confirmed_usernames.add(username)
                confirmed_ids.add(remote_id)
            return (min(len(confirmed_usernames), len(confirmed_ids)), expected)
            except Exception:
                report_total = 0
                continue
        except Exception:
            requested_total = 0
            continue




def _report_has_only_missing_add_receipts(report = None):
    
    try:
        if not getattr(report, 'failed', 0):
            getattr(report, 'failed', 0)
        failed = max(0, int(0))
        if failed <= 0:
            return False
        if not getattr(report, 'errors', []):
            getattr(report, 'errors', [])
        errors = list([])
        if len(errors) != failed:
            return False
        return (lambda .0: pass# WARNING: Decompyle incomplete
)(errors())
    except Exception:
        failed = 0
        continue



class _PrintBox(_ComponentBase):
    pass
# WARNING: Decompyle incomplete

