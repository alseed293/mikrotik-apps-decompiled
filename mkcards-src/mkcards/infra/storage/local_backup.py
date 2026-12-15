# Source Generated with Decompyle++
# File: local_backup.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import hmac
import json
import os
import base64
import secrets
import shutil
import sqlite3
import struct
import tempfile
import zipfile
from contextlib import suppress
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Callable, Iterable
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BACKUP_EXTENSION = '.mkbackup'
BACKUP_MAGIC = b'MKCBACK1'
BACKUP_FORMAT_VERSION = 1
LOCAL_BACKUP_RESTORE_COMPAT_VERSION = 3
LOCAL_BACKUP_MIN_RESTORE_COMPAT_VERSION = 1
LOCAL_BACKUP_SCHEMA_VERSIONS: 'dict[str, int]' = {
    'database': 2,
    'settings': 2,
    'card_designs': 2 }
_PORTABLE_SEALED_PREFIX = 'mkbkse1:'
_PORTABLE_DB_FIELDS: 'tuple[tuple[str, str, str, str], ...]' = (('routers', 'password', 'db/router/password', 'routers.password'), ('routers', 'radius_secret', 'db/router/radius-secret', 'routers.radius_secret'))
_HEADER_STRUCT = struct.Struct('>I')
_MAC_SIZE = 32
_COPY_BUFFER_SIZE = 65536
_GCM_NONCE_SIZE = 12
_GCM_TAG_SIZE = 16
_PBKDF2_ITERATIONS = 600000
_MANIFEST_ARCHIVE_NAME = 'manifest.json'
_SUPPORTED_ZIP_COMPRESSION = frozenset({
    zipfile.ZIP_STORED,
    zipfile.ZIP_DEFLATED})
_ArchiveLimits = <NODE:12>()
_ARCHIVE_LIMITS = _ArchiveLimits()

class LocalBackupError(RuntimeError):
    '''خطأ عام في إنشاء أو استرجاع النسخة الاحتياطية المحلية.'''
    pass


class InvalidBackupPassword(LocalBackupError):
    '''كلمة المرور غير صحيحة أو ملف النسخة تعرّض للتلف.'''
    pass


class InvalidBackupFile(LocalBackupError):
    '''ملف النسخة غير صالح أو غير مدعوم.'''
    pass


class IncompatibleBackupRestore(LocalBackupError):
    '''النسخة الاحتياطية مفكوكة بنجاح لكن لا يمكن استرجاعها في هذا الإصدار.'''
    pass

CreatedLocalBackup = <NODE:12>()
RestoredLocalBackup = <NODE:12>()
LocalBackupCompatibility = <NODE:12>()
_BackupSource = <NODE:12>()

def create_encrypted_local_backup(*, data_dir, db_path, settings_path, card_designs_path, output_path, password, app_version, progress):
    if not password:
        password
    password_text = str('')
    if not password_text:
        raise ValueError('password_required')
    output_path = Path(output_path).expanduser()
    output_path.parent.mkdir(parents = True, exist_ok = True)
    created_at = _utc_now_text()
    tmp_raw = tempfile.TemporaryDirectory(prefix = 'mkcards-local-backup-')
    tmp_dir = Path(tmp_raw)
    payload_root = tmp_dir / 'payload'
    data_root = payload_root / 'data'
    data_root.mkdir(parents = True, exist_ok = True)
    db_snapshot = data_root / 'mkcards.db'
    _emit_backup_progress(progress, 'snapshot')
    _snapshot_sqlite_database(db_path, db_snapshot)
    _make_database_snapshot_portable(db_snapshot = db_snapshot, source_data_dir = data_dir)
    _emit_backup_progress(progress, 'collect')
    sources = _discover_backup_sources(data_dir = data_dir, settings_path = settings_path, card_designs_path = card_designs_path, db_snapshot = db_snapshot)
    archived_sources = []
    for source in sources:
        archived_file = payload_root / source.archive_name
        archived_file.parent.mkdir(parents = True, exist_ok = True)
        if source.source_path.resolve() != archived_file.resolve():
            shutil.copy2(source.source_path, archived_file)
        archived_sources.append(replace(source, source_path = archived_file))
    manifest = _build_manifest(sources = archived_sources, created_at = created_at, app_version = app_version)
    manifest_path = payload_root / 'manifest.json'
    manifest_path.write_text(json.dumps(manifest, ensure_ascii = False, indent = 2, sort_keys = True), encoding = 'utf-8')
    zip_path = tmp_dir / 'payload.zip'
    _emit_backup_progress(progress, 'compress')
    _build_payload_zip(payload_root = payload_root, zip_path = zip_path)
    _emit_backup_progress(progress, 'encrypt')
    _encrypt_file_to_backup(zip_path = zip_path, output_path = output_path, password = password_text, created_at = created_at)
    None(None, None)
