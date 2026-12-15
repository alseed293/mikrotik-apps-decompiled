# Source Generated with Decompyle++
# File: hotspot_actives.pyc (Python 3.12)

'''
صفحة: الاكتف والهوستس (Hotspot actives & hosts).

المطلوب حسب طلب المستخدم:
- تبويبَين: (المستخدمين النشطين) و (الهوستس)
- جدول منسق لكل تبويب مع عملية تحميل تلقائية عند الفتح
- عرض بيانات (المستخدم/العنوان/الماك/إلى العنوان) كما هي بدون إخفاء
- إحصائية عدد العناصر أسفل كل جدول
'''
from __future__ import annotations
import asyncio
import math
import re
from contextlib import suppress
from datetime import datetime, timedelta
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.infra.mikrotik.routeros_api import RouterOsApiSession
from mkcards.trust.action_guard import router_operation_state
from mkcards.ui_flet.business_feature_controls import business_feature_button_binding
from mkcards.ui_flet.page_update_batch import update_controls_batched
from mkcards.ui_flet.reference_data import get_ui_routers
from mkcards.ui_flet.wallet_theme import readable_text_on, wallet_color_tokens, wallet_soft_shadow
if TYPE_CHECKING:
    from mkcards.domain.entities import Router
    from mkcards.ui_flet.controller import AppController
_DURATION_TOKEN_RE = re.compile('(\\d+)([wdhms])', re.IGNORECASE)
_DURATION_HMS_RE = re.compile('^(?:(\\d+)w)?(?:(\\d+)d)?(\\d{1,2}:\\d{2}:\\d{2})$', re.IGNORECASE)

def _as_int(value = None):
    pass
# WARNING: Decompyle incomplete


def _parse_duration_seconds(value = None):
    '''محاولة تفسير صيغة مدة RouterOS إلى ثوانٍ.

    أمثلة شائعة:
    - 1w2d3h4m5s
    - 1d02:03:04
    - 02:03:04
    '''
    if not value:
        value
    raw = str('').strip().replace(' ', '')
    if not raw:
        return None
    match = _DURATION_HMS_RE.match(raw)
# WARNING: Decompyle incomplete


def _fmt_bps(bps = None):
    pass
# WARNING: Decompyle incomplete


def _fmt_rate_from_bytes(bytes_value = None, seconds = None):
    pass
# WARNING: Decompyle incomplete


def _derive_rate(row = None, *, seconds, bytes_key, rate_keys):
    pass
# WARNING: Decompyle incomplete


def _fetch_hotspot_actives(router = None):
    session = RouterOsApiSession(router = router)
    rows = session.resource('/ip/hotspot/active').get()
    None(None, None)
# WARNING: Decompyle incomplete


def _fetch_hotspot_hosts(router = None):
    session = RouterOsApiSession(router = router)
    rows = session.resource('/ip/hotspot/host').get()
    None(None, None)
# WARNING: Decompyle incomplete


def _build_table(*, ctrl, columns, table_width, header_bg, header_fg):
    pass
# WARNING: Decompyle incomplete


def build_hotspot_actives_view(ctrl = None):
    '''يبني صفحة (المستخدمين النشطين + الهوستس) مع جلب من الراوتر.'''
    pass
# WARNING: Decompyle incomplete

