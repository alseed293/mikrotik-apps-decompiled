# Source Generated with Decompyle++
# File: 0e3ef654783362d759f0a11c.pyc (Python 3.12)

from __future__ import annotations
import flet as ft
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_LG, wallet_color_tokens, wallet_soft_shadow

class _Panel:
    '''حاوية (Card) موحدة الشكل لكل صندوق داخل الشاشة.'''
    
    def __init__(self = None, *, title, accent, title_icon, content, compact, dark_theme, full_bleed, divider_only_on_full_bleed, hide_title_on_full_bleed):
        self.title = title
        self.accent = accent
        if not title_icon:
            title_icon
        self.title_icon = ft.Icons.DASHBOARD
        self.content = content
        self.compact = bool(compact)
        self.dark_theme = bool(dark_theme)
        self.full_bleed = bool(full_bleed)
        self.divider_only_on_full_bleed = bool(divider_only_on_full_bleed)
        self.hide_title_on_full_bleed = bool(hide_title_on_full_bleed)

    
    def build(self = None):
        tokens = wallet_color_tokens(is_dark = self.dark_theme)
        panel_bg = tokens.surface
        border_color = tokens.border
        accent_soft = ft.Colors.with_opacity(0.14 if self.dark_theme else 0.08, self.accent)
        title_color = tokens.text_primary
        subtitle_line = tokens.border
        if self.full_bleed:
            pass
        elif self.compact:
            pass
        
        if self.full_bleed:
            pass
        elif self.dark_theme:
            pass
        
        panel_style = ft.Padding.symmetric(horizontal = 8, vertical = 4)(border_radius = 12, bgcolor = 16, gradient = ft.ClipBehavior.NONE if self.full_bleed else ft.ClipBehavior.ANTI_ALIAS, border = None, padding = None, clip_behavior = wallet_soft_shadow, shadow = [
            0.035(0.025, blur = 16, y = 4)])
        if self.full_bleed:
            panel_style['border'] = None
        
        def attach_hover(panel = panel_bg):
            return panel

    # WARNING: Decompyle incomplete