# WARNING: Decompyle incomplete


def restore_encrypted_local_backup(*, backup_path, password, data_dir, db_path, settings_path, card_designs_path):
    if not password:
        password
    password_text = str('')
    if not password_text:
        raise ValueError('password_required')
    backup_path = Path(backup_path).expanduser()
    if not backup_path.exists() or backup_path.is_file():
        raise FileNotFoundError(str(backup_path))
    tmp_raw = tempfile.TemporaryDirectory(prefix = 'mkcards-local-restore-')
    tmp_dir = Path(tmp_raw)
    (extracted_root, manifest) = _decrypt_and_extract_backup(backup_path = backup_path, password = password_text, temp_dir = tmp_dir)
    compatibility = describe_local_backup_compatibility(manifest)
    if compatibility.status == 'unsupported':
        raise IncompatibleBackupRestore(compatibility.reason_key)
    _apply_manifest_restore(extracted_root = extracted_root, manifest = manifest, data_dir = data_dir, db_path = db_path, settings_path = settings_path, card_designs_path = card_designs_path, temp_dir = tmp_dir)
    None(None, None)
# WARNING: Decompyle incomplete


def inspect_local_backup(*, backup_path, password):
    '''فك manifest والتحقق منه دون تطبيق الاسترجاع.'''
    if not password:
        password
    password_text = str('')
    if not password_text:
        raise ValueError('password_required')
    backup_path = Path(backup_path).expanduser()
    if not backup_path.exists() or backup_path.is_file():
        raise FileNotFoundError(str(backup_path))
    tmp_raw = tempfile.TemporaryDirectory(prefix = 'mkcards-local-inspect-')
    tmp_dir = Path(tmp_raw)
    (_extracted_root, manifest) = _decrypt_and_extract_backup(backup_path = backup_path, password = password_text, temp_dir = tmp_dir)
    None(None, None)
    return 
    with None:
        if not None, manifest:
            pass


def describe_local_backup_compatibility(manifest = None):
    if not manifest.get('format_version'):
        manifest.get('format_version')
    format_version = int(0)
    if not manifest.get('app_version'):
        manifest.get('app_version')
    if not str('').strip():
        str('').strip()
    app_version = None
    if not manifest.get('created_at'):
        manifest.get('created_at')
    if not str('').strip():
        str('').strip()
    created_at = None
    compatibility_raw = manifest.get('compatibility')
    compatibility = compatibility_raw if isinstance(compatibility_raw, dict) else { }
    restore_compat_version = _coerce_int(compatibility.get('restore_version'), default = LOCAL_BACKUP_MIN_RESTORE_COMPAT_VERSION)
    min_reader_version = _coerce_int(compatibility.get('min_reader_version'), default = LOCAL_BACKUP_MIN_RESTORE_COMPAT_VERSION)
    if format_version != BACKUP_FORMAT_VERSION:
        return LocalBackupCompatibility(status = 'unsupported', reason_key = 'settings_local_backup_compat_unsupported_format', requires_migration = False, app_version = app_version, created_at = created_at, format_version = format_version, restore_compat_version = restore_compat_version, min_reader_version = min_reader_version)
    if None > LOCAL_BACKUP_RESTORE_COMPAT_VERSION:
        return LocalBackupCompatibility(status = 'unsupported', reason_key = 'settings_local_backup_compat_unsupported_newer', requires_migration = False, app_version = app_version, created_at = created_at, format_version = format_version, restore_compat_version = restore_compat_version, min_reader_version = min_reader_version)
    if None < max(1, LOCAL_BACKUP_MIN_RESTORE_COMPAT_VERSION, min_reader_version):
        return LocalBackupCompatibility(status = 'unsupported', reason_key = 'settings_local_backup_compat_unsupported_old', requires_migration = False, app_version = app_version, created_at = created_at, format_version = format_version, restore_compat_version = restore_compat_version, min_reader_version = min_reader_version)
    if None < LOCAL_BACKUP_RESTORE_COMPAT_VERSION:
        return LocalBackupCompatibility(status = 'needs_migration', reason_key = 'settings_local_backup_compat_needs_migration', requires_migration = True, app_version = app_version, created_at = created_at, format_version = format_version, restore_compat_version = restore_compat_version, min_reader_version = min_reader_version)
    return None(status = 'compatible', reason_key = 'settings_local_backup_compat_compatible', requires_migration = False, app_version = app_version, created_at = created_at, format_version = format_version, restore_compat_version = restore_compat_version, min_reader_version = min_reader_version)


