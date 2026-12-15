# Source Generated with Decompyle++
# File: 33d6e7d17c8965357d258dd3.pyc (Python 3.12)

from __future__ import annotations
from pathlib import Path
from typing import Protocol

class PlatformLinkPort(Protocol):
    
    def open_file(self = None, path = None):
        pass

    
    def open_in_browser(self = None, path = None):
        pass

    
    def open_web_url(self = None, url = None):
        pass

    
    async def launch_file_async(self = None, path = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def launch_web_url_async(self = None, url = None):
        pass
    # WARNING: Decompyle incomplete


