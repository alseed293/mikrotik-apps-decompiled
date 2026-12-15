# Source Generated with Decompyle++
# File: button_loading.pyc (Python 3.12)

'''Reusable, non-blocking loading state for Flet action controls.

The helper is deliberately capability-based instead of checking concrete Flet
classes.  This keeps it compatible with ``Button`` and its deprecated aliases,
``IconButton`` variants, and custom clickable ``Container`` controls.
'''
from __future__ import annotations
import inspect
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import TypeVar
import flet as ft
T = TypeVar('T')
_MISSING = object()
_ACTIVE_CONTROLS: 'set[int]' = set()
_ButtonState = <NODE:12>()

def _snapshot(control = None):
    return _ButtonState(disabled = getattr(control, 'disabled', _MISSING), content = getattr(control, 'content', _MISSING), icon = getattr(control, 'icon', _MISSING), selected_icon = getattr(control, 'selected_icon', _MISSING))


def _restore(control = None, state = None):
    for name, value in (('disabled', state.disabled), ('content', state.content), ('icon', state.icon), ('selected_icon', state.selected_icon)):
        if not value is not _MISSING:
            continue
        setattr(control, name, value)


def _loading_ring(*, size, color):
    return ft.ProgressRing(width = size, height = size, stroke_width = 2, color = color)


def _stable_content_overlay(original_content = None, loading_content = None, *, fallback_size):
    '''Overlay loading UI while the invisible original reserves exact space.'''
    if isinstance(original_content, ft.Control):
        placeholder = original_content
# WARNING: Decompyle incomplete


def _apply_loading_view(control = None, state = None, *, loading_text, indicator_size, color):
    """Apply one atomic visual state without changing the control's dimensions."""
    control.disabled = True
    ring = _loading_ring(size = indicator_size, color = color)
# WARNING: Decompyle incomplete


def _update(control = None):
    update = getattr(control, 'update', None)
    if callable(update):
        
        try:
            update()
            return None
            return None
        except Exception:
            return None



async def _await_if_needed(value = None):
    pass
# WARNING: Decompyle incomplete


async def run_with_button_loading(button = None, operation = None, loading_text = None, *, on_error, indicator_size, color):
    """Run ``operation`` once while temporarily showing a loader in ``button``.

    ``loading_text=None`` preserves a standard button's original label, which is
    useful for intrinsic-width toolbars.  Exceptions are re-raised unless an
    ``on_error`` callback is provided; restoration always happens in ``finally``.
    """
    pass
# WARNING: Decompyle incomplete


def button_loading_handler(operation = None, loading_text = None, *, on_error, indicator_size, color):
    '''Adapt an event callback into an async Flet loading-button handler.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'button_loading_handler',
    'run_with_button_loading']
