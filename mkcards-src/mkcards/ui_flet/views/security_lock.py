# Source Generated with Decompyle++
# File: security_lock.pyc (Python 3.12)

from __future__ import annotations
import flet as ft
from mkcards.ui_flet.wallet_theme import BORDER_RADIUS_LG, BORDER_RADIUS_MD, readable_text_on, wallet_color_tokens

def _first_support_url(ctrl = None):
    
    try:
        links = ctrl.get_client_api_admin_contact_links(refresh = False)
        if not isinstance(links, dict):
            return None
        for key in ('whatsapp_url', 'telegram_url', 'facebook_url', 'instagram_url'):
            if not links.get(key):
                links.get(key)
            value = str('').strip()
            if not value:
                continue
            
            return ('whatsapp_url', 'telegram_url', 'facebook_url', 'instagram_url'), value
        return None
    except Exception:
        continue



def build_security_lock_view(ctrl = None):
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'build_security_lock_view']
