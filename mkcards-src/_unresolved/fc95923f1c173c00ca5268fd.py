# Source Generated with Decompyle++
# File: fc95923f1c173c00ca5268fd.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import logging
import os
import shutil
from contextlib import suppress
from math import isfinite
from pathlib import Path
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import readable_text_on, wallet_text_style
from mkcards.application.create_batch import CreateBatchRequest
from mkcards.domain.enums import PasswordMode
from mkcards.infra.android_background_operation import begin_android_background_operation
from component_base import _ComponentBase, _ElapsedTimer
from constants import build_generation_alphabet
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def _hotspot_plan_has_ending_limit(plan = None):
    '''Return whether the plan has at least one effective card-ending limit.'''
    for field_name in ('download_value', 'validity_value', 'time_value'):
        value = float(getattr(plan, field_name, None))
        if not isfinite(value):
            continue
        if not value > 0:
            continue
        ('download_value', 'validity_value', 'time_value')
        return True
    return False
    except (TypeError, ValueError):
        continue


class _PrintBox(_ComponentBase):
    pass
# WARNING: Decompyle incomplete

