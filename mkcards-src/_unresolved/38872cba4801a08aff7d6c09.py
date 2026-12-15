# Source Generated with Decompyle++
# File: 38872cba4801a08aff7d6c09.pyc (Python 3.12)

'''
طباعة PDF عبر نظام التشغيل.

- على Windows: يحاول أكثر من backend للطباعة الصامتة:
  `os.startfile(..., "print")` ثم `SumatraPDF` إن وجد ثم fallback عبر PowerShell.
  هذا ضروري لأن بعض العارضات الافتراضية في ويندوز لا تدعم أوامر `Print/PrintTo` للـ PDF.
- على Linux/macOS: يستخدم أمر `lpr` (مع خيار اختيار طابعة).
'''
from __future__ import annotations
import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from mkcards.ports.printer import Printer
SystemPrinter = <NODE:12>()
