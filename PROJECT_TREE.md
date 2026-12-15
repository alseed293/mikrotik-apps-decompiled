# شجرة مشروع MKCards — حسب الوحدات المُستعادة


## `mkcards`
- `android_security_bridge.py`
- `app_monitor.py`
- `config.py`
- `logging_setup.py`
- `protected_imports.py`
- `runtime_bootstrap.py`
- `security.py`
- `security_guard.py`
- `security_runtime.py`
- `startup_diagnostics.py`
- `windows_bundle_integrity.py`
- `windows_opaque_imports.py`

## `mkcards.application`
- `change_batch_passwords.py`
- `change_batch_username_edges.py`
- `expired_um_delete.py`
- `platform_document_service.py`
- `platform_security_service.py`
- `provision_batch.py`
- `render_batch_pdf.py`

## `mkcards.client_integration`
- `client_file_transport.py`
- `cloud_file_transport.py`
- `config.py`

## `mkcards.core`
- `runtime.py`

## `mkcards.domain`
- `entities.py`
- `enums.py`

## `mkcards.infra`
- `access_policy.py`
- `android_app_updater.py`
- `android_background_operation.py`
- `android_biometric.py`
- `android_persistent_export.py`
- `app_updates.py`
- `client_api_access.py`
- `cloud_device_relay.py`
- `customer_device_identity.py`
- `customer_hardware_binding.py`
- `free_quota_ledger.py`
- `mikrotik.py`
- `platform_device.py`
- `platform_document.py`
- `platform_link.py`
- `platform_security.py`
- `text_encoding.py`
- `urgent_card_access.py`
- `windows_app_updater.py`

## `mkcards.infra.mikrotik`
- `cloud_hotspot_pages.py`
- `cloud_router_config.py`
- `hotspot_login.py`
- `hotspot_maintenance.py`
- `hotspot_page_manager.py`
- `hotspot_plan_sync.py`
- `hotspot_user_sync.py`
- `hotspot_wallet_feature.py`
- `manual_ping.py`
- `netwatch_devices.py`
- `netwatch_telegram.py`
- `radius_config.py`
- `routeros_api.py`
- `routeros_version.py`
- `temporary_ftp_firewall.py`
- `user_manager_v6.py`
- `user_manger_v7.py`
- `usermanager_api_expiry.py`
- `usermanager_capabilities.py`
- `usermanager_compat.py`
- `usermanager_incremental.py`
- `usermanager_profiles.py`
- `usermanager_strategies.py`
- `usermanager_v6_snapshot.py`
- `usermanager_v7_snapshot.py`

## `mkcards.infra.mikrotik.backends`
- `factory.py`
- `hotspot_local.py`
- `usermanager.py`

## `mkcards.infra.printing`
- `system_printer.py`

## `mkcards.infra.rendering`
- `_protected_layout_py.py`
- `card_image_processing.py`
- `pdf_output_preferences.py`
- `preview_image_source.py`
- `protected_layout.py`
- `protected_render_payload.py`
- `reportlab_renderer.py`

## `mkcards.infra.storage`
- `cloud_router_profiles.py`
- `db.py`
- `local_backup.py`
- `models.py`
- `repositories.py`
- `secret_store.py`
- `secure_db.py`
- `token_store.py`
- `um_accounting_ledger.py`
- `uow.py`
- `urgent_cards.py`

## `mkcards.infra.subscriptions`
- `access.py`

## `mkcards.native`
- `loader_bridge.py`

## `mkcards.ports`
- `platform_device.py`
- `platform_document.py`
- `platform_link.py`
- `platform_security.py`
- `printer.py`
- `renderer.py`
- `repositories.py`
- `voucher_backend.py`

## `mkcards.security`
- `crypto.py`
- `guard_risk.py`
- `guard_runtime.py`
- `guard_service.py`

## `mkcards.security_bridge`
- `protected_payload_local_share.py`
- `runtime_profile_embedded.py`
- `windows_build_identity.py`

## `mkcards.trust`
- `module_gate.py`
- `orchestrator.py`
- `remote_trust.py`

## `mkcards.ui_flet`
- `accounting_snapshot.py`
- `app.py`
- `app_update_prompt.py`
- `batches_presenter.py`
- `business_feature_controls.py`
- `button_loading.py`
- `controller.py`
- `controller_pages.py`
- `country_dialing.py`
- `dashboard_announcement.py`
- `dashboard_snapshot.py`
- `dialogs.py`
- `dialogs_batch_password_mode.py`
- `dialogs_batch_username_edges.py`
- `dialogs_create_batch.py`
- `dialogs_hotspot_consumption_limits.py`
- `dialogs_missing_um_cards.py`
- `dialogs_plan.py`
- `dialogs_router.py`
- `dialogs_router_reboot.py`
- `dialogs_selected_um_repairs.py`
- `dialogs_single_card_service.py`
- `i18n.py`
- `layout_diagnostics.py`
- `navigation.py`
- `navigation_logger.py`
- `netwatch_aliases.py`
- `netwatch_browser.py`
- `netwatch_contact.py`
- `netwatch_inventory.py`
- `netwatch_neighbor_entry.py`
- `netwatch_vlan_report.py`
- `page_update_batch.py`
- `reference_data.py`
- `searchable_selection.py`
- `settings_store.py`
- `startup_bootstrap.py`
- `state.py`
- `um_sync_policy.py`
- `wallet_theme.py`

## `mkcards.ui_flet.views`
- `accounting.py`
- `batches.py`
- `customer_entry.py`
- `dashboard_content.py`
- `dashboard_sections.py`
- `excel_voucher_import.py`
- `expenses.py`
- `hotspot_accounting.py`
- `hotspot_actives.py`
- `hotspot_add_cards.py`
- `hotspot_pages.py`
- `hotspot_reports.py`
- `hotspot_system.py`
- `hotspot_tabs.py`
- `login_sections.py`
- `main.py`
- `pagination_controls.py`
- `plans.py`
- `runtime_security_blocked.py`
- `security_lock.py`
- `settings.py`
- `settings_tabs.py`
- `splash.py`
- `urgent_cards.py`
- `usermanager_activation_tracking.py`
- `usermanager_add_cards.py`
- `usermanager_advanced.py`
- `usermanager_device_reports.py`
- `usermanager_ip_bindings.py`
- `usermanager_reports.py`
- `usermanager_system.py`
- `usermanager_tabs.py`

## `mkcards.ui_flet.views.dashboard_sections`
- `mikrotik_management.py`
- `router_panel.py`

## `mkcards.ui_flet.views.expenses_sections`
- `page.py`

## `mkcards.ui_flet.views.hotspot_add_cards`
- `constants.py`

## `_unresolved` (120 وحدة)
وحدات لم يُستدل على مسارها من الترجمة أو الاستيراد (أسماؤها بصمة md5 من الشيفرة الأصلية).