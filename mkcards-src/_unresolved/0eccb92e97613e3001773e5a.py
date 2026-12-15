# Source Generated with Decompyle++
# File: 0eccb92e97613e3001773e5a.pyc (Python 3.12)

from __future__ import annotations
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any
DEFAULT_API_BASE_URL = 'https://mkcards.net'
DEFAULT_REQUEST_TIMEOUT_SECONDS = 10
DEFAULT_APP_VERSION = '2.0.1'

def normalize_base_url(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return DEFAULT_API_BASE_URL
    return None.rstrip('/')

ClientApiConfig = <NODE:12>()
