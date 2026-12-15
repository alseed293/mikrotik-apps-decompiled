# Source Generated with Decompyle++
# File: logging_setup.pyc (Python 3.12)

'''Forward runtime errors to the application server without local log files.'''
from __future__ import annotations
import logging
import sys
import threading
from pathlib import Path
from typing import Callable
from mkcards.config import AppConfig
_CONFIGURED = False
_LOG_PATH: 'Path | None' = None
_REMOTE_ERROR_REPORTER: 'Callable[[logging.LogRecord], None] | None' = None
_REMOTE_REPORT_GUARD = threading.local()

class _RemoteErrorHandler(logging.Handler):
    '''Forward ERROR records to the configured server reporter without recursion.'''
    
    def emit(self = None, record = None):
        reporter = _REMOTE_ERROR_REPORTER
    # WARNING: Decompyle incomplete



def set_remote_error_reporter(reporter = None):
    '''Set the application-owned server sink for all ERROR/CRITICAL records.'''
    global _REMOTE_ERROR_REPORTER
    _REMOTE_ERROR_REPORTER = reporter
    root = logging.getLogger()
    if not (lambda .0: pass# WARNING: Decompyle incomplete
)(root.handlers()):
        handler = _RemoteErrorHandler(level = logging.ERROR)
        root.addHandler(handler)
        return None


def _remove_stale_client_log_files(config = None):
    '''Remove app-owned log files that older installed builds may have created.'''
    data_dir = config.data_dir
    for path in (data_dir / 'mkcards.log', data_dir / 'logs' / 'mkcards.log'):
        if path.is_file():
            path.unlink()
    continue
    
    try:
        for path in data_dir.rglob('*.log'):
            if not path.is_file():
                continue
                
                try:
                    path.unlink()
                    continue
                    
                    try:
                        logs_dir = data_dir / 'logs'
                        if logs_dir.is_dir():
                            import shutil
                            shutil.rmtree(logs_dir, ignore_errors = True)
                            return None
                        return None
                        except Exception:
                            continue
                        except Exception:
                            continue
                    except Exception:
                        return None





def setup_logging(config = None):
    '''Configure server error reporting once; return an empty local path.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'set_remote_error_reporter',
    'setup_logging']
