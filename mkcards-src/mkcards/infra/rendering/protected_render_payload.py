# Source Generated with Decompyle++
# File: protected_render_payload.pyc (Python 3.12)

'''
طبقة توليد الملفات (Infrastructure - Rendering).

حاليا تحتوي على Renderer يعتمد على ReportLab لإخراج PDF لبطاقات الـ vouchers.
'''
from mkcards.infra.rendering.protected_layout import AutoFitLayoutResult, calculate_a4_autofit
from mkcards.infra.rendering.protected_render_payload import build_protected_render_payload, render_batch_pdf_from_payload
__all__ = [
    'AutoFitLayoutResult',
    'ReportlabCardRenderer',
    'build_protected_render_payload',
    'calculate_a4_autofit',
    'render_batch_pdf_from_payload']

def __getattr__(name = None):
    if name == 'ReportlabCardRenderer':
        ReportlabCardRenderer = ReportlabCardRenderer
        import mkcards.infra.rendering.reportlab_renderer
        return ReportlabCardRenderer
    raise None(f'''module {__name__!r} has no attribute {name!r}''')

