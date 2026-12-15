# Source Generated with Decompyle++
# File: hotspot_pages.pyc (Python 3.12)

'''Editor and versioned deployment UI for MikroTik Hotspot login pages.'''
from __future__ import annotations
import asyncio
import ftplib
import posixpath
from contextlib import suppress
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING
import flet as ft
import flet_code_editor as fce
from mkcards.infra.mikrotik.hotspot_page_manager import HotspotPageError, HotspotPageInsufficientSpaceError, HotspotPageManager, HotspotPageProfile, HotspotPageSnapshot
from mkcards.infra.mikrotik.hotspot_wallet_feature import apply_wallet_sale_image, apply_wallet_sale_popup, normalize_wallet_network_code
from mkcards.infra.rendering.card_image_processing import CardImageProcessingError, prepare_card_image
from mkcards.ui_flet.searchable_selection import SearchableSelectionField
from mkcards.ui_flet.wallet_theme import wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.domain.entities import Router
    from mkcards.ui_flet.controller import AppController

def _format_bytes(value = None):
    if not value:
        value
    size = float(max(0, int(0)))
    for unit in ('B', 'KiB', 'MiB'):
        if size < 1024 or unit == 'MiB':
            if unit == 'B':
                
                return ('B', 'KiB', 'MiB'), f'''{size:.0f} {unit}'''
            
            return None, f'''{('B', 'KiB', 'MiB'):.1f} {unit}'''
    return f'''{size:.1f} MiB'''


def _error_message(ctrl = None, exc = None):
    if isinstance(exc, ftplib.error_temp) and str(exc).strip().partition(' ')[0] == '425':
        return ctrl.t('hotspot_ftp_data_connection_failed')
    if not None(exc, HotspotPageError):
        return ctrl.t('err_hotspot_pages_operation')
    if not str(exc):
        str(exc)
    message = None.t('err_hotspot_pages_operation')
    if isinstance(exc, HotspotPageInsufficientSpaceError):
        return message.format(required = _format_bytes(exc.required_bytes), free = _format_bytes(exc.free_bytes), reserve = _format_bytes(exc.reserve_bytes))


def _code_language(relative_path = None):
    if not relative_path:
        relative_path
    suffix = Path(str('')).suffix.casefold()
    languages = {
        '.css': (fce.CodeLanguage.CSS, 'CSS'),
        '.htm': (fce.CodeLanguage.XML, 'HTML'),
        '.html': (fce.CodeLanguage.XML, 'HTML'),
        '.js': (fce.CodeLanguage.JAVASCRIPT, 'JavaScript'),
        '.json': (fce.CodeLanguage.JSON, 'JSON'),
        '.map': (fce.CodeLanguage.JSON, 'JSON'),
        '.md': (fce.CodeLanguage.MARKDOWN, 'Markdown'),
        '.php': (fce.CodeLanguage.PHP, 'PHP'),
        '.rsc': (fce.CodeLanguage.ROUTEROS, 'RouterOS'),
        '.svg': (fce.CodeLanguage.XML, 'SVG'),
        '.xml': (fce.CodeLanguage.XML, 'XML'),
        '.yaml': (fce.CodeLanguage.YAML, 'YAML'),
        '.yml': (fce.CodeLanguage.YAML, 'YAML') }
    if not suffix.removeprefix('.').upper():
        suffix.removeprefix('.').upper()
    return languages.get(suffix, (fce.CodeLanguage.PLAINTEXT, 'TEXT'))

_HotspotPageEditorSession = <NODE:12>()
_HotspotPageReplacementSession = <NODE:12>()

def _build_hotspot_current_page_editor(ctrl = None):
    pass
# WARNING: Decompyle incomplete


def _build_hotspot_page_replacement_view(ctrl = None):
    pass
# WARNING: Decompyle incomplete


def build_hotspot_pages_view(ctrl = None):
    '''Build the login-page screen with replacement and current-edit tabs.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_hotspot_pages_view']