def _emit_backup_progress(progress = None, stage = None):
    pass
# WARNING: Decompyle incomplete


def _coerce_int(value = None, *, default):
    
    try:
        parsed = int(str(value).strip())
        return parsed
    except Exception:
        return 



def _discover_backup_sources(*, data_dir, settings_path, card_designs_path, db_snapshot):
    sources = [
        _BackupSource(kind = 'database', source_path = db_snapshot, archive_name = 'data/mkcards.db', relative_path = 'mkcards.db')]
    if settings_path.exists() and settings_path.is_file():
        sources.append(_BackupSource(kind = 'settings', source_path = settings_path, archive_name = 'data/settings.json', relative_path = 'settings.json'))
    if card_designs_path.exists() and card_designs_path.is_file():
        sources.append(_BackupSource(kind = 'card_designs', source_path = card_designs_path, archive_name = 'data/card_designs.json', relative_path = 'card_designs.json'))
    entries = os.scandir(data_dir)
    for entry in sorted(entries, key = (lambda item: item.name.lower())):
        if not entry.is_file():
            continue
        if not entry.name.startswith('profile_photo.'):
            continue
        sources.append(_BackupSource(kind = 'profile_photo', source_path = Path(entry.path), archive_name = f'''data/profile/{entry.name}''', relative_path = entry.name))
    None(None, None)
    return sources
    with None:
        if not None:
            pass
    return sources


def _build_manifest(*, sources, created_at, app_version):
    files = []
    for source in sources:
        size = int(source.source_path.stat().st_size) if source.source_path.exists() else 0
        files.append({
            'kind': source.kind,
            'archive_name': source.archive_name,
            'relative_path': source.relative_path,
            'size': size,
            'sha256': _sha256_file(source.source_path) })
    if not app_version:
        app_version
    return {
        'format_version': BACKUP_FORMAT_VERSION,
        'app_version': str('').strip(),
        'created_at': created_at,
        'compatibility': {
            'restore_version': LOCAL_BACKUP_RESTORE_COMPAT_VERSION,
            'min_reader_version': LOCAL_BACKUP_RESTORE_COMPAT_VERSION,
            'schemas': dict(LOCAL_BACKUP_SCHEMA_VERSIONS) },
        'files': files }


def _snapshot_sqlite_database(source_db = None, target_db = None):
    target_db.parent.mkdir(parents = True, exist_ok = True)
    if target_db.exists():
        target_db.unlink()
    if not source_db.exists() or source_db.is_file():
        conn = sqlite3.connect(str(target_db))
        conn.close()
        return None
    src = sqlite3.connect(str(source_db), timeout = 10)
    dst = sqlite3.connect(str(target_db), timeout = 10)
    
    try:
        src.backup(dst)
        suppress(Exception)
        dst.close()
        None(None, None)
        suppress(Exception)
        src.close()
        None(None, None)
        return None
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        return None
    except:
        suppress(Exception)
        dst.close()
        None(None, None)
    except:
        with None:
            if not None:
                pass

    suppress(Exception)
    src.close()
    None(None, None)
    with None:
        if not None:
            pass


