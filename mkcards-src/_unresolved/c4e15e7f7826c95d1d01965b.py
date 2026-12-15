# Source Generated with Decompyle++
# File: c4e15e7f7826c95d1d01965b.pyc (Python 3.12)

'''Small, platform-neutral Flet prompt for an available application update.'''
from __future__ import annotations
from dataclasses import dataclass
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.infra.app_updates import AppUpdateInfo, normalize_platform
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_MD, WALLET_GREEN, readable_text_on, wallet_accent_blue, wallet_card_border, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
AppUpdateProgressView = <NODE:12>()

def build_app_update_notice(ctrl = None, update = None):
    '''Keep a deferred update accessible without rebuilding the login form.'''
    pass
# WARNING: Decompyle incomplete


def build_app_update_dialog(ctrl = None, update = None, *, on_download, on_later, on_dismiss, on_backup):
    if not ctrl.state.lang:
        ctrl.state.lang
    lang = str('ar').lower()
    if not ctrl.state.theme:
        ctrl.state.theme
    dark = str('light').lower() == 'dark'
    tokens = wallet_color_tokens(is_dark = dark)
    accent = wallet_accent_blue(dark)
    primary_text = tokens.text_primary
    secondary_text = tokens.text_secondary
    panel = tokens.surface
    soft = ft.Colors.with_opacity(0.12, accent)
    if not update.title(lang):
        update.title(lang)
    title = ctrl.t('app_update_required_title' if update.mandatory else 'app_update_available_title')
    if not update.message(lang):
        update.message(lang)
    message = ctrl.t('app_update_required_message' if update.mandatory else 'app_update_available_message')
    version_line = ctrl.t('app_update_version_line').format(current = MKCARDS_VERSION, latest = update.display_version)
    body = [
        ft.Container(width = 48, height = 48, border_radius = 14, bgcolor = soft, alignment = ft.Alignment.CENTER, content = ft.Icon(getattr(ft.Icons, 'SYSTEM_UPDATE_ALT_ROUNDED', ft.Icons.SYSTEM_UPDATE_ALT), size = 26, color = accent)),
        ft.Text(title, size = 20, weight = ft.FontWeight.W_800, color = primary_text, text_align = ft.TextAlign.CENTER),
        ft.Text(message, size = 13, color = secondary_text, text_align = ft.TextAlign.CENTER),
        ft.Container(padding = ft.Padding.symmetric(horizontal = 14, vertical = 10), border_radius = BORDER_RADIUS_MD, bgcolor = soft, border = wallet_card_border(is_dark = dark, tone = accent, opacity = 0.22), content = ft.Text(version_line, size = 12, weight = ft.FontWeight.W_700, color = primary_text))]
    if update.mandatory:
        body.append(ft.Text(ctrl.t('app_update_required_badge'), size = 12, weight = ft.FontWeight.W_800, color = ft.Colors.RED_400 if dark else ft.Colors.RED_700, text_align = ft.TextAlign.CENTER))
    notes = update.release_notes(lang)
# WARNING: Decompyle incomplete


def build_app_update_progress_dialog(ctrl = None, update = None):
    '''Non-dismissible progress surface while the platform update downloads.'''
    if not ctrl.state.theme:
        ctrl.state.theme
    dark = str('light').lower() == 'dark'
    tokens = wallet_color_tokens(is_dark = dark)
    accent = wallet_accent_blue(dark)
    progress = ft.ProgressBar(value = 0, width = None, height = 8, color = accent, bgcolor = ft.Colors.with_opacity(0.14, accent), border_radius = 999)
    percent_text = ft.Text('0%', size = 14, weight = ft.FontWeight.W_800, color = tokens.text_primary, text_align = ft.TextAlign.CENTER, rtl = False)
    bytes_text = ft.Text(ctrl.t('app_update_download_size').format(downloaded = ctrl.fmt_bytes(0), total = ctrl.t('app_update_download_size_unknown')), size = 12, expand = True, weight = ft.FontWeight.W_600, color = tokens.text_secondary, text_align = ft.TextAlign.CENTER, rtl = False)
    dialog = ft.AlertDialog(modal = True, bgcolor = tokens.surface, inset_padding = ft.Padding.symmetric(horizontal = 12, vertical = 16), content_padding = 16, content = ft.Container(width = 380, padding = 0, content = ft.Column(tight = True, spacing = 12, horizontal_alignment = ft.CrossAxisAlignment.CENTER, controls = [
        ft.Container(width = 48, height = 48, border_radius = 18, bgcolor = ft.Colors.with_opacity(0.12, accent), alignment = ft.Alignment.CENTER, content = ft.Icon(getattr(ft.Icons, 'DOWNLOAD_ROUNDED', ft.Icons.DOWNLOAD), size = 26, color = accent)),
        ft.Text(ctrl.t('app_update_downloading_title'), size = 17, weight = ft.FontWeight.W_800, color = tokens.text_primary, text_align = ft.TextAlign.CENTER),
        ft.Text(ctrl.t('app_update_downloading_message').format(version = update.display_version), size = 12, color = tokens.text_secondary, text_align = ft.TextAlign.CENTER),
        progress,
        ft.Row(controls = [
            bytes_text,
            percent_text], alignment = ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment = ft.CrossAxisAlignment.CENTER, width = None)])))
    return AppUpdateProgressView(dialog = dialog, progress = progress, percent_text = percent_text, bytes_text = bytes_text)

