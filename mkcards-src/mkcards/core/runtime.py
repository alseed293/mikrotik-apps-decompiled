# Source Generated with Decompyle++
# File: runtime.pyc (Python 3.12)

'''Runtime boot helpers used before the Flet UI starts.'''
from __future__ import annotations
import os
import sys
from contextlib import suppress
from pathlib import Path
_INSTANCE_LOCKS: 'list[object]' = []

def default_data_dir_for_lock():
    '''Return the platform default data directory used for instance locks.'''
    if os.name == 'nt':
        local_app_data = os.environ.get('LOCALAPPDATA')
        base = Path(local_app_data) if local_app_data else Path.home() / 'AppData' / 'Local'
        return base / 'MKCards'
    xdg = None.environ.get('XDG_DATA_HOME')
    base = Path(xdg) if xdg else Path.home() / '.local' / 'share'
    return base / 'mkcards'


def show_instance_limit_message(limit = None):
    '''Show a clear message when the configured instance limit is reached.'''
    if os.name == 'nt':
        suppress(Exception)
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, f'''MKCards is already running in {limit} windows. Close one window before opening another.''', 'MKCards', 64)
        None(None, None)
        return None
    print(f'''MKCards is already running in {limit} windows.''', file = sys.stderr)
    return None
    with None:
        if not None:
            pass
    continue


def try_lock_instance_slot(path = None):
    '''Try to lock one runtime slot file and return its open handle on success.'''
    path.parent.mkdir(parents = True, exist_ok = True)
    if os.name == 'nt':
        import msvcrt
        handle = path.open('a+b')
        
        try:
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            return handle
            import fcntl
            handle = path.open('a+b')
            
            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                return handle
                except OSError:
                    handle.close()
                    return None
            except OSError:
                handle.close()
                return None




def enforce_instance_limit(limit = None):
    '''Prevent more than ``limit`` concurrent desktop app instances.'''
    if limit <= 0:
        return None
    if not os.environ.get('MKCARDS_DATA_DIR'):
        os.environ.get('MKCARDS_DATA_DIR')
    data_dir = Path(default_data_dir_for_lock()).resolve()
    lock_dir = data_dir / 'runtime'
# WARNING: Decompyle incomplete


def resolve_app_dir():
    '''Resolve the application root for source and frozen builds.'''
    if getattr(sys, 'frozen', False):
        
        try:
            return Path(sys.executable).resolve().parent
            return Path(__file__).resolve().parents[3]
        except Exception:
            continue



def resolve_assets_dir():
    '''Resolve the assets directory passed to Flet.'''
    env_assets_dir = os.environ.get('FLET_ASSETS_DIR')
    if env_assets_dir:
        return env_assets_dir
    candidates = None
    bundled_root = getattr(sys, '_MEIPASS', None)
    if bundled_root:
        candidates.append(Path(str(bundled_root)) / 'assets')
    if getattr(sys, 'frozen', False):
        suppress(Exception)
        candidates.append(Path(sys.executable).resolve().parent / 'assets')
        None(None, None)
    candidates.append(Path(__file__).resolve().parents[3] / 'assets')
    candidates.append(Path.cwd() / 'assets')
    for assets_dir in candidates:
        if not assets_dir.exists():
            continue
        
        return candidates, str(assets_dir)
    return 'assets'
    with None:
        if not None:
            pass
    continue


def resolve_upload_dir():
    '''Resolve and create the upload directory used by Flet.'''
    data_dir = os.environ.get('MKCARDS_DATA_DIR')
    if not os.environ.get('MKCARDS_UPLOAD_DIR'):
        os.environ.get('MKCARDS_UPLOAD_DIR')
    upload_dir = Path(Path(data_dir) / 'uploads' if data_dir else Path.cwd() / '.mkcards_uploads').resolve()
    upload_dir.mkdir(parents = True, exist_ok = True)
    return upload_dir


def resolve_data_dir(upload_dir = None):
    '''Resolve and create the application data directory.'''
    if not os.environ.get('MKCARDS_DATA_DIR'):
        os.environ.get('MKCARDS_DATA_DIR')
    data_dir = Path(upload_dir.parent).resolve()
    data_dir.mkdir(parents = True, exist_ok = True)
    return data_dir

