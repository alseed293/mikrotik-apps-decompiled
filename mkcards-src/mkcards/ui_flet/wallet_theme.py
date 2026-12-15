# Source Generated with Decompyle++
# File: wallet_theme.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
import re
import flet as ft
WALLET_PRIMARY = '#0D9488'
WALLET_PRIMARY_DEEP = '#0F766E'
WALLET_PRIMARY_SOFT = '#E6FFFB'
WALLET_BG = '#F5F7FB'
WALLET_BG_ALT = '#E8EEF5'
WALLET_SURFACE = '#FFFFFF'
WALLET_SURFACE_SOFT = '#F8FAFC'
WALLET_NAVY = '#0F172A'
WALLET_MUTED = '#475569'
WALLET_BORDER = '#DCE3EC'
WALLET_GOLD = '#C58B2A'
WALLET_BLUE = '#0E7490'
WALLET_BLUE_DARK = '#38BDF8'
WALLET_GREEN = '#34D399'
WALLET_READABLE_FONT_FAMILY = 'MKCardsReadable'
WALLET_READABLE_FONT_ASSET = '/fonts/Cairo-Regular.ttf'
WALLET_TEXT_LINE_HEIGHT = 1.28
WALLET_DARK_BG = '#0B1220'
WALLET_DARK_BG_ALT = '#101827'
WALLET_DARK_SURFACE = '#131D2D'
WALLET_DARK_SURFACE_HIGH = '#182437'
WALLET_DARK_SURFACE_SOFT = '#202E43'
WALLET_DARK_BORDER = '#3A4A5F'
WALLET_LIGHT_TEXT_PRIMARY = '#111827'
WALLET_LIGHT_TEXT_SECONDARY = '#334155'
WALLET_LIGHT_TEXT_DISABLED = '#64748B'
WALLET_DARK_TEXT_PRIMARY = '#F8FAFC'
WALLET_DARK_TEXT_SECONDARY = '#CBD5E1'
WALLET_DARK_TEXT_DISABLED = '#94A3B8'
WALLET_WARNING_LIGHT = '#B45309'
WALLET_WARNING_DARK = '#FBBF24'
WALLET_SUCCESS_LIGHT = '#047857'
WALLET_SUCCESS_DARK = '#34D399'
WALLET_ERROR_LIGHT = '#B42318'
WALLET_ERROR_DARK = '#F97066'
WALLET_PINK_LIGHT = '#E73C7E'
WALLET_PINK_DARK = '#FF6B9A'
BORDER_RADIUS_SM = 10
BORDER_RADIUS_MD = 14
BORDER_RADIUS_LG = 18
BORDER_RADIUS_XL = 24
SPACING_XS = 4
SPACING_SM = 8
SPACING_MD = 12
SPACING_LG = 16
SPACING_XL = 24
CONTROL_HEIGHT_COMPACT = 40
CONTROL_HEIGHT_DEFAULT = 48
ICON_SIZE_SM = 16
ICON_SIZE_MD = 20
WalletColorTokens = <NODE:12>()

def _normalize_hex_color(color = None):
    if not color:
        return None
    value = str(color).strip()
    if not value:
        return None
    if value.startswith('#'):
        value = value[1:]
    if len(value) == 3 and re.fullmatch('[0-9a-fA-F]{3}', value):
        value = (lambda .0: pass# WARNING: Decompyle incomplete
)(value())
    if len(value) == 6 and re.fullmatch('[0-9a-fA-F]{6}', value):
        return f'''#{value.upper()}'''
    if ''.join(value) == 8 and re.fullmatch('[0-9a-fA-F]{8}', value):
        return f'''#{value[-6:].upper()}'''


def _relative_luminance(hex_color = None):
    pass
# WARNING: Decompyle incomplete


def contrast_ratio(foreground = None, background = None):
    fg = _relative_luminance(foreground)
    bg = _relative_luminance(background)
    lighter = max(fg, bg)
    darker = min(fg, bg)
    return (lighter + 0.05) / (darker + 0.05)


def readable_text_on(background = None, *, prefer_dark):
    '''Return the readable text color for a solid background.'''
    if not _normalize_hex_color(background):
        _normalize_hex_color(background)
    bg = WALLET_SURFACE
    dark_ratio = contrast_ratio(prefer_dark, bg)
    light_ratio = contrast_ratio(WALLET_DARK_TEXT_PRIMARY, bg)
    if dark_ratio >= light_ratio:
        return prefer_dark


