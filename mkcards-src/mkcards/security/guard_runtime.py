# Source Generated with Decompyle++
# File: guard_runtime.pyc (Python 3.12)

'''Bounded, read-only runtime observations used by the central security guard.

These probes cannot observe arbitrary external process_vm_readv or proc/mem
reads. Missing permission or platform support means unknown, never an attack.
'''
from __future__ import annotations
import os
import sys
from contextlib import contextmanager
from contextvars import ContextVar
from itertools import islice
from pathlib import Path
from types import CodeType
from typing import Callable, Iterator, TypeVar
_T = TypeVar('_T')
_PROBE_CACHE: 'ContextVar[dict[object, object] | None]' = ContextVar('security_guard_probes', default = None)
probe_snapshot = (lambda : pass# WARNING: Decompyle incomplete
)()

def cached_probe(key = None, reader = None):
    cache = _PROBE_CACHE.get()
# WARNING: Decompyle incomplete


def bounded_text(path = None, *, limit):
    pass
# WARNING: Decompyle incomplete


def thread_names():
    '''Only inspect our own bounded Linux/Android thread list; no target access.'''
    
    def read():
        names = set()
        
        try:
            entries = os.scandir('/proc/self/task')
            for entry in islice(entries, 256):
                if not entry.name.isdigit():
                    continue
                value = bounded_text(str(Path(entry.path) / 'comm'), limit = 256).strip().lower()
                if not value:
                    continue
                names.add(value)
            
            try:
                None(None, None)
                return tuple(sorted(names))
                with None:
                    if not None:
                        pass
                
                try:
                    continue
                except OSError:
                    continue




    return cached_probe('thread_names', read)


def executable_library_names(maps_text = None):
    '''Use actual executable mapping basenames, not arbitrary parent path text.'''
    names = set()
    for line in maps_text.splitlines():
        fields = line.split(None, 5)
        if len(fields) != 6 or 'x' not in fields[1]:
            continue
        path = fields[5].removesuffix(' (deleted)')
        name = path.rsplit('/', 1)[-1].lower().removeprefix('memfd:')
        if not name.endswith('.so') and '.so.' in name:
            continue
        names.add(name)
    return tuple(sorted(names))


def windows_module_names():
    '''Enumerate at most 512 modules in our own process with pointer-safe APIs.'''
    
    def read():
        if os.name != 'nt':
            return ()
        
        try:
            import ctypes
            wintypes = wintypes
            import ctypes
            kernel32 = ctypes.WinDLL('kernel32', use_last_error = True)
            psapi = ctypes.WinDLL('psapi', use_last_error = True)
            kernel32.GetCurrentProcess.argtypes = []
            kernel32.GetCurrentProcess.restype = wintypes.HANDLE
            psapi.EnumProcessModules.argtypes = [
                wintypes.HANDLE,
                ctypes.POINTER(wintypes.HMODULE),
                wintypes.DWORD,
                ctypes.POINTER(wintypes.DWORD)]
            psapi.EnumProcessModules.restype = wintypes.BOOL
            kernel32.GetModuleFileNameW.argtypes = [
                wintypes.HMODULE,
                wintypes.LPWSTR,
                wintypes.DWORD]
            kernel32.GetModuleFileNameW.restype = wintypes.DWORD
            modules = wintypes.HMODULE * 512()
            needed = wintypes.DWORD()
            if not psapi.EnumProcessModules(kernel32.GetCurrentProcess(), modules, ctypes.sizeof(modules), ctypes.byref(needed)):
                return ()
                
                try:
                    count = min(512, needed.value // ctypes.sizeof(wintypes.HMODULE))
                    names = set()
                    for module in modules[:count]:
                        path = ctypes.create_unicode_buffer(1024)
                        length = kernel32.GetModuleFileNameW(module, path, len(path))
                        if  < 0, length:
                            if not 0, length < len(path):
                                continue
                                
                                try:
                                    pass
                                continue
                                names.add(path.value.rsplit('\\', 1)[-1].lower())
                                continue
                                return tuple(sorted(names))
                                except (OSError, AttributeError, TypeError, ValueError):
                                    return ()




    return cached_probe('windows_modules', read)


class GuardCodeBaseline:
    '''Detect later replacement of selected guard callables in this process.

    The baseline is not a signed disk manifest. It cannot prove integrity before
    import or defeat an attacker controlling Python itself. PyArmor can rewrite
    code during initialization, so its callables are checked by identity only.
    '''
    
    def __init__(self = None, namespace = None, names = None):
        pass
    # WARNING: Decompyle incomplete

    
    def changed(self = None, namespace = None):
        pass
    # WARNING: Decompyle incomplete


