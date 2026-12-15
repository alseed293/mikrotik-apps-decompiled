# Source Generated with Decompyle++
# File: um_sync_policy.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from typing import Literal
UmSyncPolicy = <NODE:12>()

def resolve_um_sync_policy(*, domain_mode, cloud_mode, fast_sync, full_accounting):
    if not (domain_mode or fast_sync) and full_accounting:
        return UmSyncPolicy('api_users')
    if cloud_mode:
        return None('cloud_snapshot')
    return None(None)