def _make_database_snapshot_portable(*, db_snapshot, source_data_dir):
    if not db_snapshot.exists() or db_snapshot.is_file():
        return None
    (is_sealed_value, open_sealed_text, _seal_text) = _load_crypto_helpers()
    del _seal_text
    conn = sqlite3.connect(str(db_snapshot), timeout = 10)
    
    try:
        changed = False
        for table, column, purpose, aad in _PORTABLE_DB_FIELDS:
            if not _sqlite_table_has_column(conn, table = table, column = column):
                continue
            rows = conn.execute(f'''SELECT rowid, {_quote_sqlite_identifier(column)} FROM {_quote_sqlite_identifier(table)} WHERE {_quote_sqlite_identifier(column)} LIKE ?''', ('mkse1:%',)).fetchall()
            for rowid, stored_value in rows:
                if not stored_value:
                    stored_value
                text_value = str('')
                if not is_sealed_value(text_value):
                    continue
                plaintext = open_sealed_text(text_value, storage_dir = source_data_dir, purpose = purpose, aad = aad)
                
                try:
                    conn.execute(f'''UPDATE {_quote_sqlite_identifier(table)} SET {_quote_sqlite_identifier(column)} = ? WHERE rowid = ?''', (_pack_portable_secret(plaintext), rowid))
                    changed = True
                    continue
                    continue
                    if changed:
                        conn.commit()
                    conn.close()
                    return None
                    except Exception:
                        exc = None
                        raise LocalBackupError('local_backup_secret_export_failed'), exc
                        exc = None
                        del exc
                    
                    try:
                        pass
                    except:
                        conn.close()





def _prepare_restored_database_for_target(*, db_snapshot, target_data_dir):
    if not db_snapshot.exists() or db_snapshot.is_file():
        return None
    (_is_sealed_value, _open_sealed_text, seal_text) = _load_crypto_helpers()
    del _is_sealed_value
    del _open_sealed_text
    conn = sqlite3.connect(str(db_snapshot), timeout = 10)
    
    try:
        changed = False
        for table, column, purpose, aad in _PORTABLE_DB_FIELDS:
            if not _sqlite_table_has_column(conn, table = table, column = column):
                continue
            rows = conn.execute(f'''SELECT rowid, {_quote_sqlite_identifier(column)} FROM {_quote_sqlite_identifier(table)} WHERE {_quote_sqlite_identifier(column)} LIKE ?''', (_PORTABLE_SEALED_PREFIX + '%',)).fetchall()
            for rowid, stored_value in rows:
                if not stored_value:
                    stored_value
                plaintext = _unpack_portable_secret(str(''))
                sealed = seal_text(plaintext, storage_dir = target_data_dir, purpose = purpose, aad = aad)
                conn.execute(f'''UPDATE {_quote_sqlite_identifier(table)} SET {_quote_sqlite_identifier(column)} = ? WHERE rowid = ?''', (sealed, rowid))
                changed = True
        if changed:
            conn.commit()
        conn.close()
        return None
    except:
        conn.close()



def _load_crypto_helpers():
    is_sealed_value = is_sealed_value
    open_sealed_text = open_sealed_text
    seal_text = seal_text
    import mkcards.security.crypto
    return (is_sealed_value, open_sealed_text, seal_text)


def _pack_portable_secret(value = None):
    if not value:
        value
    raw = str('').encode('utf-8')
    encoded = base64.urlsafe_b64encode(raw).decode('ascii').rstrip('=')
    return _PORTABLE_SEALED_PREFIX + encoded


def _unpack_portable_secret(value = None):
    if not value:
        value
    text = str('').strip()
    if not text.startswith(_PORTABLE_SEALED_PREFIX):
        raise InvalidBackupFile('invalid_portable_secret')
    payload = text[len(_PORTABLE_SEALED_PREFIX):]
    
    try:
        padding = '=' * ((4 - len(payload) % 4) % 4)
        return base64.urlsafe_b64decode(payload + padding).decode('utf-8')
    except Exception:
        exc = None
        raise InvalidBackupFile('invalid_portable_secret'), exc
        exc = None
        del exc



def _sqlite_table_has_column(conn = None, *, table, column):
    pass
# WARNING: Decompyle incomplete


def _quote_sqlite_identifier(value = None):
    return '"' + str(value).replace('"', '""') + '"'


def _build_payload_zip(*, payload_root, zip_path):
    archive = zipfile.ZipFile(zip_path, 'w', compression = zipfile.ZIP_DEFLATED)
    for path in sorted(payload_root.rglob('*')):
        if not path.is_file():
            continue
        archive.write(path, arcname = path.relative_to(payload_root).as_posix())
    None(None, None)
    return None
    with None:
        if not None:
            pass


