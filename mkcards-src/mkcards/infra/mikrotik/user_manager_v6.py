# Source Generated with Decompyle++
# File: user_manager_v6.pyc (Python 3.12)

"""
RouterOS v6 User Manager script builders.

v6 User Manager lives under /tool user-manager and activates a user's profile
through the official create-and-activate-profile command. Keep this separate
from v7 builders so command shapes do not leak between versions.
"""
from __future__ import annotations

def _escape_routeros_string(value = None):
    return str(value).replace('\\', '\\\\').replace('"', '\\"').replace('\r', ' ').replace('\n', ' ').replace('\t', ' ')


def _join_script_lines(lines = None):
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(lines())


def _normalize_comment_mode(comment_mode = None):
    if not comment_mode:
        comment_mode
    mode = str('none').strip().lower()
    if mode in frozenset({'none', 'descr', 'comment'}):
        return mode


def build_add_users_script(*, customer, profile, script_name, usernames_literal, passwords_literal, comments_literal, location, include_profile, attach_profile, activate_profile, comment_mode, delay_snippet, disabled, collect_ids):
    pass
# WARNING: Decompyle incomplete


def build_activate_profiles_script(*, customer, profile, script_name, users_literal, delay_snippet, batch_command_enabled, profile_only_first_enabled, comment_filter, comment_update, comment_mode):
