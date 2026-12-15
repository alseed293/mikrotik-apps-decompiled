# Source Generated with Decompyle++
# File: expired_um_delete.pyc (Python 3.12)

from __future__ import annotations
from collections.abc import Iterable
import re
from mkcards.ports.voucher_backend import DeletionReport

def partition_expired_um_saved_ids(rows = None):
    '''قسّم صفوف المنتهية إلى IDs صالحة وأسماء يجب تجاهلها.'''
    valid_rows = []
    missing_usernames = []
# WARNING: Decompyle incomplete


def merge_expired_um_missing_ids(report = None, missing_usernames = None):
    '''أضف IDs المحلية المفقودة إلى تقرير الحذف دون تحويلها إلى أخطاء.'''
    pass
# WARNING: Decompyle incomplete

__all__ = [
    'merge_expired_um_missing_ids',
    'partition_expired_um_saved_ids']