def _encrypt_file_to_backup(*, zip_path, output_path, password, created_at):
    salt = secrets.token_bytes(16)
    nonce = secrets.token_bytes(_GCM_NONCE_SIZE)
    enc_key = _derive_backup_key(password = password, salt = salt)
    plaintext_size = int(zip_path.stat().st_size)
    header = {
        'format_version': BACKUP_FORMAT_VERSION,
        'created_at': created_at,
        'kdf': {
            'name': 'pbkdf2_sha256',
            'iterations': _PBKDF2_ITERATIONS,
            'salt_hex': salt.hex() },
        'cipher': {
            'name': 'aes-256-gcm',
            'nonce_hex': nonce.hex(),
            'tag_size': _GCM_TAG_SIZE,
            'plaintext_size': plaintext_size } }
    header_bytes = json.dumps(header, sort_keys = True, separators = (',', ':')).encode('utf-8')
    aad = BACKUP_MAGIC + _HEADER_STRUCT.pack(len(header_bytes)) + header_bytes
    src = zip_path.open('rb')
    dst = output_path.open('wb')
    dst.write(BACKUP_MAGIC)
    dst.write(_HEADER_STRUCT.pack(len(header_bytes)))
    dst.write(header_bytes)
    encryptor = Cipher(algorithms.AES(enc_key), modes.GCM(nonce)).encryptor()
    encryptor.authenticate_additional_data(aad)
    chunk = src.read(_COPY_BUFFER_SIZE)
    if not chunk:
        pass
    else:
        dst.write(encryptor.update(chunk))
    encryptor.finalize()
    dst.write(encryptor.tag)
    None(None, None)
    None(None, None)
    return None
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass


def _decrypt_and_extract_backup(*, backup_path, password, temp_dir):
    src = backup_path.open('rb')
    magic = src.read(len(BACKUP_MAGIC))
    if magic != BACKUP_MAGIC:
        raise InvalidBackupFile('invalid_magic')
    raw_header_len = src.read(_HEADER_STRUCT.size)
    if len(raw_header_len) != _HEADER_STRUCT.size:
        raise InvalidBackupFile('missing_header')
    header_len = _HEADER_STRUCT.unpack(raw_header_len)[0]
    if header_len <= 0 or header_len > 65536:
        raise InvalidBackupFile('invalid_header_length')
    header_bytes = src.read(header_len)
    if len(header_bytes) != header_len:
        raise InvalidBackupFile('truncated_header')
    header = json.loads(header_bytes.decode('utf-8'))
    if not { } if not isinstance(header.get('kdf'), dict) or header.get('kdf') else { }.get('salt_hex'):
        { } if not isinstance(header.get('kdf'), dict) or header.get('kdf') else { }.get('salt_hex')
    salt_hex = str('')
    if not { } if not isinstance(header.get('cipher'), dict) or header.get('cipher') else { }.get('nonce_hex'):
        { } if not isinstance(header.get('cipher'), dict) or header.get('cipher') else { }.get('nonce_hex')
    nonce_hex = str('')
    salt = bytes.fromhex(salt_hex)
    nonce = bytes.fromhex(nonce_hex)
    if len(salt) != 16 or len(nonce) not in frozenset({12, 16}):
        raise InvalidBackupFile('invalid_header_material')
    total_size = int(backup_path.stat().st_size)
    cipher_info = { } if not isinstance(header.get('cipher'), dict) or header.get('cipher') else { }
    if not cipher_info.get('name'):
        cipher_info.get('name')
    cipher_name = str('').strip().lower()
    auth_size = _GCM_TAG_SIZE if cipher_name == 'aes-256-gcm' else _MAC_SIZE
    ciphertext_size = total_size - len(BACKUP_MAGIC) - _HEADER_STRUCT.size - header_len - auth_size
    if ciphertext_size < 0:
        raise InvalidBackupFile('invalid_backup_size')
    if ciphertext_size > _ARCHIVE_LIMITS.max_archive_bytes:
        raise InvalidBackupFile('backup_archive_too_large')
    decrypted_zip = temp_dir / 'restored_payload.zip'
    if cipher_name == 'aes-256-gcm':
        _decrypt_gcm_backup(src = src, decrypted_zip = decrypted_zip, password = password, salt = salt, nonce = nonce, ciphertext_size = ciphertext_size, aad = BACKUP_MAGIC + raw_header_len + header_bytes)
    else:
        _decrypt_legacy_stream_backup(src = src, decrypted_zip = decrypted_zip, password = password, salt = salt, nonce = nonce, ciphertext_size = ciphertext_size, aad = BACKUP_MAGIC + raw_header_len + header_bytes)
    if not { } if not isinstance(header.get('cipher'), dict) or header.get('cipher') else { }.get('plaintext_size'):
        { } if not isinstance(header.get('cipher'), dict) or header.get('cipher') else { }.get('plaintext_size')
    plaintext_size = int(0)
    if plaintext_size < 0 or plaintext_size > _ARCHIVE_LIMITS.max_archive_bytes:
        raise InvalidBackupFile('backup_archive_too_large')
    if plaintext_size > 0 and decrypted_zip.stat().st_size != plaintext_size:
        raise InvalidBackupFile('plaintext_size_mismatch')
    None(None, None)
    extracted_root = temp_dir / 'extracted'
    extracted_root.mkdir(parents = True, exist_ok = True)
