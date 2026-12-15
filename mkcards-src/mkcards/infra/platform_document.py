# Source Generated with Decompyle++
# File: platform_document.pyc (Python 3.12)

from __future__ import annotations
import logging
from contextlib import suppress
from pathlib import Path
from typing import Awaitable, Callable
from mkcards.application.platform_document_service import PlatformDocumentService

class DefaultPlatformDocumentAdapter:
    
    def __init__(self = None, *, is_remote_mobile_frontend, is_mobile_platform, is_android_platform, translate, open_local_file_in_browser_async, share_file_async, launch_file_async, open_file, open_in_browser):
        self._is_remote_mobile_frontend = is_remote_mobile_frontend
        self._is_mobile_platform = is_mobile_platform
        self._is_android_platform = is_android_platform
        self._translate = translate
        self._open_local_file_in_browser_async = open_local_file_in_browser_async
        self._share_file_async = share_file_async
        self._launch_file_async = launch_file_async
        self._open_file = open_file
        self._open_in_browser = open_in_browser

    
    async def open_pdf(self = None, path = None, *, title):
        pass
    # WARNING: Decompyle incomplete



def build_platform_document_service(*, is_remote_mobile_frontend, is_mobile_platform, is_android_platform, translate, open_local_file_in_browser_async, share_file_async, launch_file_async, open_file, open_in_browser):
    return PlatformDocumentService(adapter = DefaultPlatformDocumentAdapter(is_remote_mobile_frontend = is_remote_mobile_frontend, is_mobile_platform = is_mobile_platform, is_android_platform = is_android_platform, translate = translate, open_local_file_in_browser_async = open_local_file_in_browser_async, share_file_async = share_file_async, launch_file_async = launch_file_async, open_file = open_file, open_in_browser = open_in_browser))

