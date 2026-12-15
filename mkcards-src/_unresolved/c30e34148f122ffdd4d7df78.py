# Source Generated with Decompyle++
# File: c30e34148f122ffdd4d7df78.pyc (Python 3.12)

'''
شاشة Placeholder.

تُستخدم للصفحات غير المنفذة بعد (Coming soon).

فكرة الشاشة:
- عندما تكون صفحة/ميزة غير جاهزة بعد، نعرض عنواناً + صندوق رسالة بسيط.
- هذا يحافظ على تجربة استخدام متناسقة بدل ترك الصفحة فارغة أو تعطيل التنقل.
'''
from __future__ import annotations
from typing import TYPE_CHECKING
import flet as ft
from mkcards.ui_flet.wallet_theme import wallet_color_tokens, wallet_empty_state
if TYPE_CHECKING:
    from mkcards.ui_flet.controller import AppController

def build_placeholder(ctrl = None, *, title):
    '''بناء صفحة بسيطة بعنوان ورسالة (قريباً).

    شرح سريع لعناصر Flet المستخدمة هنا:
    - `Column`: ترتيب العناصر عمودياً (من أعلى لأسفل).
    - `Text`: لعرض العنوان والنص.
    - `Container`: غلاف بصري يعطي `padding` + لون خلفية + حواف دائرية.
    - `expand=True`: يجعل العمود يتمدد ليملأ المساحة المتاحة داخل الصفحة.
    - `spacing`: المسافة بين عناصر العمود.
    '''
    dark = str(getattr(ctrl.state, 'theme', 'light')) == 'dark'
    compact = bool(ctrl.is_compact_view(920))
    tokens = wallet_color_tokens(is_dark = dark)
    return ft.Container(expand = True, padding = 12 if compact else 20, alignment = ft.Alignment.CENTER, content = ft.Column(controls = [
        ft.Text(title, size = 19 if compact else 22, weight = ft.FontWeight.W_800, color = tokens.text_primary, text_align = ft.TextAlign.CENTER),
        wallet_empty_state(title = ctrl.t('coming_soon'), is_dark = dark, icon = ft.Icons.AUTO_AWESOME_OUTLINED, compact = compact)], spacing = 16, tight = True, horizontal_alignment = ft.CrossAxisAlignment.CENTER))