# WARNING: Decompyle incomplete


def _validated_zip_member_name(info = None):
    if not info.filename:
        info.filename
    raw_name = str('')
    if raw_name and '\x00' in raw_name and '\\' in raw_name and raw_name.startswith('/') or info.is_dir():
        raise InvalidBackupFile('unsafe_archive_entry')
    path = PurePosixPath(raw_name)
    parts = path.parts
    if parts or (lambda .0: pass# WARNING: Decompyle incomplete
)(parts()):
        raise InvalidBackupFile('unsafe_archive_entry')
    normalized = path.as_posix()
    if normalized != raw_name:
        raise InvalidBackupFile('unsafe_archive_entry')
    if info.flag_bits & 1:
        raise InvalidBackupFile('encrypted_archive_entry')
    if info.compress_type not in _SUPPORTED_ZIP_COMPRESSION:
        raise InvalidBackupFile('unsupported_archive_compression')
    file_type = int(info.external_attr) >> 16 & 61440
    if file_type not in frozenset({32768, 0}):
        raise InvalidBackupFile('special_archive_entry')
    return normalized


def _preflight_payload_archive(*, archive, limits):
    pass
# WARNING: Decompyle incomplete


def _read_archive_member_bounded(*, archive, info, max_bytes):
    if int(info.file_size) > max_bytes:
        raise InvalidBackupFile('archive_member_too_large')
    source = archive.open(info, 'r')
    payload = source.read(max_bytes + 1)
    if len(payload) > max_bytes:
        raise InvalidBackupFile('archive_member_too_large')
    if source.read(1):
        raise InvalidBackupFile('archive_member_too_large')
    None(None, None)
# WARNING: Decompyle incomplete


def _manifest_archive_entries(manifest = None):
    files = manifest.get('files')
    if not isinstance(files, list) or files:
        raise InvalidBackupFile('missing_manifest_files')
    entries = { }
    casefold_names = set()
# WARNING: Decompyle incomplete


def _extract_archive_member(*, archive, info, target, max_bytes):
    target.parent.mkdir(parents = True, exist_ok = True)
    written = 0
    source = archive.open(info, 'r')
    destination = target.open('xb')
    chunk = source.read(_COPY_BUFFER_SIZE)
    if not chunk:
        pass
    else:
        written += len(chunk)
        if written > max_bytes or written > int(info.file_size):
            raise InvalidBackupFile('archive_member_too_large')
        destination.write(chunk)
    None(None, None)
    None(None, None)
    if written != int(info.file_size):
        raise InvalidBackupFile('archive_entry_size_mismatch')
    return None
    with None:
        if not None:
            pass
    continue
    with None:
        if not None:
            pass
    continue


def _extract_validated_payload_archive(*, archive, extracted_root, limits):
    members = _preflight_payload_archive(archive = archive, limits = limits)
    manifest_info = members.get(_MANIFEST_ARCHIVE_NAME)
# WARNING: Decompyle incomplete


