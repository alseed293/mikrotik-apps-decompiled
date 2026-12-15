# Source Generated with Decompyle++
# File: 2235e77043acb88d1464f767.pyc (Python 3.12)

from __future__ import annotations
import asyncio
from contextlib import suppress
from datetime import datetime
from pathlib import Path
import re
from typing import TYPE_CHECKING, Callable
import flet as ft
from mkcards.ui_flet.wallet_theme import CONTROL_HEIGHT_COMPACT, ICON_SIZE_SM, WALLET_NAVY, wallet_color_tokens
from constants import _ICON_BTN_SIZE, _ICON_SIZE
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

class _ElapsedTimer:
    '''Elapsed clock that can exclude pauses such as RouterOS connection time.'''
    
    def __init__(self = None, clock = None, *, started_at, paused):
        self._clock = clock
    # WARNING: Decompyle incomplete

    
    def pause(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def resume(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def elapsed(self = None):
        pass
    # WARNING: Decompyle incomplete



class _ComponentBase:
    '''مكوّن واجهة يحمل الأشياء المشتركة بين الأقسام.

    - `ctrl`: وسيط الواجهة (قراءة الحالة + تنفيذ الأوامر + rebuild/update).
    - `accent`: لون أساسي نستخدمه للأزرار/العناوين داخل هذا القسم.
    '''
    
    def __init__(self = None, ctrl = None, *, accent):
        self.ctrl = ctrl
        self.accent = accent

    is_rtl = (lambda self = None: bool(self.ctrl.page.rtl))()
    
    def _primary_text_color(self = None):
        if self.ctrl.state.theme == 'dark':
            return ft.Colors.WHITE

    
    def _muted_text_color(self = None):
        if self.ctrl.state.theme == 'dark':
            return ft.Colors.with_opacity(0.78, ft.Colors.WHITE)
        return None.Colors.with_opacity(0.7, WALLET_NAVY)

    _format_elapsed_seconds = (lambda seconds = None: try:
total_seconds = max(0, int(float(seconds)))(hours, remainder) = divmod(total_seconds, 3600)(minutes, secs) = divmod(remainder, 60)f'''{hours}:{minutes:02d}:{secs:02d}'''except (TypeError, ValueError):
total_seconds = 0continue)()
    
    def _elapsed_label(self = None, seconds = None):
        return self.ctrl.t('sync_elapsed').format(time = self._format_elapsed_seconds(seconds))

    _compat_border_all = (lambda width = None, color = None: side = ft.BorderSide(width, color)ft.Border(left = side, top = side, right = side, bottom = side))()
    
    def _force_light_mode_text_black(self = None, root = None):
        pass
    # WARNING: Decompyle incomplete

    
    def square_icon_btn(self = None, icon = None, *, tooltip, on_click):
        '''زر أيقوني مربع بنفس ستايل الصفحة.'''
        return ft.Container(width = CONTROL_HEIGHT_COMPACT, height = CONTROL_HEIGHT_COMPACT, alignment = ft.Alignment.CENTER, border = ft.Border.all(1, ft.Colors.with_opacity(0.24, self.accent)), border_radius = 8, bgcolor = ft.Colors.with_opacity(0.08, self.accent), ink = True, tooltip = tooltip, on_click = on_click, content = ft.Icon(icon, size = ICON_SIZE_SM, color = self.accent))

    
    def hint_icon(self = None, icon = None, *, tooltip):
        '''أيقونة إيحاء بسيطة تعرض Tooltip عند المرور بالفأرة.'''
        pass
    # WARNING: Decompyle incomplete

    
    def linked_plan_design_name(self = None, plan_id = None):
        '''إرجاع اسم قالب الطباعة المرتبط بالباقة إذا كان الربط صالحاً.'''
        if not isinstance(plan_id, int):
            return None
        
        try:
            linked_name = self.ctrl.get_plan_card_design_name(plan_id)
            if not linked_name:
                linked_name
            name = str('').strip()
            if not name:
                return None
            
            try:
                if isinstance(self.ctrl.get_card_design(name, plan_id = plan_id), dict):
                    return name
                return None
                except Exception:
                    linked_name = None
                    continue
            except Exception:
                return None



    
    def missing_plan_template_message(self = None, *, plan_id, plan_name):
        '''رسالة منع موحدة عند غياب ربط الباقة بقالب طباعة.'''
        if not plan_name:
            plan_name
        resolved_name = str('').strip()
    # WARNING: Decompyle incomplete

    
    def build_modal_dialog(self = None, *, title, icon, body, actions, width, subtitle, modal, show_close, on_close, on_dismiss):
        '''إنشاء AlertDialog بتصميم موحد (Header + Body + Actions).'''
        pass
    # WARNING: Decompyle incomplete

    
    def _show_modal_dialog_smooth(self = None, dialog = None):
        '''عرض الحوار بحجم ثابت مع دخول خفيف يخفي إعادة تخطيط أول frame.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def _wait_for_modal_dialog_dismissal(self = None, *, close_requested, dismissed, timeout_s):
        '''انتظار اكتمال إغلاق الحوار قبل السماح بفتح الحوار التالي.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def prompt_save_target(self = None, *, default_filename, initial_dir):
        '''طلب مسار الحفظ واسم الملف مع تحديث حقل المسار داخل نفس الواجهة.'''
        pass
    # WARNING: Decompyle incomplete

    _sanitize_filename_part = (lambda value = None, *, fallback: if not value:
valueraw = str('').strip()if not raw:
fallbacksafe = None.sub('[\\\\/:*?"<>|]+', '_', raw)safe = re.sub('\\s+', '_', safe)safe = safe.strip('._- ')if not safe:
safefallback)()
    
    def default_pdf_filename(self = None, *, plan_name):
        '''اسم ملف افتراضي: تاريخ+وقت اليوم + اسم الباقة (قابل للتعديل).'''
        date_part = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        plan_part = self._sanitize_filename_part(plan_name, fallback = 'plan')
        return f'''{date_part}_{plan_part}.pdf'''


