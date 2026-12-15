# Source Generated with Decompyle++
# File: db.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from sqlalchemy import select
from mkcards.infra.storage.db import Database
from mkcards.infra.storage.models import CloudRouterServicePortsORM
StoredCloudRouterServicePorts = <NODE:12>()

def _normalize_router_uid(value = None):
    if not value:
        value
    normalized = str('').strip().casefold()
    if not normalized:
        raise ValueError('cloud_router_uid_required')
    return normalized


def _normalize_port(value = None, *, error_code):
    
    try:
        port = int(value)
        if not  <= 1, port or 1, port <= 65535:
            raise ValueError(error_code)
        raise ValueError(error_code)
        return port
    except (TypeError, ValueError):
        raise ValueError(error_code), exc
        None = None
        del exc



def get_cloud_router_service_ports(db = None, *, router_uid):
    normalized_uid = _normalize_router_uid(router_uid)
    session = db.session_factory()
    row = session.scalar(select(CloudRouterServicePortsORM).where(CloudRouterServicePortsORM.router_uid == normalized_uid))
# WARNING: Decompyle incomplete


def save_cloud_router_service_ports(db = None, *, router_uid, api_port, ftp_port):
    normalized_uid = _normalize_router_uid(router_uid)
    normalized_api_port = _normalize_port(api_port, error_code = 'cloud_router_api_port_invalid')
    normalized_ftp_port = _normalize_port(ftp_port, error_code = 'cloud_router_ftp_port_invalid')
    session = db.session_factory()
    row = session.get(CloudRouterServicePortsORM, normalized_uid)
# WARNING: Decompyle incomplete

__all__ = [
    'StoredCloudRouterServicePorts',
    'get_cloud_router_service_ports',
    'save_cloud_router_service_ports']