def _validate_manifest(*, extracted_root, manifest):
    if not manifest.get('format_version'):
        manifest.get('format_version')
    if int(0) != BACKUP_FORMAT_VERSION:
        raise InvalidBackupFile('unsupported_format_version')
    files = manifest.get('files')
    if not isinstance(files, list) or files:
        raise InvalidBackupFile('missing_manifest_files')
    for item in files:
        if not isinstance(item, dict):
            raise InvalidBackupFile('invalid_manifest_entry')
        if not item.get('archive_name'):
            item.get('archive_name')
        archive_name = str('').strip()
        if not item.get('relative_path'):
            item.get('relative_path')
        relative_path = str('').strip()
        if not item.get('sha256'):
            item.get('sha256')
        sha256_hex = str('').strip().lower()
        if archive_name and relative_path or len(sha256_hex) != 64:
            raise InvalidBackupFile('invalid_manifest_entry')
        if archive_name.startswith('/') or '..' in Path(archive_name).parts:
            raise InvalidBackupFile('unsafe_manifest_path')
        source_path = extracted_root / archive_name
        if not source_path.exists() or source_path.is_file():
            raise InvalidBackupFile('missing_payload_file')
        if not _sha256_file(source_path) != sha256_hex:
            continue
        raise InvalidBackupFile('payload_checksum_mismatch')


def _apply_manifest_restore(*, extracted_root, manifest, data_dir, db_path, settings_path, card_designs_path, temp_dir):
    restore_pairs = []
    files = manifest.get('files') if isinstance(manifest.get('files'), list) else []
    for item in files:
        if not isinstance(item, dict):
            continue
        if not item.get('archive_name'):
            item.get('archive_name')
        archive_name = str('').strip()
        if not item.get('relative_path'):
            item.get('relative_path')
        relative_path = str('').strip()
        if not item.get('kind'):
            item.get('kind')
        kind = str('').strip()
        if not archive_name or relative_path:
            continue
        source_path = extracted_root / archive_name
        target_path = _resolve_restore_target(kind = kind, relative_path = relative_path, data_dir = data_dir, db_path = db_path, settings_path = settings_path, card_designs_path = card_designs_path)
        restore_pairs.append((source_path, target_path))
    for source_path, target_path in restore_pairs:
        if not target_path == db_path:
            continue
        _prepare_restored_database_for_target(db_snapshot = source_path, target_data_dir = data_dir)
    rollback_dir = temp_dir / 'rollback'
    rollback_dir.mkdir(parents = True, exist_ok = True)
    rollback_pairs = []
    current_db_sidecars = []
    for source_path, target_path in restore_pairs:
        if target_path.exists() and target_path.is_file():
            rollback_copy = rollback_dir / target_path.name
            shutil.copy2(target_path, rollback_copy)
            rollback_pairs.append((rollback_copy, target_path))
        if not target_path == db_path:
            continue
        for suffix in ('-wal', '-shm'):
            sidecar = target_path.with_name(f'''{target_path.name}{suffix}''')
            if not sidecar.exists():
                continue
            if not sidecar.is_file():
                continue
            sidecar_copy = rollback_dir / sidecar.name
            shutil.copy2(sidecar, sidecar_copy)
            rollback_pairs.append((sidecar_copy, sidecar))
            current_db_sidecars.append(sidecar)
    
    try:
        for source_path, target_path in restore_pairs:
            target_path.parent.mkdir(parents = True, exist_ok = True)
            if target_path == db_path:
                for suffix in ('-wal', '-shm'):
                    sidecar = target_path.with_name(f'''{target_path.name}{suffix}''')
                    if not sidecar.exists():
                        continue
                        
                        try:
                            sidecar.unlink()
                            continue
                            tmp_target = target_path.parent / f'''.restore_{secrets.token_hex(6)}_{target_path.name}'''
                            if tmp_target.exists():
                                tmp_target.unlink()
                            shutil.copy2(source_path, tmp_target)
                            os.replace(tmp_target, target_path)
                            continue
                            return None
                        except Exception:
                            restore_pairs
                            for backup_copy, target_path in rollback_pairs:
                                if not backup_copy.exists():
                                    continue
                                if not backup_copy.is_file():
                                    continue
                                target_path.parent.mkdir(parents = True, exist_ok = True)
                                shutil.copy2(backup_copy, target_path)
                            for sidecar in current_db_sidecars:
                                if sidecar.exists():
                                    continue
                                rollback_sidecar = rollback_dir / sidecar.name
                                if not rollback_sidecar.exists():
                                    continue
                                if not rollback_sidecar.is_file():
                                    continue
                                shutil.copy2(rollback_sidecar, sidecar)
                            raise 




def _resolve_restore_target(*, kind, relative_path, data_dir, db_path, settings_path, card_designs_path):
    if kind == 'database':
        return db_path
    if None == 'settings':
        return settings_path
    if None == 'card_designs':
        return card_designs_path
    normalized_relative = None(relative_path)
# WARNING: Decompyle incomplete


