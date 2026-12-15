# Source Generated with Decompyle++
# File: config.pyc (Python 3.12)

'''
إعدادات التطبيق العامة.

يوفر `AppConfig` مسارات التخزين العامة وإعدادات التشغيل الأساسية.
- `data_dir`: مجلد بيانات التطبيق (حسب النظام).
- `db_path`: مسار قاعدة بيانات SQLite.
- `output_dir`: مجلد إخراج ملفات PDF.
يمكن التحكم بالإعدادات عبر متغيرات البيئة:
`MKCARDS_DATA_DIR`, `MKCARDS_DB_PATH`, `MKCARDS_OUTPUT_DIR`,
`MKCARDS_ADMIN_PANEL_ENABLED`, `MKCARDS_CUSTOMER_AUTH_V2_ENABLED`.
'''
from __future__ import annotations
import os
from dataclasses import dataclass
from pathlib import Path

def _android_files_dir():
    '''إرجاع مجلد files الخاص بالتطبيق على Android إن أمكن اكتشافه.'''
    env_candidates = [
        os.environ.get('MKCARDS_ANDROID_FILES_DIR'),
        os.environ.get('ANDROID_PRIVATE'),
        os.environ.get('HOME')]
    for raw in env_candidates:
        if not raw:
            continue
        candidate = Path(raw).expanduser()
        posix = candidate.as_posix()
        if not candidate.is_absolute() or posix.startswith('/data/'):
            continue
        if candidate.name == 'files':
            
            return env_candidates, candidate
        if not env_candidates.name == 'cache':
            continue
        
        return None, candidate.parent / 'files'
    for None in module_path.parents:
        if not parent.name == 'files':
            continue
        if not parent.as_posix().startswith('/data/'):
            continue
        
        return Path(__file__).resolve(), parent


def _default_data_dir():
    '''إرجاع مسار افتراضي لبيانات التطبيق حسب نظام التشغيل.'''
    android_files = _android_files_dir()
# WARNING: Decompyle incomplete


def _to_bool(value = None):
    if not value:
        value
    normalized = str('').strip().lower()
    return normalized in frozenset({'1', 'y', 'on', 'yes', 'true'})

AppConfig = <NODE:12>()