def wallet_color_tokens(*, is_dark):
    primary = WALLET_BLUE_DARK if is_dark else WALLET_BLUE
    background = WALLET_DARK_BG if is_dark else WALLET_BG
    surface = WALLET_DARK_SURFACE if is_dark else WALLET_SURFACE
    surface_high = WALLET_DARK_SURFACE_HIGH if is_dark else WALLET_SURFACE_SOFT
    if is_dark:
        return WalletColorTokens(background = background, surface = surface, surface_high = surface_high, primary = primary, on_primary = readable_text_on(primary), text_primary = WALLET_DARK_TEXT_PRIMARY if is_dark else WALLET_LIGHT_TEXT_PRIMARY, text_secondary = WALLET_DARK_TEXT_SECONDARY if is_dark else WALLET_LIGHT_TEXT_SECONDARY, text_disabled = WALLET_DARK_TEXT_DISABLED if is_dark else WALLET_LIGHT_TEXT_DISABLED, warning = WALLET_WARNING_DARK if is_dark else WALLET_WARNING_LIGHT, success = WALLET_SUCCESS_DARK if is_dark else WALLET_SUCCESS_LIGHT, error = WALLET_ERROR_DARK if is_dark else WALLET_ERROR_LIGHT, border = ft.Colors.with_opacity(0.54 if is_dark else 1, WALLET_DARK_BORDER))
    return WalletColorTokens(background = background, surface = surface, surface_high = surface_high, primary = primary, on_primary = readable_text_on(primary), text_primary = WALLET_DARK_TEXT_PRIMARY if is_dark else WALLET_LIGHT_TEXT_PRIMARY, text_secondary = WALLET_DARK_TEXT_SECONDARY if is_dark else WALLET_LIGHT_TEXT_SECONDARY, text_disabled = WALLET_DARK_TEXT_DISABLED if is_dark else WALLET_LIGHT_TEXT_DISABLED, warning = WALLET_WARNING_DARK if is_dark else WALLET_WARNING_LIGHT, success = WALLET_SUCCESS_DARK if is_dark else WALLET_SUCCESS_LIGHT, error = WALLET_ERROR_DARK if is_dark else WALLET_ERROR_LIGHT, border = None(ft.Colors.with_opacity, 0.54 if is_dark else 1))


def wallet_color_scheme(*, is_dark):
    '''Build the semantic Material palette used by unstyled Flet controls.

    Several views intentionally use Material colors such as ``ON_SURFACE`` and
    ``SURFACE_CONTAINER_HIGH``. Defining the complete scheme keeps those
    controls readable and visually consistent with the custom wallet surfaces
    in both themes instead of relying on seed-generated defaults.
    '''
    tokens = wallet_color_tokens(is_dark = is_dark)
# WARNING: Decompyle incomplete


def wallet_shadow(strength = None, *, blur, y):
    return ft.BoxShadow(blur_radius = blur, spread_radius = -4, color = ft.Colors.with_opacity(strength, WALLET_NAVY), offset = ft.Offset(0, y))


def wallet_soft_shadow(strength = None, *, blur, y):
    return ft.BoxShadow(blur_radius = blur, spread_radius = -2, color = ft.Colors.with_opacity(strength, WALLET_NAVY), offset = ft.Offset(0, y))


def wallet_glow_shadow(strength = None, *, color, blur, y):
    return ft.BoxShadow(blur_radius = blur, spread_radius = -5, color = ft.Colors.with_opacity(strength, color), offset = ft.Offset(0, y))


def wallet_primary_gradient():
    return ft.LinearGradient(begin = ft.Alignment.TOP_LEFT, end = ft.Alignment.BOTTOM_RIGHT, colors = [
        '#0F766E',
        WALLET_BLUE,
        '#155E75'])


def wallet_dark_page_gradient():
    return ft.LinearGradient(begin = ft.Alignment.TOP_LEFT, end = ft.Alignment.BOTTOM_RIGHT, colors = [
        WALLET_DARK_BG,
        WALLET_DARK_BG_ALT])


def wallet_dark_panel_gradient():
    return ft.LinearGradient(begin = ft.Alignment.TOP_LEFT, end = ft.Alignment.BOTTOM_RIGHT, colors = [
        ft.Colors.with_opacity(0.98, WALLET_DARK_SURFACE_HIGH),
        ft.Colors.with_opacity(0.98, WALLET_DARK_SURFACE)])


