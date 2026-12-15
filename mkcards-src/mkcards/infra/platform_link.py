# Source Generated with Decompyle++
# File: platform_link.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import os
import subprocess
import sys
import webbrowser
from contextlib import suppress
from pathlib import Path
from typing import Any, Callable

try:
    import flet as ft
    from mkcards.application.platform_link_service import PlatformLinkService
    
    class DefaultPlatformLinkAdapter:
        
        def __init__(self = None, *, page, is_remote_mobile_frontend, is_mobile_platform, normalize_external_url, local_http_url_for_file, ensure_overlay_control, log_exception):
            self._page = page
            self._is_remote_mobile_frontend = is_remote_mobile_frontend
            self._is_mobile_platform = is_mobile_platform
            self._normalize_external_url = normalize_external_url
            self._local_http_url_for_file = local_http_url_for_file
            self._ensure_overlay_control = ensure_overlay_control
            self._log_exception = log_exception
            self._url_launcher_service = None

        
        def open_file(self = None, path = None):
            if not path.exists():
                raise FileNotFoundError(str(path))
            if self._is_remote_mobile_frontend():
                return False
            if bool(self._is_mobile_platform()):
                return bool(self.open_in_browser(path))
            if None.name == 'nt':
                return self._open_windows_file_foreground(path)
            opener = 'open' if None.platform == 'darwin' else 'xdg-open'
            subprocess.Popen([
                opener,
                str(path)], stdout = subprocess.DEVNULL, stderr = subprocess.DEVNULL)
            return True

        
        def _open_windows_file_foreground(self = None, path = None):
            target = str(path)
        # WARNING: Decompyle incomplete

        
        def _focus_windows_file_async(self = None, path = None):
            target = str(path)
            env = os.environ.copy()
            env['MKCARDS_OPEN_FILE_PATH'] = target
            script = '\n$path = $env:MKCARDS_OPEN_FILE_PATH\nif ([string]::IsNullOrWhiteSpace($path)) { exit 2 }\ntry {\n    $shell = New-Object -ComObject WScript.Shell\n    $title = [System.IO.Path]::GetFileNameWithoutExtension($path)\n    for ($i = 0; $i -lt 18; $i++) {\n        Start-Sleep -Milliseconds 180\n        if (-not [string]::IsNullOrWhiteSpace($title)) {\n            if ($shell.AppActivate($title)) { break }\n        }\n    }\n} catch {}\n'
        # WARNING: Decompyle incomplete

        
        def _open_windows_file_with_powershell(self = None, path = None):
            target = str(path)
            env = os.environ.copy()
            env['MKCARDS_OPEN_FILE_PATH'] = target
            script = '\n$path = $env:MKCARDS_OPEN_FILE_PATH\nif ([string]::IsNullOrWhiteSpace($path)) { exit 2 }\ntry {\n    $proc = Start-Process -FilePath $path -WindowStyle Maximized -PassThru\n    $shell = New-Object -ComObject WScript.Shell\n    $title = [System.IO.Path]::GetFileNameWithoutExtension($path)\n    for ($i = 0; $i -lt 18; $i++) {\n        Start-Sleep -Milliseconds 180\n        if ($proc -and $proc.Id -and $shell.AppActivate([int]$proc.Id)) { break }\n        if (-not [string]::IsNullOrWhiteSpace($title)) {\n            if ($shell.AppActivate($title)) { break }\n        }\n    }\n} catch {\n    Start-Process -FilePath $path -WindowStyle Maximized\n}\n'
        # WARNING: Decompyle incomplete

        
        def open_in_browser(self = None, path = None):
            if not path.exists():
                raise FileNotFoundError(str(path))
            if self._is_remote_mobile_frontend():
                return False
            is_mobile = bool(self._is_mobile_platform())
            if is_mobile:
                url = self._local_http_url_for_file(path)
                if not url:
                    return False
                    url = path.resolve().as_uri()
            if not is_mobile:
                suppress(Exception)
                if bool(webbrowser.open_new_tab(url)):
                    None(None, None)
                    return True
                None(None, None)
            launch_url = getattr(self._page, 'launch_url', None)
            if callable(launch_url):
                
                try:
                    result = launch_url(url)
                    if isinstance(result, bool) or result:
                        return True
                        
                        try:
                            if is_mobile:
                                return True
                            
                            try:
                                return bool(webbrowser.open_new_tab(url))
                                with None:
                                    if not None:
                                        pass
                                continue
                                except TypeError:
                                    result = launch_url(url = url)
                                    if isinstance(result, bool) or result:
                                        return True
                                        if is_mobile:
                                            return True
                                        else:
                                            except Exception:
                                                pass
                                        except Exception:
                                            continue
                                        except Exception:
                                            return False




        
        def open_web_url(self = None, url = None):
            target = self._normalize_external_url(url)
            if not target:
                return False
            is_mobile = bool(self._is_mobile_platform())
            if is_mobile and self._run_async_background(self.launch_web_url_async, target):
                return True
            if not is_mobile:
                suppress(Exception)
                if bool(webbrowser.open_new_tab(target)):
                    None(None, None)
                    return True
                None(None, None)
            launch_url = getattr(self._page, 'launch_url', None)
            if callable(launch_url):
                
                try:
                    result = launch_url(target)
                    if isinstance(result, bool) or result:
                        return True
                        
                        try:
                            if is_mobile:
                                return True
                            
                            try:
                                return bool(webbrowser.open_new_tab(target))
                                with None:
                                    if not None:
                                        pass
                                continue
                                except TypeError:
                                    result = launch_url(url = target)
                                    if isinstance(result, bool) or result:
                                        return True
                                        if is_mobile:
                                            return True
                                        else:
                                            except Exception:
                                                pass
                                        except Exception:
                                            continue
                                        except Exception:
                                            return False




        
        async def launch_web_url_async(self = None, url = None):
            pass
        # WARNING: Decompyle incomplete

        
        async def launch_file_async(self = None, path = None):
            pass
        # WARNING: Decompyle incomplete

        
        def _log_exception_if_possible(self = None, exc = None, context = None):
            pass
        # WARNING: Decompyle incomplete

        _run_async_background = (lambda callback = None, value = None: try:
loop = asyncio.get_running_loop()try:
loop.create_task(callback(value))Trueexcept RuntimeError:
Falseexcept Exception:
False)()

    
    def build_platform_link_service(*, page, is_remote_mobile_frontend, is_mobile_platform, normalize_external_url, local_http_url_for_file, ensure_overlay_control, log_exception):
        return PlatformLinkService(adapter = DefaultPlatformLinkAdapter(page = page, is_remote_mobile_frontend = is_remote_mobile_frontend, is_mobile_platform = is_mobile_platform, normalize_external_url = normalize_external_url, local_http_url_for_file = local_http_url_for_file, ensure_overlay_control = ensure_overlay_control, log_exception = log_exception))

    return None
except Exception:
    ft = None
    continue

