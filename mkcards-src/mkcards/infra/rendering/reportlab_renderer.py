# Source Generated with Decompyle++
# File: reportlab_renderer.pyc (Python 3.12)

from __future__ import annotations
import asyncio
import copy
from contextlib import suppress
from typing import Callable
import flet as ft
from mkcards.domain.enums import AuthMode
from mkcards.infra.rendering.reportlab_renderer import ReportlabCardRenderer
from mkcards.ui_flet.settings_store import load_settings, save_settings
from mkcards.ui_flet.wallet_theme import WALLET_GREEN, WALLET_NAVY, WALLET_PRIMARY

class CardDesignsControllerMixin:
    
    def request_card_design_entry(self = None, design_name = None, *, source):
        '''طلب فتح محرر التصاميم على قالب محدد مع الاحتفاظ بسياق مصدر الدخول.'''
        if not design_name:
            design_name
        name = str('').strip()
        if not source:
            source
        normalized_source = str('').strip().lower()
        if not name and normalized_source:
            self.clear_card_design_entry_context()
            return None
        if not name:
            name
        self._card_design_entry_request_name = None
        if not normalized_source:
            normalized_source
        self._card_design_entry_source = None
        self._card_design_entry_user_changed = False
        self._card_design_entry_pending_captured = False
        self._card_design_entry_had_pending_changes = False

    
    def consume_card_design_entry_request(self = None):
        '''استهلاك طلب قالب الدخول ومسحه حتى لا يؤثر على أي فتح أو rebuild لاحق.'''
        if not getattr(self, '_card_design_entry_request_name', ''):
            getattr(self, '_card_design_entry_request_name', '')
        name = str('').strip()
        self._card_design_entry_request_name = None
        if not name:
            name

    
    def card_design_add_cards_entry_source(self = None):
        '''إرجاع نظام إضافة الكروت الذي فتح محرر التصاميم، إن وُجد.'''
        if not getattr(self, '_card_design_entry_source', ''):
            getattr(self, '_card_design_entry_source', '')
        source = str('').strip().lower()
        if source in frozenset({'hotspot_add_cards', 'usermanager_add_cards'}):
            return source

    
    def capture_card_design_entry_pending_state(self = None, *, scope_keys):
        '''حفظ ما إذا كانت هناك تعديلات حقيقية قبل أن تهيّئ الواجهة القالب تلقائياً.'''
        pass
    # WARNING: Decompyle incomplete

    
    def mark_card_design_entry_user_changed(self = None):
        '''تمييز تعديل صريح أجراه المستخدم بعد الدخول من زر قالب الطباعة.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _card_design_entry_has_only_automatic_changes(self = None):
        if self.card_design_add_cards_entry_source() is not None:
            self.card_design_add_cards_entry_source() is not None
            if bool(getattr(self, '_card_design_entry_pending_captured', False)):
                bool(getattr(self, '_card_design_entry_pending_captured', False))
                if not bool(getattr(self, '_card_design_entry_had_pending_changes', False)):
                    not bool(getattr(self, '_card_design_entry_had_pending_changes', False))
        return bool(not bool(getattr(self, '_card_design_entry_user_changed', False)))

    
    def clear_card_design_entry_context(self = None):
        self._card_design_entry_request_name = None
        self._card_design_entry_source = None
        self._card_design_entry_user_changed = False
        self._card_design_entry_pending_captured = False
        self._card_design_entry_had_pending_changes = False

    
    def consume_card_design_add_cards_direct_return(self = None):
        '''إنهاء دخول زر القالب مباشرةً عندما لا توجد تغييرات تحتاج حارساً.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _card_design_scope_keys(self = None, *, router_id, router_uid):
        keys = []
        normalized_uid = self._normalize_router_uid_for_storage(router_uid)
        if normalized_uid:
            keys.append(f'''router_uid:{normalized_uid}''')
    # WARNING: Decompyle incomplete

    
    def _selected_router_card_design_scope_keys(self = None):
        router_id = None
        router_uid = None
    # WARNING: Decompyle incomplete

    
    def _plan_card_design_scope_keys(self = None, *, plan_id):
        pass
    # WARNING: Decompyle incomplete

    
    def _normalize_card_design_scope_store(self = None, raw_scope = None):
        scope = raw_scope if isinstance(raw_scope, dict) else { }
        designs_raw = scope.get('designs')
        designs = designs_raw if isinstance(designs_raw, dict) else { }
    # WARNING: Decompyle incomplete

    
    def _ensure_card_design_scope(self = None, scope_keys = None):
        store = self._card_designs_store if isinstance(self._card_designs_store, dict) else { }
        scopes_raw = store.get('scopes')
        scopes = dict(scopes_raw) if isinstance(scopes_raw, dict) else { }
        primary_key = str(scope_keys[0] if scope_keys else 'global')
        changed = False
        current_scope = scopes.get(primary_key)
    # WARNING: Decompyle incomplete

    
    def _selected_card_design_name_for_scope(self = None, scope_keys = None):
        scope = self._ensure_card_design_scope(scope_keys)
        selected = scope.get('selected')
    # WARNING: Decompyle incomplete

    
    def _normalize_plan_card_design_map_store(self = None):
        raw = self.settings.get('plan_card_design_map')
        normalized = { }
        migration_scope_key = self._selected_router_card_design_scope_keys()[0]
        if not isinstance(raw, dict):
            return normalized
        has_nested_scope = (lambda .0: pass# WARNING: Decompyle incomplete
)(raw.values()())
    # WARNING: Decompyle incomplete

    
    def _ensure_plan_card_design_scope_map(self = None, scope_keys = None, *, create):
        normalized_store = self._normalize_plan_card_design_map_store()
        primary_key = str(scope_keys[0] if scope_keys else 'global')
        changed = normalized_store != self.settings.get('plan_card_design_map') if isinstance(self.settings.get('plan_card_design_map'), dict) else { }
        scope_map = normalized_store.get(primary_key)
    # WARNING: Decompyle incomplete

    
    def _save_current_plan_card_design_scope_map(self = None, scope_keys = None, scope_map = None):
        normalized_store = self._normalize_plan_card_design_map_store()
        primary_key = str(scope_keys[0] if scope_keys else 'global')
        if scope_map:
            normalized_store[primary_key] = dict(scope_map)
        else:
            normalized_store.pop(primary_key, None)
    # WARNING: Decompyle incomplete

    
    def _remove_plan_card_design_links(self = None, *, plan_id, design_name, scope_keys):
        normalized_store = self._normalize_plan_card_design_map_store()
        changed = normalized_store != self.settings.get('plan_card_design_map') if isinstance(self.settings.get('plan_card_design_map'), dict) else { }
    # WARNING: Decompyle incomplete

    
    def _ensure_card_designs(self = None):
        '''تهيئة/ترحيل تصاميم الكروت إلى ملف مستقل ومربوط بمعرّف الراوتر.'''
        store_raw = load_settings(self.card_designs_path)
        store = store_raw if isinstance(store_raw, dict) else { }
        scopes_raw = store.get('scopes')
        scopes = { }
        store_changed = False
        settings_changed = False
        migration_scope_key = self._selected_router_card_design_scope_keys()[0]
        if isinstance(scopes_raw, dict):
            for scope_key, scope_raw in scopes_raw.items():
                if not isinstance(scope_raw, dict):
                    store_changed = True
                    continue
                normalized_scope = self._normalize_card_design_scope_store(scope_raw)
                scopes[str(scope_key)] = normalized_scope
                if not normalized_scope != scope_raw and str(scope_key) != scope_key:
                    continue
                store_changed = True
    # WARNING: Decompyle incomplete

    
    def list_card_designs(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        scope = self._ensure_card_design_scope(resolved_scope_keys)
        designs = scope.get('designs') if isinstance(scope.get('designs'), dict) else { }
    # WARNING: Decompyle incomplete

    
    def get_card_design(self = None, name = None, *, plan_id, scope_keys):
        pass
    # WARNING: Decompyle incomplete

    
    def _card_design_draft_key(self = None, name = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        if not name:
            name
        return f'''{str(resolved_scope_keys[0] if resolved_scope_keys else 'global')}::{str('').strip()}'''

    
    def _card_design_scope_key(self = None, scope_keys = None):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        if resolved_scope_keys:
            return str(resolved_scope_keys[0])
        return None(str)

    
    def _iter_card_design_scope_drafts(self = None, *, scope_keys):
        prefix = f'''{self._card_design_scope_key(scope_keys)}::'''
        drafts = []
        for draft_key, draft in self._card_design_drafts.items():
            if not draft_key.startswith(prefix):
                continue
            if not isinstance(draft, dict):
                continue
            if not draft_key[len(prefix):]:
                draft_key[len(prefix):]
            name = str('').strip()
            if not name:
                continue
            drafts.append((name, draft))
        return drafts

    
    def _card_design_from_scope(self = None, name = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        scope = self._ensure_card_design_scope(resolved_scope_keys)
        designs = scope.get('designs') if isinstance(scope.get('designs'), dict) else { }
        raw = designs.get(str(name))
        if isinstance(raw, dict):
            return raw

    _normalize_card_design_name_key = (lambda name = None: if not name:
namestr('').strip().lower())()
    
    def card_design_name_exists(self = None, name = None, *, exclude_name):
        target = self._normalize_card_design_name_key(name)
        if not target:
            return False
        excluded = self._normalize_card_design_name_key(exclude_name)
        scope = self._ensure_card_design_scope(self._selected_router_card_design_scope_keys())
        designs = scope.get('designs') if isinstance(scope.get('designs'), dict) else { }
        for existing_name in designs.keys():
            existing_key = self._normalize_card_design_name_key(str(existing_name))
            if not existing_key == target:
                continue
            if not existing_key != excluded:
                continue
            designs.keys()
            return True
        return False

    
    def get_card_design_draft(self = None, name = None):
        raw = self._card_design_drafts.get(self._card_design_draft_key(name))
        if isinstance(raw, dict):
            return raw

    
    def set_card_design_draft(self = None, *, name, design):
        if not name:
            name
        key = str('').strip()
        if not key:
            return None
        draft_key = self._card_design_draft_key(key)
        if isinstance(design, dict):
            self._card_design_drafts[draft_key] = copy.deepcopy(design)
            return None
        self._card_design_drafts.pop(draft_key, None)

    
    def clear_card_design_draft(self = None, name = None, *, scope_keys):
        pass
    # WARNING: Decompyle incomplete

    
    def _snapshot_plan_card_design_scope_map(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        scope_map = self._ensure_plan_card_design_scope_map(self._selected_router_card_design_scope_keys(), create = False)
    # WARNING: Decompyle incomplete

    
    def ensure_card_design_exit_snapshot(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        scope_key = self._card_design_scope_key(resolved_scope_keys)
        snapshots = self._card_design_exit_snapshots if isinstance(getattr(self, '_card_design_exit_snapshots', None), dict) else { }
        if scope_key in snapshots:
            self._card_design_exit_snapshots = snapshots
            return None
        snapshots[scope_key] = {
            'selected': self._selected_card_design_name_for_scope(resolved_scope_keys),
            'plan_map': self._snapshot_plan_card_design_scope_map(scope_keys = resolved_scope_keys) }
        self._card_design_exit_snapshots = snapshots

    
    def refresh_card_design_exit_snapshot(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        scope_key = self._card_design_scope_key(resolved_scope_keys)
        snapshots = self._card_design_exit_snapshots if isinstance(getattr(self, '_card_design_exit_snapshots', None), dict) else { }
        snapshots[scope_key] = {
            'selected': self._selected_card_design_name_for_scope(resolved_scope_keys),
            'plan_map': self._snapshot_plan_card_design_scope_map(scope_keys = resolved_scope_keys) }
        self._card_design_exit_snapshots = snapshots

    
    def clear_card_design_exit_snapshot(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        scope_key = self._card_design_scope_key(resolved_scope_keys)
        snapshots = self._card_design_exit_snapshots if isinstance(getattr(self, '_card_design_exit_snapshots', None), dict) else { }
        snapshots.pop(scope_key, None)
        self._card_design_exit_snapshots = snapshots

    
    def activate_card_designs_view(self = None):
        self._cancel_card_designs_view_tasks()
        if not getattr(self, '_card_designs_view_epoch', 0):
            getattr(self, '_card_designs_view_epoch', 0)
        epoch = int(0) + 1
        self._card_designs_view_epoch = epoch
        return epoch

    
    def track_card_designs_view_task(self = None, epoch = None, handle = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _cancel_card_designs_view_tasks(self = None):
        tasks = getattr(self, '_card_designs_view_tasks', None)
        if not isinstance(tasks, set):
            self._card_designs_view_tasks = set()
            return None
        pending = tuple(tasks)
        tasks.clear()
        for handle in pending:
            suppress(Exception)
            if callable(getattr(handle, 'done', None)) and handle.done():
                None(None, None)
                continue
            handle.cancel()
            None(None, None)
        return None
        with None:
            if not None:
                pass
        continue

    
    def is_card_designs_view_active(self = None, epoch = None):
        if not getattr(self.state, 'screen', ''):
            getattr(self.state, 'screen', '')
        if str('').strip().lower() != 'main':
            return False
        if not getattr(self.state, 'nav_index', 0):
            getattr(self.state, 'nav_index', 0)
        if int(0) != 4:
            return False
        if bool(getattr(self, '_card_design_exit_dialog_open', False)):
            return False
        if bool(getattr(self, '_card_designs_exit_in_progress', False)):
            return False
    # WARNING: Decompyle incomplete

    
    def _deactivate_card_designs_view(self = None):
        if not getattr(self, '_card_designs_view_epoch', 0):
            getattr(self, '_card_designs_view_epoch', 0)
        self._card_designs_view_epoch = int(0) + 1
        self._cancel_card_designs_view_tasks()
        self._card_designs_refresh = None
        self._card_designs_load_token = None
        if self.is_android_platform():
            self._prepare_android_views_for_rebuild()
            return None

    
    def has_pending_card_design_exit_changes(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        if self.has_unsaved_card_design_drafts(scope_keys = resolved_scope_keys):
            return True
        scope_key = self._card_design_scope_key(resolved_scope_keys)
        snapshots = self._card_design_exit_snapshots if isinstance(getattr(self, '_card_design_exit_snapshots', None), dict) else { }
        snapshot = snapshots.get(scope_key)
        if not isinstance(snapshot, dict):
            return False
        if not snapshot.get('selected'):
            snapshot.get('selected')
        if str('') != self._selected_card_design_name_for_scope(resolved_scope_keys):
            return True
        snapshot_plan_map = snapshot.get('plan_map')
        if not snapshot_plan_map:
            snapshot_plan_map
    # WARNING: Decompyle incomplete

    
    def has_unsaved_card_design_drafts(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        for name, draft in self._iter_card_design_scope_drafts(scope_keys = resolved_scope_keys):
            stored = self._card_design_from_scope(name, scope_keys = resolved_scope_keys)
            if not isinstance(stored, dict) and stored != draft:
                continue
            self._iter_card_design_scope_drafts(scope_keys = resolved_scope_keys)
            return True
        return False

    
    def discard_card_design_scope_drafts(self = None, *, scope_keys):
        prefix = f'''{self._card_design_scope_key(scope_keys)}::'''
    # WARNING: Decompyle incomplete

    
    def discard_card_design_exit_changes(self = None, *, scope_keys):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        scope_key = self._card_design_scope_key(resolved_scope_keys)
        snapshots = self._card_design_exit_snapshots if isinstance(getattr(self, '_card_design_exit_snapshots', None), dict) else { }
        snapshot = snapshots.get(scope_key)
        self.discard_card_design_scope_drafts(scope_keys = resolved_scope_keys)
        if not isinstance(snapshot, dict):
            self._card_design_exit_snapshots = snapshots
            return None
        selected_changed = False
        plan_map_changed = False
        if not snapshot.get('selected'):
            snapshot.get('selected')
        selected_name = str('').strip()
        if not snapshot.get('plan_map'):
            snapshot.get('plan_map')
    # WARNING: Decompyle incomplete

    
    def save_card_design_scope_drafts(self = None, *, scope_keys):
        pass
    # WARNING: Decompyle incomplete

    
    def commit_card_design_exit_changes(self = None, *, scope_keys, apply_current_to_all):
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._selected_router_card_design_scope_keys()
        selected_name = self._selected_card_design_name_for_scope(resolved_scope_keys)
        current_design = self._card_design_drafts.get(self._card_design_draft_key(selected_name, scope_keys = resolved_scope_keys))
        if not isinstance(current_design, dict):
            current_design = self._card_design_from_scope(selected_name, scope_keys = resolved_scope_keys)
        current_design = copy.deepcopy(current_design) if isinstance(current_design, dict) else None
        self.save_card_design_scope_drafts(scope_keys = resolved_scope_keys)
        if apply_current_to_all and selected_name and isinstance(current_design, dict):
            scope = self._ensure_card_design_scope(resolved_scope_keys)
            designs = dict(scope.get('designs')) if isinstance(scope.get('designs'), dict) else { }
            for target_name, target_design in list(designs.items()):
                if str(target_name) == str(selected_name):
                    continue
                merged = copy.deepcopy(current_design)
                target_background = copy.deepcopy(target_design.get('background')) if isinstance(target_design, dict) else None
                designs[str(target_name)] = merged
            scope['designs'] = designs
            store = self._card_designs_store if isinstance(self._card_designs_store, dict) else { }
            scopes = dict(store.get('scopes')) if isinstance(store.get('scopes'), dict) else { }
            scopes[self._card_design_scope_key(resolved_scope_keys)] = scope
            store['version'] = 2
            store['scopes'] = scopes
            self._card_designs_store = store
        payload = self._card_designs_store if isinstance(self._card_designs_store, dict) else { }
        save_settings(self.card_designs_path, payload)
        self._card_designs_store_save_pending = False
        self._plan_card_design_map_save_pending = False
        self.save_settings()

    
    def _page_has_open_dialog(self = None):
        '''منع تكديس حارس التصاميم فوق أي حوار مفتوح في Flet.'''
        dialog_stack = getattr(self.page, '_dialogs', None)
        controls = getattr(dialog_stack, 'controls', None)
        if isinstance(controls, list) and (lambda .0: pass# WARNING: Decompyle incomplete
)(controls()):
            return True
        legacy_dialog = getattr(self.page, 'dialog', None)
        if legacy_dialog is not None:
            legacy_dialog is not None
        return bool(getattr(legacy_dialog, 'open', False))

    
    def _confirm_card_designs_exit_if_needed(self = None, *, on_continue):
        pass
    # WARNING: Decompyle incomplete

    
    def selected_card_design_name(self = None):
        return self._selected_card_design_name_for_scope(self._selected_router_card_design_scope_keys())

    
    def set_selected_card_design(self = None, name = None):
        scope_keys = self._selected_router_card_design_scope_keys()
        scope = self._ensure_card_design_scope(scope_keys)
        designs = scope.get('designs') if isinstance(scope.get('designs'), dict) else { }
        name = str(name)
        if name not in designs:
            return None
        if not scope.get('selected'):
            scope.get('selected')
        if str('') == name:
            return None
        scope['selected'] = name
        store = self._card_designs_store if isinstance(self._card_designs_store, dict) else { }
        scopes = dict(store.get('scopes')) if isinstance(store.get('scopes'), dict) else { }
        scopes[str(scope_keys[0])] = scope
        store['version'] = 2
        store['scopes'] = scopes
        self._card_designs_store = store
        self.apply_selected_card_design()
        self._schedule_card_designs_store_save()

    
    def save_card_design(self = None, name = None, design = None, *, select, allow_replace, scope_keys):
        pass
    # WARNING: Decompyle incomplete

    
    def delete_card_design(self = None, name = None):
        scope_keys = self._selected_router_card_design_scope_keys()
        scope = self._ensure_card_design_scope(scope_keys)
        designs = scope.get('designs') if isinstance(scope.get('designs'), dict) else { }
        if name not in designs:
            return None
        designs.pop(name, None)
        self.clear_card_design_draft(name)
        if not designs:
            designs['Default_Design'] = ReportlabCardRenderer.default_design_dict()
        selected = scope.get('selected')
        if selected == name or selected not in designs:
            scope['selected'] = next(iter(designs.keys()))
        scope['designs'] = designs
        store = self._card_designs_store if isinstance(self._card_designs_store, dict) else { }
        scopes = dict(store.get('scopes')) if isinstance(store.get('scopes'), dict) else { }
        scopes[str(scope_keys[0])] = scope
        store['version'] = 2
        store['scopes'] = scopes
        self._card_designs_store = store
        save_settings(self.card_designs_path, self._card_designs_store)
        self._ensure_plan_card_design_scope_map(scope_keys, create = False)
        self._remove_plan_card_design_links(design_name = name, scope_keys = scope_keys)
        self.apply_selected_card_design()

    
    def apply_selected_card_design(self = None):
        '''تطبيق القالب المحدد حالياً على مولّد PDF.'''
        name = self.selected_card_design_name()
        design = self.get_card_design(name)
        if isinstance(self.renderer, ReportlabCardRenderer):
            self.configure_pdf_renderer(self.renderer)
            self.renderer.apply_design(design)
            return None

    
    def get_plan_card_design_name(self = None, plan_id = None):
        '''إرجاع اسم القالب المرتبط بباقة محددة (إن وجد).'''
        scope_map = self._ensure_plan_card_design_scope_map(self._plan_card_design_scope_keys(plan_id = plan_id), create = False)
        name = scope_map.get(str(plan_id))
    # WARNING: Decompyle incomplete

    
    def current_plan_card_design_map(self = None):
        '''إرجاع روابط الباقات بالقوالب داخل نطاق الراوتر الحالي فقط.'''
        return self._ensure_plan_card_design_scope_map(self._selected_router_card_design_scope_keys(), create = False)

    
    def set_plan_card_design(self = None, *, plan_id, design_name, scope_keys):
        '''ربط باقة بقالب تصميم.'''
        design_name = str(design_name)
        if not scope_keys:
            scope_keys
        resolved_scope_keys = self._plan_card_design_scope_keys(plan_id = plan_id)
        if not isinstance(self._card_design_from_scope(design_name, scope_keys = resolved_scope_keys), dict):
            return None
        scope_map = self._ensure_plan_card_design_scope_map(resolved_scope_keys, create = True)
        if not scope_map.get(str(plan_id)):
            scope_map.get(str(plan_id))
        if str('') == design_name:
            return None
        scope_map[str(plan_id)] = design_name
        self._save_current_plan_card_design_scope_map(resolved_scope_keys, scope_map)

    
    def _ensure_usermanager_plan_design_templates(self = None, *, router_id):
        '''إنشاء قوالب باسم باقات اليوزرمنجر وربط كل باقة بقالبها بدون استبدال تخصيصات المستخدم.'''
        pass
    # WARNING: Decompyle incomplete

    
    def apply_card_design_for_plan(self = None, plan_id = None):
        '''تطبيق قالب مرتبط بباقة (مع fallback للقالب المحدد حالياً).'''
        linked_name = self.get_plan_card_design_name(plan_id)
        design = self.get_card_design(linked_name, plan_id = plan_id) if linked_name else None
        if not isinstance(design, dict):
            design = self.get_card_design(self._selected_card_design_name_for_scope(self._plan_card_design_scope_keys(plan_id = plan_id)), plan_id = plan_id)
        if isinstance(self.renderer, ReportlabCardRenderer):
            self.configure_pdf_renderer(self.renderer)
            self.renderer.apply_design(design)
            return None


__all__ = [
    'CardDesignsControllerMixin']
