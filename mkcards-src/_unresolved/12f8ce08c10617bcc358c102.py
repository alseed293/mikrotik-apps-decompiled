# Source Generated with Decompyle++
# File: 12f8ce08c10617bcc358c102.pyc (Python 3.12)

'''Advanced User Manager tools with date-time based deep maintenance.'''
from __future__ import annotations
import asyncio
import calendar
import math
from contextlib import suppress
from datetime import date, datetime, time as datetime_time
from typing import TYPE_CHECKING
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding, ensure_business_feature_allowed_ui
from mkcards.ui_flet.views.batches import build_batches_view
from mkcards.ui_flet.views.excel_voucher_import import VoucherExcelImportFlow
from mkcards.ui_flet.wallet_theme import WALLET_BG_ALT, WALLET_NAVY, readable_text_on, wallet_accent_blue, wallet_color_tokens
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController
_STAGE_LABEL_KEYS = {
    '__mkcards_stage:expired_backup_database': 'um_deep_step_backup_title',
    '__mkcards_stage:expired_delete_ids': 'um_deep_delete_selected',
    '__mkcards_stage:expired_log_cleanup': 'expired_maintenance_step_log_cleanup_title',
    '__mkcards_stage:expired_db_rebuild': 'expired_maintenance_step_db_rebuild_title',
    '__mkcards_stage:expired_db_rebuild_wait_ready': 'delete_expired_cards_stage_db_rebuild_wait_ready',
    '__mkcards_stage:expired_rebuild_log': 'expired_maintenance_step_rebuild_log_title',
    '__mkcards_stage:expired_rebuild_log_wait_ready': 'delete_expired_cards_stage_rebuild_log_wait_ready',
    '__mkcards_stage:expired_reboot': 'expired_maintenance_step_reboot_title' }

def build_usermanager_advanced_view(ctrl = None):
    pass
# WARNING: Decompyle incomplete

