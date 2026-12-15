# Source Generated with Decompyle++
# File: renderer.pyc (Python 3.12)

'''
طبقة المنافذ (Ports / Interfaces).

تعريف واجهات (Protocols) للطبقات الخارجية، حتى يبقى الدومين وحالات الاستخدام مستقلة عن التفاصيل:
- Repositories للتخزين
- Renderer للتصدير
- Printer للطباعة
- VoucherBackend للتفعيل على ميكروتك
'''
from mkcards.ports.printer import Printer
from mkcards.ports.renderer import Renderer
from mkcards.ports.repositories import BatchRepository, PlanRepository, RouterRepository, VoucherRepository
from mkcards.ports.voucher_backend import VoucherBackend
__all__ = [
    'RouterRepository',
    'PlanRepository',
    'BatchRepository',
    'VoucherRepository',
    'VoucherBackend',
    'Renderer',
    'Printer']
