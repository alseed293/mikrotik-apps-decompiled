# Source Generated with Decompyle++
# File: b4f1b6e22a7294b800bcdaf1.pyc (Python 3.12)

__doc__ = '\nRenderer يعتمد على ReportLab لإنتاج PDF لبطاقات vouchers.\n\nالفكرة: تقسيم صفحة A4 إلى شبكة (cols x rows)، ورسم بطاقة لكل voucher مع QR.\n\nملاحظات مهمة لفهم "تكوين الواجهة" هنا (واجهة الطباعة PDF):\n- ReportLab يستخدم نظام إحداثيات أصلُه أسفل-يسار الصفحة (0,0).\n- في إعدادات عناصر الكرت (`CardTextElement/CardQrElement/CardImageElement`) نخزن الإحداثيات بالميليمتر\n  من أعلى/يسار الكرت لتسهيل ضبط التصميم من الواجهة.\n- أثناء الرسم نحول mm -> نقاط (points) عبر الثابت `mm` ثم نقلب محور Y داخل الكرت:\n  `y + h - y_mm*mm` لأن (y) في ReportLab تبدأ من الأسفل.\n\nكيف ترتبط "واجهة الطباعة" مع واجهة Flet؟\n- شاشة `Card Designs` في Flet تقوم بتعديل قالب التصميم كـ dict (بالميليمتر) ثم تحفظه في settings.\n- `AppController.apply_selected_card_design()` يستدعي `ReportlabCardRenderer.apply_design()` لتحويل الـ dict\n  إلى `CardDesign` جاهز للرسم.\n- عند توليد PDF فعلياً، تستخدم طبقة التطبيق usecase `RenderBatchPdf` هذا الـ renderer لرسم البطاقات.\n'
from __future__ import annotations
import copy
import base64
import io
import re
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any
import qrcode
from PIL import Image, ImageOps
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from mkcards.core.runtime import resolve_assets_dir
from mkcards.domain.entities import Batch, Plan, Router, Voucher
from mkcards.infra.mikrotik.hotspot_login import build_hotspot_login_url, normalize_hotspot_login_url
from mkcards.infra.rendering.card_image_processing import MAX_CARD_IMAGE_FULL_DECODE_PIXELS, MAX_CARD_IMAGE_SOURCE_PIXELS, CardImageProcessingError
from mkcards.infra.rendering.pdf_output_preferences import DEFAULT_PDF_IMAGE_DPI, PDF_IMAGE_DPI_OPTIONS
from mkcards.ports.renderer import Renderer
# WARNING: Decompyle incomplete