def wallet_card_border(*, is_dark, tone, opacity):
    if not tone:
        tone
    base = WALLET_DARK_BORDER if is_dark else WALLET_BORDER
# WARNING: Decompyle incomplete


def wallet_accent_blue(dark_theme = None):
    '''Blue accent with better contrast on dark backgrounds.'''
    if dark_theme:
        return WALLET_BLUE_DARK


def wallet_text_style(size = None, *, weight, color):
    return ft.TextStyle(size = size, weight = weight, color = color, height = WALLET_TEXT_LINE_HEIGHT, letter_spacing = 0, font_family = WALLET_READABLE_FONT_FAMILY)


def wallet_text_theme(*, color):
    return ft.TextTheme(display_large = wallet_text_style(36, weight = ft.FontWeight.W_700, color = color), display_medium = wallet_text_style(32, weight = ft.FontWeight.W_700, color = color), display_small = wallet_text_style(28, weight = ft.FontWeight.W_700, color = color), headline_large = wallet_text_style(26, weight = ft.FontWeight.W_700, color = color), headline_medium = wallet_text_style(24, weight = ft.FontWeight.W_700, color = color), headline_small = wallet_text_style(22, weight = ft.FontWeight.W_700, color = color), title_large = wallet_text_style(20, weight = ft.FontWeight.W_700, color = color), title_medium = wallet_text_style(18, weight = ft.FontWeight.W_700, color = color), title_small = wallet_text_style(16, weight = ft.FontWeight.W_600, color = color), body_large = wallet_text_style(16, weight = ft.FontWeight.W_400, color = color), body_medium = wallet_text_style(14, weight = ft.FontWeight.W_400, color = color), body_small = wallet_text_style(13, weight = ft.FontWeight.W_400, color = color), label_large = wallet_text_style(14, weight = ft.FontWeight.W_600, color = color), label_medium = wallet_text_style(13, weight = ft.FontWeight.W_600, color = color), label_small = wallet_text_style(12, weight = ft.FontWeight.W_600, color = color))


def wallet_loading_state(*, title, is_dark, message, icon, tone, compact, expand, outlined):
    '''Build a lightweight local loading state without blocking the page.'''
    tokens = wallet_color_tokens(is_dark = is_dark)
    if not tone:
        tone
    accent = tokens.primary
    indicator_size = 42 if compact else 50
    indicator_controls = [
        ft.ProgressRing(width = indicator_size, height = indicator_size, stroke_width = 2.6 if compact else 3, color = accent, bgcolor = ft.Colors.with_opacity(0.12, accent))]
# WARNING: Decompyle incomplete


def wallet_empty_state(*, title, is_dark, message, icon, tone, compact, action, expand, outlined):
    '''Build a calm, reusable empty/result state for cards and dialogs.'''
    tokens = wallet_color_tokens(is_dark = is_dark)
    if not tone:
        tone
    accent = tokens.primary
    controls = [
        ft.Container(width = 42 if compact else 50, height = 42 if compact else 50, border_radius = BORDER_RADIUS_MD if compact else BORDER_RADIUS_LG, bgcolor = ft.Colors.with_opacity(0.14 if is_dark else 0.09, accent), alignment = ft.Alignment.CENTER, content = ft.Icon(icon, size = ICON_SIZE_MD if compact else 24, color = accent)),
        ft.Text(title, size = 14 if compact else 15, weight = ft.FontWeight.W_700, color = tokens.text_primary, text_align = ft.TextAlign.CENTER)]
    if message:
        controls.append(ft.Text(message, size = 12 if compact else 13, weight = ft.FontWeight.W_500, color = tokens.text_secondary, text_align = ft.TextAlign.CENTER))
# WARNING: Decompyle incomplete


def safe_area(content = None, *, left, top, right, bottom, expand):
    '''Wrap content in `SafeArea` when the control exists in the local Flet build.'''
    safe_area_cls = getattr(ft, 'SafeArea', None)
# WARNING: Decompyle incomplete


def wallet_surface_gradient():
    return ft.LinearGradient(begin = ft.Alignment.TOP_LEFT, end = ft.Alignment.BOTTOM_RIGHT, colors = [
        WALLET_SURFACE,
        WALLET_SURFACE_SOFT])

