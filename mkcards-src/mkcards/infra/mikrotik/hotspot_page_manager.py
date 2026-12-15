# Source Generated with Decompyle++
# File: hotspot_page_manager.pyc (Python 3.12)

__doc__ = 'Manage the login-page files selected by RouterOS Hotspot server profiles.\n\nThe RouterOS API is used to discover the effective ``html-directory`` while\nFTP is used for transferring the directory contents.  Deployments never\noverwrite the active page: MKCards uploads a complete version into a newly\nnamed directory and only then points the server profile at it.  Rolling back\ntherefore changes the profile path back and leaves both page versions intact.\n'
from __future__ import annotations
import ftplib
import hashlib
import io
import json
import logging
import os
import re
import secrets
import shutil
import stat
import tempfile
import time
import zipfile
from contextlib import ExitStack, contextmanager, suppress
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Iterator, Mapping
import rarfile
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession, normalize_routeros_endpoint
from mkcards.infra.mikrotik.temporary_ftp_firewall import TemporaryFtpFirewallLease, install_ftp_passive_port_hook, is_ftp_firewall_candidate, probe_ftp_passive_data_path, temporary_ftp_firewall_access
from mkcards.infra.text_encoding import decode_legacy_text
HOTSPOT_PROFILE_RESOURCE = '/ip/hotspot/profile'
HOTSPOT_SERVER_RESOURCE = '/ip/hotspot'
SYSTEM_RESOURCE = '/system/resource'
DISK_RESOURCE = '/disk'
_LOG = logging.getLogger('mkcards')
_MANIFEST_NAME = 'manifest.json'
_FILES_DIR_NAME = 'files'
_TEXT_EXTENSIONS = {
    '.js',
    '.md',
    '.asp',
    '.cfg',
    '.css',
    '.csv',
    '.inc',
    '.ini',
    '.map',
    '.svg',
    '.txt',
    '.xml',
    '.conf',
    '.text',
    '.htm',
    '.html',
    '.json'}
_HTML_EXTENSIONS = {
    '.htm',
    '.html'}
_WALLET_LOGIN_MARKERS = ('MKCARDS_WALLET_SALE_POPUP_START', 'MKCARDS_WALLET_SALE_IMAGE_START')
# WARNING: Decompyle incomplete
