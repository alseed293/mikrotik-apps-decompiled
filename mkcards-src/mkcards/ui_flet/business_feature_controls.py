# Source Generated with Decompyle++
# File: business_feature_controls.pyc (Python 3.12)

'''Small UI bindings for signed business-policy features.

The operation layer remains the final authority.  These helpers only make a
known paid denial visible before a user opens a dialog or starts a workflow.
'''
from __future__ import annotations
import flet as ft

def ensure_business_feature_allowed_ui(ctrl = None, feature = None):
    """Run the controller's policy preflight when the current UI supports it."""
    preflight = getattr(ctrl, 'ensure_business_feature_allowed_ui', None)
    if callable(preflight):
        return bool(preflight(feature))


def business_feature_button_binding(ctrl = None, *, feature, icon, on_click, tooltip):
    '''Return a policy-aware icon/callback while keeping denials clickable.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'business_feature_button_binding',
    'ensure_business_feature_allowed_ui']
