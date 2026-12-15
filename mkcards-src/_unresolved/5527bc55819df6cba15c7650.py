# Source Generated with Decompyle++
# File: 5527bc55819df6cba15c7650.pyc (Python 3.12)

'''
نقطة تشغيل سطر الأوامر (CLI).

تقوم بتشغيل تطبيق Flet وتوجيهه إلى الدالة `main` داخل واجهة التطبيق الحديثة.
'''
import os
import sys
from pathlib import Path
from mkcards.core.runtime import enforce_instance_limit, resolve_app_dir, resolve_assets_dir, resolve_data_dir, resolve_upload_dir
_BUNDLED_FLET_REQUIRED_FILES = (Path('flet.exe'), Path('data') / 'app.so', Path('data') / 'icudtl.dat')

def _configure_bundled_flet_view():
    '''Use the Flet client shipped with the frozen Windows application.'''
    pass
# WARNING: Decompyle incomplete


def cli():
    '''تشغيل تطبيق Flet باستخدام `ft.app`.'''
    enforce_instance_limit()
    if sys.platform == 'win32' and getattr(sys, 'frozen', False):
        os.environ['MKCARDS_APP_DIR'] = str(resolve_app_dir())
    else:
        os.environ.setdefault('MKCARDS_APP_DIR', str(resolve_app_dir()))
    enforce_windows_bundle_at_startup = enforce_windows_bundle_at_startup
    import mkcards.windows_bundle_integrity
    enforce_windows_bundle_at_startup()
    _configure_bundled_flet_view()
    
    try:
        install_protected_payload_imports = install_protected_payload_imports
        import mkcards.protected_imports
        install_protected_payload_imports()
        resolve_persistent_secret = resolve_persistent_secret
        import mkcards.security_runtime
        setup_logging = setup_logging
        import mkcards.logging_setup
        setup_logging()
        import flet as ft
        main = main
        import mkcards.ui_flet.app
        upload_dir = resolve_upload_dir()
        os.environ.setdefault('MKCARDS_UPLOAD_DIR', str(upload_dir))
        data_dir = resolve_data_dir(upload_dir)
        os.environ.setdefault('FLET_SECRET_KEY', resolve_persistent_secret(data_dir, name = 'flet_upload_secret'))
        ft.run(main, upload_dir = str(upload_dir), assets_dir = resolve_assets_dir())
        return None
    except Exception:
        continue


if __name__ == '__main__':
    cli()
    return None
