# Source Generated with Decompyle++
# File: access_policy.pyc (Python 3.12)

__doc__ = 'Client contract for server policy and asynchronously reported free usage.\n\nThe session snapshot feeds a separate durable local quota ledger. No per-batch\nserver authorization is requested. This module never derives a plan from dates,\nperforms networking, or replaces existing trusted-session/device/router checks.\nCallers supply authenticated server time and persist operation identities.\n'
from __future__ import annotations
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
import re
from types import MappingProxyType
from urllib.parse import urlsplit
from uuid import UUID, uuid5
Feature = <NODE:12>()
# WARNING: Decompyle incomplete
