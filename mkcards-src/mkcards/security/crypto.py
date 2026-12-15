# Source Generated with Decompyle++
# File: crypto.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import json
from pathlib import Path
from typing import Any
from mkcards.security.crypto import is_sealed_value, open_sealed_text, seal_text

class SecretStore:
    '''Local encrypted secret storage backed by per-item sealed files.'''
    
    def __init__(self = None, storage_dir = None):
        self._root = Path(storage_dir).expanduser().resolve() / '.secure_store'
        self._root.mkdir(parents = True, exist_ok = True)

    
    def _normalize_name(self = None, name = None):
        if not name:
            name
        normalized = str('').strip().lower()
        if not normalized:
            raise ValueError('secret_name_required')
        return normalized

    
    def _path_for(self = None, name = None):
        normalized = self._normalize_name(name)
        digest = hashlib.sha256(normalized.encode('utf-8')).hexdigest().lower()
        return self._root / f'''{digest}.secret'''

    
    def set_text(self = None, name = None, value = None):
        path = self._path_for(name)
        normalized = self._normalize_name(name)
        if not value:
            value
        text = str('')
        if not text:
            self.delete(name)
            return None
        sealed = seal_text(text, storage_dir = self._root, purpose = f'''secret-store::{normalized}''', aad = normalized)
        temp_path = path.with_suffix(path.suffix + '.tmp')
        temp_path.write_text(sealed, encoding = 'utf-8')
        temp_path.replace(path)

    
    def get_text(self = None, name = None, default = None, *, require_sealed):
        path = self._path_for(name)
        if not path.is_file():
            return default
        normalized = None._normalize_name(name)
        
        try:
            sealed = path.read_text(encoding = 'utf-8').strip()
            if not (sealed or require_sealed) and is_sealed_value(sealed):
                return default
            return None(sealed, storage_dir = self._root, purpose = f'''secret-store::{normalized}''', aad = normalized)
        except Exception:
            return 


    
    def set_json(self = None, name = None, payload = None):
        self.set_text(name, json.dumps(payload, ensure_ascii = False, separators = (',', ':'), sort_keys = True))

    
    def get_json(self = None, name = None, *, require_sealed):
        raw = self.get_text(name, require_sealed = require_sealed)
        if not raw:
            return { }
        
        try:
            payload = json.loads(raw)
            if isinstance(payload, dict):
                return payload
            return None
        except Exception:
            return 


    
    def delete(self = None, name = None):
        path = self._path_for(name)
        
        try:
            path.unlink()
            return None
        except FileNotFoundError:
            return None



