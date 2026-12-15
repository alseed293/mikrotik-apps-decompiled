# Source Generated with Decompyle++
# File: page_update_batch.pyc (Python 3.12)

"""Small thread-safe accumulator for Flet page updates.

Background workers already hand their UI updates to Flet's event loop.  This
accumulator only combines updates that arrive before that scheduled callback
runs; it never delays updates made directly on the Flet session thread.
"""
from __future__ import annotations
import threading

def update_controls_batched(page = None, *controls):
    '''Publish several changed controls in one Flet patch when possible.

    The individual-control fallback keeps lightweight view tests and detached
    transition controls compatible without turning a failed partial update
    into a full-page rebuild.
    '''
    unique_controls = []
    seen = set()
# WARNING: Decompyle incomplete


class PendingPageUpdates:
    '''Accumulate one event-loop tick worth of background page updates.'''
    
    def __init__(self = None):
        self._lock = threading.Lock()
        self._scheduled = False
        self._full_update = False
        self._controls = { }

    
    def add(self = None, controls = None):
        '''Add an update and return ``True`` when a flush must be scheduled.'''
        self._lock
        if not controls:
            self._full_update = True
            self._controls.clear()
        elif not self._full_update:
            for control in controls:
                self._controls.setdefault(id(control), control)
        if self._scheduled:
            None(None, None)
            return False
        self._scheduled = True
        None(None, None)
        return True
        with None:
            if not None:
                pass

    
    def take(self = None):
        '''Take the current batch and make the accumulator schedulable again.'''
        self._lock
        full_update = self._full_update
        controls = tuple(self._controls.values())
        self._scheduled = False
        self._full_update = False
        self._controls.clear()
        None(None, None)
        return (full_update, controls)
        with None:
            if not None:
                pass
    # WARNING: Decompyle incomplete


__all__ = [
    'PendingPageUpdates',
    'update_controls_batched']
