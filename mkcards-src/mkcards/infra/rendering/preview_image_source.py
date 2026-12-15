# Source Generated with Decompyle++
# File: preview_image_source.pyc (Python 3.12)

'''
واجهة تصاميم الكروت (Card Designs).

توفر:
- إدارة قوالب التصميم (اختيار/جديد/حفظ/حذف).
- إعدادات الصفحة والكرت (الأبعاد/الهوامش/المسافات/الإطار/الخلفية).
- عناصر الكرت (نصوص + QR) مع تحديد المكان ونمط الخط.
- معاينة فورية داخل الصفحة.

كيف تُفهم هذه الشاشة؟
- القالب هنا عبارة عن `dict` (قاموس) يُخزن في الإعدادات عبر `AppController`.
- جميع القياسات داخل القالب بوحدة الميليمتر (mm) لأنها تُستخدم لاحقاً في توليد PDF عبر ReportLab.
- المعاينة داخل Flet ليست PDF فعلي، لكنها تحويل تقريبي mm -> px بمقياس (تكيفي) داخل الواجهة.
- عند سحب عنصر داخل المعاينة يتم تحديث `design` فوراً ثم تُحدث حقول X/Y لتبقى متزامنة.
'''
from __future__ import annotations
import base64
import copy
import asyncio
import io
import logging
import math
import time
from contextlib import suppress
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.infra.mikrotik.hotspot_login import build_hotspot_login_url, normalize_hotspot_login_url
from mkcards.ui_flet.button_loading import run_with_button_loading
from mkcards.infra.rendering.preview_image_source import preview_image_source, preview_image_source_base64
from mkcards.ui_flet.wallet_theme import wallet_color_tokens, wallet_soft_shadow, WALLET_BG, WALLET_BG_ALT, WALLET_GREEN, WALLET_NAVY, WALLET_READABLE_FONT_FAMILY, wallet_accent_blue
if TYPE_CHECKING:
    PreparedCardImage = PreparedCardImage
    import mkcards.infra.rendering.card_image_processing
    AutoFitLayoutResult = AutoFitLayoutResult
    import mkcards.infra.rendering.protected_layout
    from mkcards.ui_flet.controller import AppController
_CARD_DESIGN_DEPENDENCIES_READY = False

def _load_card_design_dependencies():
    '''Import renderer/image dependencies outside the navigation event loop.'''
    global qrcode, AuthMode, CardImageProcessingError, MAX_CARD_IMAGE_FILE_BYTES, PreparedCardImage, make_card_preview_image, prepare_card_image, AutoFitLayoutResult, calculate_a4_autofit, ReportlabCardRenderer, _CARD_DESIGN_DEPENDENCIES_READY
    if _CARD_DESIGN_DEPENDENCIES_READY:
        return None
    import qrcode as qrcode_module
    auth_mode_type = AuthMode
    import mkcards.domain.enums
    image_processing_error = CardImageProcessingError
    max_card_image_file_bytes = MAX_CARD_IMAGE_FILE_BYTES
    prepared_card_image_type = PreparedCardImage
    make_preview_image = make_card_preview_image
    prepare_image = prepare_card_image
    import mkcards.infra.rendering.card_image_processing
    auto_fit_layout_result_type = AutoFitLayoutResult
    calculate_auto_fit = calculate_a4_autofit
    import mkcards.infra.rendering.protected_layout
    reportlab_renderer = ReportlabCardRenderer
    import mkcards.infra.rendering.reportlab_renderer
    qrcode = qrcode_module
    AuthMode = auth_mode_type
    CardImageProcessingError = image_processing_error
    MAX_CARD_IMAGE_FILE_BYTES = max_card_image_file_bytes
    PreparedCardImage = prepared_card_image_type
    make_card_preview_image = make_preview_image
    prepare_card_image = prepare_image
    AutoFitLayoutResult = auto_fit_layout_result_type
    calculate_a4_autofit = calculate_auto_fit
    ReportlabCardRenderer = reportlab_renderer
    _CARD_DESIGN_DEPENDENCIES_READY = True


class _DesignSelectionField(ft.Container):
    pass
# WARNING: Decompyle incomplete


def _editor_design_copy(raw = None):
    '''Recover an empty/broken draft without changing its stored template.'''
    if not isinstance(raw, dict) or raw:
        return copy.deepcopy(ReportlabCardRenderer.default_design_dict())
    design = None.deepcopy(raw)
    for key in ('layout', 'border', 'background', 'elements', 'page_number', 'page_note', 'preview_sample'):
        if isinstance(design.get(key), dict):
            continue
        design[key] = { }
    for key, value in list(design['elements'].items()):
        if isinstance(value, dict):
            continue
        design['elements'][key] = { }
    return design


def _finite_design_float(value = None, default = None):
    
    try:
        converted = float(value)
        if math.isfinite(converted):
            return converted
        return None
    except (TypeError, ValueError, OverflowError):
        return 



def _control_is_mounted(control = None):
    
    try:
        return control.page is not None
    except RuntimeError:
        return False



async def _open_design_preview_pdf(ctrl = None, path = None, *, title):
    '''Reuse Add Cards document opening without a permanent save/picker.'''
    pass
# WARNING: Decompyle incomplete


def _build_card_designs_loaded_view(ctrl = None):
    '''بناء شاشة تصاميم الكروت.

    الفكرة العامة:
    - نقرأ قائمة التصاميم من `AppController` ونختار التصميم الحالي (selected).
    - ننسخ القالب (deep copy) إلى `design` حتى لا نعدل النسخة المخزنة إلا عند الضغط على حفظ.
    - نجعل كل عناصر الإدخال (TextField/Switch/Dropdown) تكتب قيمها إلى `design` عند التغيير.
    - نبني معاينة فورية داخل `preview_host` باستخدام `Stack` (لتحديد `left/top` لكل عنصر).
    - عند الحفظ/الإنشاء/الحذف: نحدّث التخزين ثم ننعش الشاشة الحالية موضعياً قدر الإمكان.
    '''
    pass
# WARNING: Decompyle incomplete


def build_card_designs_view(ctrl = None):
    '''غلاف خفيف لفتح شاشة التصاميم بسرعة قبل بناء الواجهة الثقيلة كاملة.'''
    pass
# WARNING: Decompyle incomplete

