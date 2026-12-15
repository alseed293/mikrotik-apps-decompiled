# Source Generated with Decompyle++
# File: cloud_router_profiles.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from sqlalchemy import or_, select
from mkcards.infra.storage.db import Database
from mkcards.infra.storage.models import CloudRouterProfileORM
CloudRouterProfile = <NODE:12>()

def _to_profile(row = None):
    return CloudRouterProfile(router_id = int(row.router_id), router_uid = str(row.router_uid), gateway_host = str(row.gateway_host), external_api_port = int(row.external_api_port), vpn_ip = str(row.vpn_ip), l2tp_server = str(row.l2tp_server), status = str(row.status))


def get_cloud_router_profile(db = None, router_id = None):
    session = db.session_factory()
    row = session.scalar(select(CloudRouterProfileORM).where(CloudRouterProfileORM.router_id == int(router_id)))
# WARNING: Decompyle incomplete


def list_cloud_router_profiles(db = None):
    session = db.session_factory()
    rows = session.scalars(select(CloudRouterProfileORM).order_by(CloudRouterProfileORM.created_at))
    None(None, None)
    return 
    with None:
        if not tuple, (lambda .0: pass# WARNING: Decompyle incomplete
)(rows()):
            pass


def find_cloud_router_profile_by_endpoint(db = None, *, gateway_host, external_api_port):
    pass
# WARNING: Decompyle incomplete


def save_cloud_router_profile(db = None, *, router_id, router_uid, gateway_host, external_api_port, vpn_ip, l2tp_server, status):
    normalized_router_id = int(router_id)
    normalized_router_uid = str(router_uid).strip().casefold()
    normalized_external_port = int(external_api_port)
    session = db.session_factory()
    row = session.scalar(select(CloudRouterProfileORM).where(CloudRouterProfileORM.router_id == normalized_router_id))
    identity_rows = list(session.scalars(select(CloudRouterProfileORM).where(or_(CloudRouterProfileORM.router_uid == normalized_router_uid, CloudRouterProfileORM.external_api_port == normalized_external_port))).all())
# WARNING: Decompyle incomplete

__all__ = [
    'CloudRouterProfile',
    'get_cloud_router_profile',
    'find_cloud_router_profile_by_endpoint',
    'list_cloud_router_profiles',
    'save_cloud_router_profile']
