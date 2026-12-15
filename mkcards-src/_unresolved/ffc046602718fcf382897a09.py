# Source Generated with Decompyle++
# File: ffc046602718fcf382897a09.pyc (Python 3.12)

from __future__ import annotations
from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ

def current_build_profile():
    apply_runtime_profile_to_environ()
    return 'production'


def production_build_profile_active():
    apply_runtime_profile_to_environ()
    return True


def production_policy_active(*marker_env_keys):
    apply_runtime_profile_to_environ()
    return True

