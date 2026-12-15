# Source Generated with Decompyle++
# File: b4087ce04298737e560204c1.pyc (Python 3.12)

'''Animated, server-ready announcement strip for the dashboard.'''
from __future__ import annotations
import asyncio
from pathlib import Path
import flet as ft
from PIL import ImageFont
from mkcards.core.runtime import resolve_assets_dir
from mkcards.ui_flet.dashboard_announcement import DashboardAnnouncement
from mkcards.ui_flet.wallet_theme import WALLET_READABLE_FONT_ASSET, WALLET_READABLE_FONT_FAMILY, readable_text_on
from base import DashboardThemeCtx

def _control_is_mounted(control = None):
    '''Return whether a Flet control is attached without raising before mount.'''
    
    try:
        control.page
        return True
    except (AttributeError, RuntimeError):
        return False



def _measure_ticker_text_width(text = None, *, font_size, is_rtl):
    '''Measure the ticker with the same Cairo font used by the dashboard.'''
    emoji_count = (lambda .0: pass# WARNING: Decompyle incomplete
)(text())
    fallback_width = (len(text) + emoji_count) * max(1, float(font_size)) * 0.62
    measured_width = fallback_width
    
    try:
        if not resolve_assets_dir():
            resolve_assets_dir()
        assets_dir = Path(str('assets'))
        font_path = assets_dir / WALLET_READABLE_FONT_ASSET.lstrip('/')
        raqm_available = bool(getattr(ImageFont.core, 'HAVE_RAQM', False))
        layout_type = ImageFont.Layout.RAQM if raqm_available else ImageFont.Layout.BASIC
        font = ImageFont.truetype(str(font_path), size = max(1, round(float(font_size))), layout_engine = layout_type)
        measured_width += emoji_count * float(font_size)
        return max(48, min(8000, round(measured_width * 1.15 + 14)))
    except Exception:
        continue



def _mobile_ticker_positions(*, text_width, viewport_width):
    '''Return fully hidden physical start/end positions for the phone ticker.'''
    return (-(max(1, float(text_width)) + 2), max(1, float(viewport_width)) + 2)


def build_dashboard_announcement_banner(ctx = None, announcement = None):
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_dashboard_announcement_banner']
