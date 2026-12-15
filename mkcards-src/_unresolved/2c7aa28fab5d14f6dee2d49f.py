# Source Generated with Decompyle++
# File: 2c7aa28fab5d14f6dee2d49f.pyc (Python 3.12)

'''قسم حالة الراوتر داخل لوحة التحكم.'''
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable
import flet as ft
from base import DashboardThemeCtx, build_detail_card, build_router_info_item
RouterPanelState = <NODE:12>()

def build_router_info_panel(ctx = None, *, state, on_refresh, on_manage_routers, on_create_cloud):
    desktop_lg_media = ctx.ctrl.is_large_desktop_view(1280)
    if not state.selected_router_name:
        prompt_icon = ft.Container(width = 34 if ctx.narrow_view else 38, height = 34 if ctx.narrow_view else 38, border_radius = 11 if ctx.narrow_view else 12, bgcolor = ft.Colors.with_opacity(0.13 if ctx.dark_theme else 0.08, ctx.tone_blue), alignment = ft.Alignment.CENTER, content = ft.Icon(ft.Icons.ROUTER, color = ctx.tone_blue, size = 16 if ctx.narrow_view else 18))
        prompt_texts = ft.Column(controls = [
            ft.Text(ctx.ctrl.t('router_info_select_router'), size = 12 if ctx.narrow_view else 13, weight = ft.FontWeight.W_800, color = ctx.text_primary, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT),
            ft.Text(ctx.ctrl.t('dashboard_manage_routers'), size = 10 if ctx.narrow_view else 11, color = ctx.text_secondary, weight = ft.FontWeight.W_500, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT)], spacing = 3, tight = True, expand = True, horizontal_alignment = ft.CrossAxisAlignment.END if ctx.is_rtl else ft.CrossAxisAlignment.START)
        prompt_button = ft.OutlinedButton(content = ft.Text(ctx.ctrl.t('dashboard_manage_routers')), icon = ft.Icons.ROUTER, on_click = on_manage_routers, style = ft.ButtonStyle(shape = ft.RoundedRectangleBorder(radius = 10), side = ft.BorderSide(width = 1, color = ft.Colors.with_opacity(0.42 if ctx.dark_theme else 0.24, ctx.tone_blue)), padding = ft.Padding.symmetric(horizontal = 10, vertical = 7)))
        prompt_row_controls = [
            prompt_icon,
            prompt_texts,
            prompt_button]
        if ctx.is_rtl:
            prompt_row_controls = list(reversed(prompt_row_controls))
        if ctx.narrow_view:
            prompt_content = ft.Column(controls = [
                ft.Row(controls = [
                    prompt_icon,
                    prompt_texts] if not ctx.is_rtl else [
                    prompt_texts,
                    prompt_icon], spacing = 10, vertical_alignment = ft.CrossAxisAlignment.CENTER),
                ft.Container(alignment = ft.Alignment.CENTER, content = prompt_button)], spacing = 10, tight = True)
        else:
            prompt_content = ft.Row(controls = prompt_row_controls, spacing = 10, vertical_alignment = ft.CrossAxisAlignment.CENTER)
        router_info_body = ft.Container(padding = max(6, ctx.panel_padding - 1), border_radius = 14 if ctx.narrow_view else 16, bgcolor = ctx.router_panel_card_bg, border = ft.Border.all(1, ctx.panel_border_color), content = ft.Column(controls = [
            prompt_content], spacing = 6, tight = True))
    elif ctx.dark_theme:
        pass
    
    refresh_btn = ft.Icons.REFRESH(icon = ctx.ctrl.t('refresh'), tooltip = 18, icon_size = 44, width = 44, height = state.router_status_tone, icon_color = None, on_click = on_refresh)
    status_chip = ft.Container(padding = ft.Padding.symmetric(horizontal = 7, vertical = 4), border_radius = 999, bgcolor = ft.Colors.with_opacity(0.14 if ctx.dark_theme else 0.1, state.router_status_tone), border = ft.Border.all(1, ft.Colors.with_opacity(0.24 if ctx.dark_theme else 0.18, state.router_status_tone)), content = ft.Row(controls = [
        ft.Icon(state.router_status_icon, color = state.router_status_tone, size = 14 if ctx.narrow_view else 15),
        ft.Text(state.router_status_text, size = 10 if ctx.narrow_view else 11, color = state.router_status_tone, weight = ft.FontWeight.W_700, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS)], spacing = 6, tight = True))
    if ctx.is_rtl:
        status_chip.content.controls = list(reversed(status_chip.content.controls))
    cloud_button = ft.OutlinedButton(content = ft.Text(ctx.ctrl.t('cloud_create'), weight = ft.FontWeight.W_700), icon = ft.Icon(ft.Icons.CLOUD_ROUNDED, size = 18), height = 44, on_click = on_create_cloud, visible = on_create_cloud is not None, style = ft.ButtonStyle(shape = ft.RoundedRectangleBorder(radius = 10), side = ft.BorderSide(width = 1, color = ft.Colors.with_opacity(0.42 if ctx.dark_theme else 0.24, ctx.tone_blue)), padding = ft.Padding.symmetric(horizontal = 14, vertical = 8)))
    summary_card = ft.Container(padding = max(5, ctx.panel_padding - 3), border_radius = 12 if ctx.narrow_view else 14, bgcolor = ctx.router_panel_card_bg, border = ft.Border.all(1, ctx.panel_border_color), content = ft.Column(controls = [
        ft.Row(controls = [
            ft.Container(width = 32 if ctx.narrow_view else 36, height = 32 if ctx.narrow_view else 36, border_radius = 11 if ctx.narrow_view else 12, bgcolor = ft.Colors.with_opacity(0.13 if ctx.dark_theme else 0.09, ctx.tone_primary), alignment = ft.Alignment.CENTER, content = ft.Icon(ft.Icons.ROUTER, color = ctx.tone_primary, size = 16 if ctx.narrow_view else 18)),
            ft.Column(controls = [
                ft.Text(state.selected_router_name, size = 14 if ctx.narrow_view else 15, weight = ft.FontWeight.W_800, color = ctx.text_primary, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT),
                ft.Text(state.router_type_value, size = 10 if ctx.narrow_view else 11, color = ctx.text_secondary, weight = ft.FontWeight.W_500, max_lines = 1, overflow = ft.TextOverflow.ELLIPSIS, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT)], spacing = 3, tight = True, expand = True, horizontal_alignment = ft.CrossAxisAlignment.END if ctx.is_rtl else ft.CrossAxisAlignment.START),
            refresh_btn], spacing = 7, vertical_alignment = ft.CrossAxisAlignment.CENTER),
        status_chip,
        ft.Container(alignment = ft.Alignment.CENTER_RIGHT if ctx.is_rtl else ft.Alignment.CENTER_LEFT, content = cloud_button),
        ft.ResponsiveRow(controls = [
            build_detail_card(ctx, ctx.ctrl.t('dashboard_host'), state.host_value, icon = ft.Icons.LAN, tone = ctx.tone_blue),
            build_detail_card(ctx, ctx.ctrl.t('dashboard_identity'), state.identity_value, icon = ft.Icons.BADGE, tone = ctx.tone_primary, note = ctx.ctrl.t('dashboard_last_update') + f''': {state.last_update_value}'''),
            build_detail_card(ctx, ctx.ctrl.t('router_version'), state.version_value, icon = ft.Icons.UPDATE, tone = ctx.tone_blue),
            build_detail_card(ctx, ctx.ctrl.t('dashboard_uptime'), state.uptime_value, icon = ft.Icons.SCHEDULE, tone = ctx.tone_green),
            build_detail_card(ctx, ctx.ctrl.t('dashboard_memory'), state.memory_value, icon = ft.Icons.MEMORY, tone = ctx.tone_gold, note = state.memory_note, progress_value = state.memory_progress)], spacing = 5 if ctx.narrow_view else 6, run_spacing = 5 if ctx.narrow_view else 6)], spacing = max(4, ctx.card_spacing - 3), tight = True))
    summary_card.col = {
        'xs': 12,
        'md': 6 }
    health_card = ft.Container(padding = max(5, ctx.panel_padding - 3), border_radius = 12 if ctx.narrow_view else 14, bgcolor = ctx.router_panel_card_bg, border = ft.Border.all(1, ctx.panel_border_color), content = ft.Column(controls = [
        ft.Text(ctx.ctrl.t('dashboard_router_health'), size = 13 if ctx.narrow_view else 14, weight = ft.FontWeight.W_800, color = ctx.text_primary, text_align = ft.TextAlign.RIGHT if ctx.is_rtl else ft.TextAlign.LEFT),
        ft.ResponsiveRow(controls = [
            build_router_info_item(ctx, ft.Icons.SETTINGS, ctx.ctrl.t('router_cpu'), state.cpu_value, tone = ctx.tone_primary),
            build_router_info_item(ctx, ft.Icons.INFO_OUTLINE, ctx.ctrl.t('router_temperature'), state.temperature_value, tone = ctx.tone_gold),
            build_router_info_item(ctx, ft.Icons.WIFI_TETHERING, ctx.ctrl.t('dashboard_active_users'), state.active_count_value, tone = ctx.tone_blue),
            build_router_info_item(ctx, ft.Icons.PEOPLE, ctx.ctrl.t('dashboard_usermanager_cards'), str(state.usermanager_cards_total), tone = ctx.tone_green),
            build_router_info_item(ctx, ft.Icons.WIFI, ctx.ctrl.t('dashboard_hotspot_cards'), str(state.hotspot_cards_total), tone = ctx.tone_gold),
            build_router_info_item(ctx, ft.Icons.LAYERS, ctx.ctrl.t('dashboard_plan_mix'), f'''{state.usermanager_plan_count} / {state.hotspot_plan_count}''', tone = ctx.tone_blue)], spacing = 5 if ctx.narrow_view else 6, run_spacing = 5 if ctx.narrow_view else 6)], spacing = max(4, ctx.card_spacing - 3), tight = True))
    health_card.col = {
        'xs': 12,
        'md': 6 }
    router_info_body = ft.ResponsiveRow(controls = [
        summary_card,
        health_card], spacing = 5 if ctx.narrow_view else 6, run_spacing = 5 if ctx.narrow_view else 6)
    return ft.Container(padding = 0, border_radius = 12 if ctx.narrow_view else 14, bgcolor = ft.Colors.TRANSPARENT, gradient = None, border = None, shadow = None, content = ft.Column(controls = [
        router_info_body], spacing = max(4, ctx.card_spacing - 2), tight = True))

