# Source Generated with Decompyle++
# File: cloud_hotspot_pages.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import json
import os
import secrets
import shutil
import zipfile
from contextlib import suppress
from pathlib import Path, PurePosixPath
from typing import Mapping
from mkcards.domain.entities import Router
from mkcards.infra.mikrotik.hotspot_page_manager import HotspotPageDeploymentResult, HotspotPageFile, HotspotPageManager, HotspotPageProfile, HotspotPageRollbackResult, HotspotPageSnapshot

class CloudHotspotPageError(RuntimeError):
    pass


def _safe_relative(value = None):
    if not value:
        value
    raw = str('').replace('\\', '/').strip().lstrip('/')
    path = PurePosixPath(raw)
    if raw and path.is_absolute() or (lambda .0: pass# WARNING: Decompyle incomplete
)(path.parts()):
        raise CloudHotspotPageError('cloud_hotspot_archive_path_invalid')
    return path.as_posix()


def snapshot_from_cloud_archive(*, manager, router, archive_path):
    source = Path(archive_path)
    
    try:
        archive = zipfile.ZipFile(source)
        manifest = json.loads(archive.read('manifest.json').decode('utf-8'))
        if isinstance(manifest, dict) or manifest.get('kind') != 'hotspot_snapshot':
            raise CloudHotspotPageError('cloud_hotspot_manifest_invalid')
        profile_payload = manifest.get('profile')
        file_records = manifest.get('files')
        if not isinstance(profile_payload, dict) or isinstance(file_records, list):
            raise CloudHotspotPageError('cloud_hotspot_manifest_invalid')
        if not profile_payload.get('profile_id'):
            profile_payload.get('profile_id')
        if not profile_payload.get('name'):
            profile_payload.get('name')
        if not profile_payload.get('html_directory'):
            profile_payload.get('html_directory')
        if not profile_payload.get('html_directory_override'):
            profile_payload.get('html_directory_override')
        if not profile_payload.get('effective_directory'):
            profile_payload.get('effective_directory')
        profile = HotspotPageProfile(profile_id = str('').strip(), name = str('').strip(), html_directory = str('hotspot').strip(), html_directory_override = str('').strip(), effective_directory = str('').strip(), server_names = (), enabled_server_names = ())
        if not profile.profile_id and profile.name or profile.effective_directory:
            raise CloudHotspotPageError('cloud_hotspot_manifest_invalid')
        (snapshot_id, root) = manager._new_snapshot_dir(router, profile, kind = 'workspace')
        files_dir = root / 'files'
        files_dir.mkdir(parents = True, exist_ok = False)
        files = []
        for record in file_records:
            if not isinstance(record, dict):
                raise CloudHotspotPageError('cloud_hotspot_manifest_invalid')
            relative = _safe_relative(record.get('relative_path'))
            payload = archive.read(f'''files/{relative}''')
            if not record.get('size'):
                record.get('size')
            expected_size = int(0)
            if not record.get('sha256'):
                record.get('sha256')
            expected_sha = str('').strip().casefold()
            if len(payload) != expected_size or hashlib.sha256(payload).hexdigest() != expected_sha:
                raise CloudHotspotPageError('cloud_hotspot_file_verification_failed')
            target = (files_dir / relative).resolve()
            if files_dir.resolve() not in target.parents:
                raise CloudHotspotPageError('cloud_hotspot_archive_path_invalid')
            target.parent.mkdir(parents = True, exist_ok = True)
            target.write_bytes(payload)
            (editable, encoding) = manager._detect_text_file(relative, target)
            files.append(HotspotPageFile(relative_path = relative, size = len(payload), sha256 = expected_sha, editable = editable, encoding = encoding))
        if not files:
            raise CloudHotspotPageError('cloud_hotspot_archive_empty')
        if not manifest.get('created_at'):
            manifest.get('created_at')
        snapshot = HotspotPageSnapshot(snapshot_id = snapshot_id, kind = 'workspace', created_at = str(''), profile = profile, root_dir = root, files_dir = files_dir, files = tuple(sorted(files, key = (lambda item: (not (item.editable), item.relative_path.casefold())))))
        manager._write_manifest(snapshot)
        
        try:
            None(None, None)
            return 
            except Exception:
                shutil.rmtree(root, ignore_errors = True)
                raise 
            with None:
                if not None:
                    pass
            
            try:
                return None
                
                try:
                    pass
                except (KeyError, ValueError, zipfile.BadZipFile, json.JSONDecodeError):
                    raise CloudHotspotPageError('cloud_hotspot_archive_invalid'), exc
                    None = None
                    del exc






def build_cloud_deploy_archive(*, manager, snapshot, destination, drafts, asset_drafts):
    if not drafts:
        drafts
    changed_text = manager._encoded_drafts(snapshot, { })
    if not asset_drafts:
        asset_drafts
    changed_assets = manager._encoded_asset_drafts(snapshot, { })
# WARNING: Decompyle incomplete


def deployment_result_from_cloud_job(response = None, *, changed_paths):
    job = response.get('job')
    result = job.get('result') if isinstance(job, Mapping) else None
    if not isinstance(result, Mapping):
        raise CloudHotspotPageError('cloud_hotspot_deployment_result_invalid')
    previous = result.get('previous')
    if not isinstance(previous, Mapping):
        raise CloudHotspotPageError('cloud_hotspot_deployment_result_invalid')
    if not result.get('uploaded_files'):
        result.get('uploaded_files')
    if not previous.get('effective_directory'):
        previous.get('effective_directory')
    if not result.get('deployed_directory'):
        result.get('deployed_directory')
    if not result.get('deployment_id'):
        result.get('deployment_id')
    return HotspotPageDeploymentResult(changed_files = changed_paths, uploaded_files = int(0), previous_directory = str(''), deployed_directory = str(''), deployment_id = str(''))


def rollback_result_from_cloud_job(response = None):
    job = response.get('job')
    result = job.get('result') if isinstance(job, Mapping) else None
    if not isinstance(result, Mapping):
        raise CloudHotspotPageError('cloud_hotspot_rollback_result_invalid')
    if not result.get('deployment_id'):
        result.get('deployment_id')
    if not result.get('restored_directory'):
        result.get('restored_directory')
    if not result.get('rolled_back_from'):
        result.get('rolled_back_from')
    return HotspotPageRollbackResult(deployment_id = str(''), restored_directory = str(''), replaced_directory = str(''))

__all__ = [
    'build_cloud_deploy_archive',
    'deployment_result_from_cloud_job',
    'rollback_result_from_cloud_job',
    'snapshot_from_cloud_archive']