def _safe_restore_relative_path(value = None):
    if not value:
        value
    text = str('').strip()
    if text and '\x00' in text and '\\' in text or text.startswith('/'):
        return None
    path = PurePosixPath(text)
    if path.as_posix() != text:
        return None
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(path.parts()):
        return None
    return path


def _decrypt_gcm_backup(*, src, decrypted_zip, password, salt, nonce, ciphertext_size, aad):
    enc_key = _derive_backup_key(password = password, salt = salt)
    current_pos = src.tell()
    src.seek(current_pos + ciphertext_size)
    tag = src.read(_GCM_TAG_SIZE)
    if len(tag) != _GCM_TAG_SIZE:
        raise InvalidBackupFile('missing_auth_tag')
    src.seek(current_pos)
    decryptor = Cipher(algorithms.AES(enc_key), modes.GCM(nonce, tag)).decryptor()
    decryptor.authenticate_additional_data(aad)
    remaining = ciphertext_size
    
    try:
        dst = decrypted_zip.open('wb')
        if remaining > 0:
            chunk = src.read(min(_COPY_BUFFER_SIZE, remaining))
            if not chunk:
                raise InvalidBackupFile('truncated_ciphertext')
            remaining -= len(chunk)
            dst.write(decryptor.update(chunk))
            if remaining > 0:
                continue
        decryptor.finalize()
        
        try:
            None(None, None)
            return None
            with None:
                if not None:
                    pass
            
            try:
                return None
                
                try:
                    pass
                except InvalidTag:
                    exc = None
                    raise InvalidBackupPassword('invalid_password_or_tampered_backup'), exc
                    exc = None
                    del exc






def _decrypt_legacy_stream_backup(*, src, decrypted_zip, password, salt, nonce, ciphertext_size, aad):
    (enc_key, mac_key) = _derive_legacy_keys(password = password, salt = salt)
    remaining = ciphertext_size
    counter = 0
    verifier = hmac.new(mac_key, digestmod = hashlib.sha256)
    verifier.update(aad)
    dst = decrypted_zip.open('wb')
    if remaining > 0:
        chunk = src.read(min(_COPY_BUFFER_SIZE, remaining))
        if not chunk:
            raise InvalidBackupFile('truncated_ciphertext')
        remaining -= len(chunk)
        verifier.update(chunk)
        (decrypted, counter) = _xor_stream_chunk(chunk = chunk, key = enc_key, nonce = nonce, counter = counter)
        dst.write(decrypted)
        if remaining > 0:
            continue
    expected_mac = src.read(_MAC_SIZE)
    if len(expected_mac) != _MAC_SIZE:
        raise InvalidBackupFile('missing_mac')
    if not hmac.compare_digest(verifier.digest(), expected_mac):
        raise InvalidBackupPassword('invalid_password_or_tampered_backup')
    None(None, None)
    return None
    with None:
        if not None:
            pass


def _derive_backup_key(*, password, salt):
    kdf = PBKDF2HMAC(algorithm = hashes.SHA256(), length = 32, salt = salt, iterations = _PBKDF2_ITERATIONS)
    return kdf.derive(str(password).encode('utf-8'))


def _derive_legacy_keys(*, password, salt):
    material = hashlib.scrypt(str(password).encode('utf-8'), salt = salt, n = 16384, r = 8, p = 1, dklen = 64)
    return (material[:32], material[32:])


def _xor_stream_chunk(*, chunk, key, nonce, counter):
    output = bytearray(len(chunk))
    offset = 0
    local_counter = counter
    if offset < len(chunk):
        block = hmac.new(key, nonce + local_counter.to_bytes(8, 'big'), hashlib.sha256).digest()
        local_counter += 1
        take = min(len(block), len(chunk) - offset)
        for index in range(take):
            output[offset + index] = chunk[offset + index] ^ block[index]
        offset += take
        if offset < len(chunk):
            continue
    return (bytes(output), local_counter)


def _sha256_file(path = None):
    digest = hashlib.sha256()
    handle = path.open('rb')
    chunk = handle.read(_COPY_BUFFER_SIZE)
    if not chunk:
        pass
    else:
        digest.update(chunk)
    None(None, None)
    return digest.hexdigest()
    with None:
        if not None:
            pass
    return digest.hexdigest()


def _utc_now_text():
    return datetime.now(timezone.utc).replace(microsecond = 0).isoformat()

