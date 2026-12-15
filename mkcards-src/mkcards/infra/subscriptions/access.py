# Source Generated with Decompyle++
# File: access.pyc (Python 3.12)

'''Compatibility names for the removed client-side subscription database.

Subscription and license decisions belong to the control server. This module
remains importable for older integrations, but it cannot create, approve, list,
or delete subscription records on the client.
'''
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime

class SubscriptionError(ValueError):
    '''Base error for the retired local subscription interface.'''
    pass


class SubscriptionConfigurationError(SubscriptionError):
    '''The requested operation must be performed on the control server.'''
    pass


class SubscriptionGatewayUnavailableError(SubscriptionError):
    pass


class SubscriptionNotFoundError(SubscriptionError):
    pass


class SubscriptionInactiveError(SubscriptionError):
    pass


class SubscriptionExpiredError(SubscriptionError):
    pass


class SubscriptionConflictError(SubscriptionError):
    pass

SubscriberAccountORM = <NODE:12>()

class SubscriptionAccessGate:
    '''Fail-closed compatibility shim for the retired local license gate.'''
    _ERROR = 'subscription_managed_by_server'
    
    def __init__(self = None, db_url = None, *, required):
        del db_url
        del required

    enabled = (lambda self = None: True)()
    _reject = (lambda cls = None: raise SubscriptionConfigurationError(cls._ERROR))()
    
    def assert_active(self = None, router_uid = None):
        del router_uid
        self._reject()

    
    def list_accounts(self = None, *, search):
        del search
        self._reject()

    
    def upsert_account(self = None, *, account_code, router_uid, active, expires_at, notes, account_id):
        del account_code
        del router_uid
        del active
        del expires_at
        del notes
        del account_id
        self._reject()

    
    def delete_account(self = None, account_id = None):
        del account_id
        self._reject()


