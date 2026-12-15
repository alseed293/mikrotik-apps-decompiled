# Source Generated with Decompyle++
# File: 63fd6a5bd29fcbc5ddfdf13d.pyc (Python 3.12)

from registry import SETTINGS_TAB_ORDER, build_settings_tab_content, normalize_settings_tab

def build_settings_management_tab(*args, **kwargs):
    '''Load the management tab only when it is actually opened.'''
    build = build_settings_management_tab
    import management
# WARNING: Decompyle incomplete


def build_settings_feedback_tab(*args, **kwargs):
    '''Load the feedback tab only when it is actually opened.'''
    build = build_settings_feedback_tab
    import feedback
# WARNING: Decompyle incomplete


def build_settings_backups_tab(*args, **kwargs):
    '''Load the large backups module only when its tab is opened.'''
    build = build_settings_backups_tab
    import backups
# WARNING: Decompyle incomplete

__all__ = [
    'SETTINGS_TAB_ORDER',
    'build_settings_backups_tab',
    'build_settings_feedback_tab',
    'build_settings_management_tab',
    'build_settings_tab_content',
    'normalize_settings_tab']
