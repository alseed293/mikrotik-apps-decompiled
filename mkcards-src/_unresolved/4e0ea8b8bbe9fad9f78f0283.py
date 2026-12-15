# Source Generated with Decompyle++
# File: 4e0ea8b8bbe9fad9f78f0283.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import base64
import importlib.util as importlib
import inspect
import logging
import mimetypes
import os
import re
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse as urllib
from contextlib import suppress
from dataclasses import dataclass
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Callable
import flet as ft
from mkcards.infra.android_background_operation import begin_android_background_operation
from mkcards.infra.android_persistent_export import open_android_private_pdf, open_android_exported_file, select_android_export_directory, write_file_to_android_export_directory
from mkcards.ui_flet.wallet_theme import WALLET_NAVY, wallet_accent_blue

def _windows_hidden_subprocess_kwargs():
    '''Hide console windows spawned by Windows CLI helpers in packaged builds.'''
    if os.name != 'nt':
        return { }
    kwargs = {
        None: getattr(subprocess, 'CREATE_NO_WINDOW', 0) }
    startupinfo_cls = getattr(subprocess, 'STARTUPINFO', None)
# WARNING: Decompyle incomplete

_PickedImageFile = <NODE:12>()

class FileActionsControllerMixin:
    
    def open_file(self = None, path = None):
        '''فتح ملف عبر نظام التشغيل (مثل PDF) باستخدام التطبيق الافتراضي.'''
        pass
    # WARNING: Decompyle incomplete

    
    def open_in_browser(self = None, path = None):
        '''فتح ملف داخل المتصفح الافتراضي أو عبر رابط HTTP محلي على الجوال.'''
        return self._platform_link.open_in_browser(path)

    
    def open_web_url(self = None, url = None):
        '''فتح رابط ويب خارجي بطريقة متوافقة مع المنصة الحالية.'''
        return self._platform_link.open_web_url(url)

    
    async def _launch_web_url_async(self = None, url = None):
        '''فتح رابط خارجي عبر خدمة UrlLauncher على الهاتف مع fallback إلى `page.launch_url`.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _ensure_local_http_server(self = None):
        '''تشغيل خادم HTTP محلي صغير لخدمة ملف واحد مسجل فقط عند الحاجة.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _external_preview_host(self = None):
        '''عنوان مضيف صالح يمكن للهاتف الوصول إليه عند فتح ملف محلي عبر HTTP.'''
        if not self.is_remote_mobile_frontend():
            return '127.0.0.1'
        if not getattr(self.page, 'url', None):
            getattr(self.page, 'url', None)
        page_url = str('').strip()
        if page_url:
            suppress(Exception)
            parsed = urllib.parse.urlparse(page_url)
            if not parsed.hostname:
                parsed.hostname
            host = str('').strip()
            if host and host != '0.0.0.0':
                None(None, None)
                return 
            None(None, None)
        if not os.getenv('FLET_SERVER_IP', ''):
            os.getenv('FLET_SERVER_IP', '')
        if env_host:
            return env_host
        str('').strip()(Exception)
        socket.socket(socket.AF_INET, socket.SOCK_DGRAM) = None
        sock.connect(('8.8.8.8', 80))
        if not sock.getsockname()[0]:
            sock.getsockname()[0]
        host = str('').strip()
        if host:
            sock.close()
            None(None, None)
            return 
        sock.close()
        None(None, None)
        suppress(Exception)
        if not socket.gethostbyname(socket.gethostname()):
            socket.gethostbyname(socket.gethostname())
        if host:
            None(None, None)
            return 
        None(None, None)
        return '127.0.0.1'
        with None:
            if not str('').strip():
                pass
        continue
        sock.close()
        with None:
            if not None:
                pass
        continue
        with None:
            if not None:
                pass
        return '127.0.0.1'

    
    def _local_http_url_for_file(self = None, path = None):
        '''إرجاع رابط HTTP محلي مؤقت لملف واحد فقط داخل التطبيق.'''
        
        try:
            resolved = path.resolve(strict = True)
            port = self._ensure_local_http_server()
            if not port:
                return None
            token = secrets.token_urlsafe(18)
            setattr(self, '_local_http_files', {
                token: resolved })
            setattr(self, '_local_http_transfer_events', {
                token: threading.Event() })
            quoted_name = urllib.parse.quote(resolved.name)
            host = self._external_preview_host()
            return f'''http://{host}:{port}/preview/{token}/{quoted_name}'''
        except Exception:
            return None


    
    def _local_http_transfer_event_for_url(self = None, url = None):
        '''Return the completion event belonging to one temporary file URL.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _local_http_url_for_preview_bundle(self = None, entry_path = None, root_dir = None):
        '''Serve one preview directory so relative CSS, JS, and images still work.'''
        
        try:
            resolved_root = root_dir.resolve(strict = True)
            resolved_entry = entry_path.resolve(strict = True)
            relative = resolved_entry.relative_to(resolved_root)
            if not resolved_entry.is_file():
                return None
            port = self._ensure_local_http_server()
            if not port:
                return None
            token = secrets.token_urlsafe(18)
            setattr(self, '_local_http_preview_roots', {
                token: resolved_root })
            quoted_path = (lambda .0: pass# WARNING: Decompyle incomplete
)(relative.parts())
            host = self._external_preview_host()
            return f'''http://{host}:{port}/preview/{token}/{quoted_path}'''
        except Exception:
            return None


    
    async def open_local_preview_bundle_async(self = None, entry_path = None, root_dir = None):
        '''Open an HTML preview with its complete local asset directory.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def open_local_file_in_browser_async(self = None, path = None):
        '''فتح الملف بالمتصفح وإبقاء خادمه حياً حتى اكتمال نقله على Android.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def _prepare_external_document_foreground_async(self = None):
        '''إبعاد نافذة التطبيق لحظياً حتى لا تغطي عارض PDF الخارجي في Windows.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def _restore_external_document_foreground_async(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    async def _open_android_pdf_content_uri_async(self = None, path = None):
        '''Open a private PDF through FileProvider, preferring the default browser.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _remember_android_export_content_uri(self = None, source_path = None, content_uri = None):
        if not content_uri:
            content_uri
        resolved_uri = str('').strip()
        if not resolved_uri.startswith('content://'):
            return None
        suppress(Exception)
        source_key = str(source_path.resolve(strict = True))
        existing = getattr(self, '_android_export_content_uris', None)
        uri_map = dict(existing) if isinstance(existing, dict) else { }
        uri_map[source_key] = resolved_uri
        if len(uri_map) > 20:
            uri_map = dict(list(uri_map.items())[-20:])
        setattr(self, '_android_export_content_uris', uri_map)
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _android_export_content_uri_for_path(self = None, source_path = None):
        suppress(Exception)
        source_key = str(source_path.resolve(strict = True))
        uri_map = getattr(self, '_android_export_content_uris', None)
        if isinstance(uri_map, dict):
            if not uri_map.get(source_key):
                uri_map.get(source_key)
            None(None, None)
            return 
        None(None, None)
        return ''
        with None:
            if not None:
                pass
        return ''

    
    async def open_pdf_after_mobile_save_async(self = None, path = None, *, title, bring_to_front, temporary_preview):
        '''Open an exported document or an explicitly temporary PDF preview.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def open_pdf_async(self = None, path = None, *, title, bring_to_front):
        '''فتح PDF بطريقة أكثر موثوقية حسب المنصة الحالية.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def launch_file_async(self = None, path = None):
        '''محاولة فتح ملف عبر UrlLauncher كتطبيق خارجي على المنصة الحالية.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def share_file_async(self = None, path = None, *, title, text, subject, mime_type):
        '''مشاركة ملف عبر خدمة Flet Share، مفيد خصوصاً على Android/iOS.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def share_picked_image_async(self = None, picked_file = None, *, title, text, subject):
        '''Share an image selected by the app without sending its bytes to the API.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def share_text_async(self = None, text = None, *, title, subject):
        '''فتح نافذة المشاركة الأصلية للنظام لنص، بنفس خدمة مشاركة ملفات النسخ الاحتياطية.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def _share_text_android_native_async(self = None, text = None, *, title, subject):
        pass
    # WARNING: Decompyle incomplete

    
    async def _share_file_android_native_async(self = None, path = None, *, display_name, title, text, subject, mime_type):
        pass
    # WARNING: Decompyle incomplete

    
    def _share_should_use_android_native(self = None):
        if self.is_android_platform() or self.is_mobile_platform():
            return True
        markers = [
            os.environ.get('MKCARDS_PLATFORM'),
            os.environ.get('FLET_APP_STORAGE_DATA'),
            os.environ.get('FLET_APP_STORAGE_TEMP'),
            os.environ.get('ANDROID_STORAGE'),
            os.environ.get('ANDROID_ROOT'),
            os.environ.get('ANDROID_DATA'),
            sys.platform]
        joined = (lambda .0: pass# WARNING: Decompyle incomplete
)(markers()).lower()
        if not 'android' in joined:
            'android' in joined
            if not '/data/user/' in joined:
                '/data/user/' in joined
        return '/data/data/' in joined

    
    async def prompt_save_target_async(self = None, *, default_filename, initial_dir, dialog_title, extra_content_factory):
        '''طلب مسار الحفظ واسم الملف من المستخدم مع دعم استعراض المجلدات.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def save_file_to_mobile_async(self = None, source_path = None, *, file_name, initial_directory, dialog_title, mime_type):
        '''حفظ ملف على الهاتف مع إعادة استخدام إذن مجلد Android الدائم.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def pick_image_file_async(self = None):
        '''اختيار صورة مع إرجاع المسار أو البايتات حسب ما تدعمه المنصة.

        على الهاتف نعيد إنشاء `FilePicker` بعد كل استخدام لأن بعض إصدارات
        Flet/Android قد تُبقي الخدمة السابقة بحالة لمسية معلقة إذا أُعيد
        استخدامها مباشرة.
        '''
        pass
    # WARNING: Decompyle incomplete

    
    async def pick_image_path_async(self = None):
        '''اختيار ملف صورة وإرجاع مساره فقط عند توفره.'''
        pass
    # WARNING: Decompyle incomplete

    
    async def pick_directory_path_async(self = None, *, title, initial_dir):
        '''اختيار مجلد من النظام (متوافق) مع خيار FilePicker.

        الافتراضي: نستخدم نافذة النظام لتفادي مشاكل توافق FilePicker في بعض بيئات Flet.
        يمكن تفعيل FilePicker عبر `MKCARDS_USE_FILEPICKER=1`.
        '''
        pass
    # WARNING: Decompyle incomplete

    
    def pick_image_path(self = None):
        '''اختيار ملف صورة من النظام (بدون استخدام FilePicker من Flet لتفادي مشاكل توافق العميل).'''
        pass
    # WARNING: Decompyle incomplete

    
    def pick_directory_path(self = None, *, title, initial_dir):
        '''اختيار مجلد من النظام (بدون استخدام FilePicker من Flet).'''
        if not title:
            title
        dialog_title = self.t('pick_save_folder').strip()
    # WARNING: Decompyle incomplete


__all__ = [
    'FileActionsControllerMixin']
