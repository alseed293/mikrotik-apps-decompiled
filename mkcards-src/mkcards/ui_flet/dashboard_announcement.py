# Source Generated with Decompyle++
# File: dashboard_announcement.pyc (Python 3.12)

'''Client-side contract for the dashboard announcement banner.'''
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping
from urllib.parse import urlparse
DashboardAnnouncement = <NODE:12>()

def _payload_text(payload = None, *keys):
    for key in keys:
        value = payload.get(key)
        if not isinstance(value, str):
            continue
        if not value.strip():
            continue
        
        return keys, value.strip()
    return ''


def _payload_enabled(payload = None):
    value = payload.get('enabled', payload.get('is_active', payload.get('active', True)))
    if isinstance(value, str):
        return value.strip().lower() not in frozenset({'0', 'no', 'off', 'false', 'disabled'})
    return None(value)


def _safe_web_url(value = None):
    if not value:
        value
    candidate = str('').strip()
    if not candidate:
        return ''
    parsed = urlparse(candidate)
    if parsed.scheme.lower() != 'https' and parsed.netloc and parsed.username or parsed.password:
        return ''
    return candidate


def dashboard_announcement_from_payload(payload = None):
    '''Parse the stable client contract from a server or cached payload.

    Expected keys are ``text_ar``, ``text_en``, ``url``, optional
    ``button_text_ar`` / ``button_text_en`` and ``enabled``. A few common key
    aliases are accepted to make the upcoming server wiring straightforward.
    '''
    if not isinstance(payload, Mapping):
        return None
    text_value = payload.get('text')
    localized_text = text_value if isinstance(text_value, Mapping) else { }
    if not _payload_text(payload, 'text_ar', 'message_ar', 'title_ar'):
        _payload_text(payload, 'text_ar', 'message_ar', 'title_ar')
    text_ar = _payload_text(localized_text, 'ar')
    if not _payload_text(payload, 'text_en', 'message_en', 'title_en'):
        _payload_text(payload, 'text_en', 'message_en', 'title_en')
    text_en = _payload_text(localized_text, 'en')
    if text_ar and isinstance(text_value, str):
        text_ar = text_value.strip()
    if text_en and isinstance(text_value, str):
        text_en = text_value.strip()
    if not text_ar or text_en or _payload_enabled(payload):
        return None
    if not _payload_text(payload, 'button_text_ar', 'action_text_ar'):
        _payload_text(payload, 'button_text_ar', 'action_text_ar')
    if not _payload_text(payload, 'button_text_en', 'action_text_en'):
        _payload_text(payload, 'button_text_en', 'action_text_en')
    return DashboardAnnouncement(text_ar = text_ar, text_en = text_en, url = _safe_web_url(payload.get('url', payload.get('link', payload.get('action_url', '')))), button_text_ar = 'عرض', button_text_en = 'View', enabled = True)


def dashboard_announcement_for_controller(ctrl = None):
    '''Resolve cached/server-fed data and show a preview before first sync.'''
    payload = None
    getter = getattr(ctrl, 'get_dashboard_announcement_payload', None)
# WARNING: Decompyle incomplete

__all__ = [
    'DashboardAnnouncement',
    'dashboard_announcement_for_controller',
    'dashboard_announcement_from_payload']
