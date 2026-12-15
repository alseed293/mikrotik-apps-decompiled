# Source Generated with Decompyle++
# File: settings_tabs.pyc (Python 3.12)

from __future__ import annotations
SETTINGS_TAB_ORDER: 'tuple[str, ...]' = ('settings', 'feedback', 'backups')
_SETTINGS_TAB_KEYS = frozenset(SETTINGS_TAB_ORDER)

def normalize_settings_tab(value = None):
    if not value:
        value
    key = str('').strip().lower()
    if key in _SETTINGS_TAB_KEYS:
        return key
    return None[0]


def build_settings_tab_content(value = None, *args, **kwargs):
    key = normalize_settings_tab(value)
    if key == 'feedback':
        build = build_settings_feedback_tab
        import feedback
    elif key == 'backups':
        build = build_settings_backups_tab
        import backups
    else:
        build = build_settings_management_tab
        import management
# WARNING: Decompyle incomplete

