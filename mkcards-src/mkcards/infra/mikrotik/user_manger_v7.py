# Source Generated with Decompyle++
# File: user_manger_v7.pyc (Python 3.12)

'''
RouterOS v7 User Manager script builders.

v6 script builders live in user_manager_v6.py. Keep this module limited to v7
command shapes so legacy /tool user-manager behavior does not leak here.
'''
from __future__ import annotations

def _escape_routeros_string(value = None):
    return str(value).replace('\\', '\\\\').replace('"', '\\"').replace('\r', ' ').replace('\n', ' ').replace('\t', ' ')


def _join_script_lines(lines = None):
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(lines())


def _normalize_comment_mode(comment_mode = None):
    if not comment_mode:
        comment_mode
    mode = str('none').strip().lower()
    if mode in frozenset({'none', 'descr', 'comment'}):
        return mode


def build_add_users_script(*, customer, script_name, usernames_literal, passwords_literal, comments_literal, location, profile, comment_mode, delay_snippet, batch_size, batch_delay, include_customer, user_key, disabled, collect_ids, lookup_existing_on_missing_id):
    normalized_comment_mode = _normalize_comment_mode(comment_mode)
    _ = script_name
    
    def ros_quote(value = None):
        return value.replace('\\', '\\\\').replace('"', '\\"')

    if batch_size <= 0:
        batch_size = 20
    if not user_key:
        user_key
    normalized_user_key = str('name').strip().lower()
    if normalized_user_key not in frozenset({'name', 'username'}):
        normalized_user_key = 'name'
    command_parts = [
        '/user-manager user add']
    if not location:
        location
    safe_location = ros_quote(str('').strip())
    if include_customer and customer:
        command_parts.append(f'''customer="{ros_quote(customer)}"''')
    command_parts.extend([
        f'''{normalized_user_key}=$num''',
        'password=$pwd',
        f'''disabled={'yes' if disabled else 'no'}'''])
    if normalized_comment_mode == 'comment':
        command_parts.append('comment=$cmt')
    elif normalized_comment_mode == 'descr':
        command_parts.append('descr=$cmt')
    if safe_location:
        command_parts.append(f'''location="{safe_location}"''')
    add_command_body = ' '.join(command_parts)
    add_command = add_command_body + ';'
    clear_shared_by_name = ' :do { /user-manager user set [/user-manager user find where name=$num] shared-users=0; } on-error={ :do { /user-manager user set [/user-manager user find where username=$num] shared-users=0; } on-error={ :do { /user-manager user set [/user-manager user find where user=$num] shared-users=0; } on-error={}; }; };'
    delay_line = delay_snippet.strip()
    safe_script_name = _escape_routeros_string(script_name)
    collect_ids_add_command = f''' :local mkAddId ""; :do {{ :set mkAddId [{add_command_body}]; :set added ($added + 1); }} on-error={{ }}; :if ([:len $mkAddId] > 0) do={{ :do {{ /user-manager user set numbers=$mkAddId shared-users=0; }} on-error={{}}; :if ([:len $mkPairs] > 0) do={{ :set mkPairs ($mkPairs . ";"); }}; :set mkPairs ($mkPairs . $num . "=" . $mkAddId); }};'''
    if lookup_existing_on_missing_id:
        collect_ids_add_command += f''' :if ([:len $mkAddId] = 0) do={{ {clear_shared_by_name} }};'''
    lines = [
        f''':local users {usernames_literal};''',
        f''':local passwords {passwords_literal};''',
        f''':local comments {comments_literal};''',
        ':local total [:len $users];',
        ':local added 0;',
        ':local mkPairs "";' if collect_ids else '',
        ':local mkStep 0;',
        ':if ([:len $passwords] != $total) do={ :error "pw_mismatch"; };',
        ':if ([:len $comments] != $total) do={ :error "cmt_mismatch"; };',
        f''':local sid [/system script find name="{safe_script_name}"];''' if not collect_ids else '',
        ' :if ([:len $sid] > 0) do={ /system script remove $sid; };' if not collect_ids else '',
        ':for i from=0 to=($total - 1) do={',
        ' :local num [:pick $users $i];',
        ' :local pwd [:pick $passwords $i];',
        ' :local cmt [:pick $comments $i];',
        collect_ids_add_command if collect_ids else f''' :do {{ {add_command} :set added ($added + 1); }} on-error={{ }}; {clear_shared_by_name}''',
        f''' :if (($added > 0) && (($added % {batch_size}) = 0)) do={{ :delay {batch_delay}; }};''']
    if delay_line:
        lines.append(f''' {delay_line}''')
    lines.append('};')
    if collect_ids:
        lines.append(f''':do {{ /system script set [find name="{safe_script_name}"] comment=$mkPairs; }} on-error={{ }};''')
    return _join_script_lines(lines)


def build_activate_profiles_script(*, customer, profile, script_name, users_literal, delay_snippet, profile_only_first_enabled):
    safe_profile = _escape_routeros_string(profile)
    _ = (customer, script_name)
    lines = [
        f''':local users {users_literal};''',
        ':local total [:len $users];',
        ':local activated 0;',
        ':local mkStep 0;',
        ' :do { /user-manager user set numbers=$users disabled=no; } on-error={};' if profile_only_first_enabled else '',
        ':for i from=0 to=($total - 1) do={',
        ' :local num [:pick $users $i];',
        ' :do { /user-manager user set numbers=$num disabled=no; } on-error={ :do { /user-manager user set [/user-manager user find where name=$num] disabled=no; } on-error={ :do { /user-manager user set [/user-manager user find where username=$num] disabled=no; } on-error={ :do { /user-manager user set [/user-manager user find where user=$num] disabled=no; } on-error={}; }; }; };' if not profile_only_first_enabled else '']
    if profile_only_first_enabled:
        lines.append(f''' :do {{ /user-manager user-profile add user=$num profile="{safe_profile}"; :set activated ($activated + 1); }} on-error={{ :set activated ($activated + 1); }};''')
    else:
        lines.append(f''' :local pids [/user-manager user-profile find where user=$num and profile="{safe_profile}"];''')
        lines.append(f''' :if ([:len $pids] = 0) do={{ :do {{ /user-manager user-profile add user=$num profile="{safe_profile}"; }} on-error={{ }}; :set pids [/user-manager user-profile find where user=$num and profile="{safe_profile}"]; }};''')
        lines.append(' :foreach pid in=$pids do={ :do { /user-manager user-profile activate-user-profile numbers=$pid; :set activated ($activated + 1); } on-error={ :do { /user-manager user-profile activate-user-profile $pid; :set activated ($activated + 1); } on-error={}; }; };')
    delay_line = delay_snippet.strip()
    if delay_line:
        lines.append(f''' {delay_line}''')
    lines.append('};')
    return _join_script_lines(lines)


def build_delete_users_script(*, script_name, users_literal, delay_snippet):
    safe_script_name = _escape_routeros_string(script_name)
    delay_line = delay_snippet.strip()
    lines = [
        f''':local sid [/system script find name="{safe_script_name}"];''',
        ' :if ([:len $sid] > 0) do={ /system script remove $sid; };',
        f''':local users {users_literal};''',
        ':local total [:len $users];',
        ':local removed 0;',
        ':local mkStep 0;',
        ':for i from=0 to=($total - 1) do={',
        ' :local num [:pick $users $i];',
        ' :local ids [/user-manager user find where name=$num];',
        ' :local pids [/user-manager user-profile find where user=$num];',
        ' :foreach pid in=$pids do={ :do { /user-manager user-profile remove numbers=$pid; } on-error={ :do { /user-manager user-profile remove $pid; } on-error={}; }; };',
        ' :if ([:len $ids] > 0) do={',
        '  :foreach uid in=$ids do={',
        '   :local uidPids [/user-manager user-profile find where user=$uid];',
        '   :foreach pid in=$uidPids do={ :do { /user-manager user-profile remove numbers=$pid; } on-error={ :do { /user-manager user-profile remove $pid; } on-error={}; }; };',
        '  };',
        '  :do { /user-manager user remove $ids; :set removed ($removed + 1); } on-error={};',
        ' }']
    if delay_line:
        lines.append(f''' {delay_line}''')
    lines.append('};')
    return _join_script_lines(lines)

__all__ = [
    'build_activate_profiles_script',
    'build_add_users_script',
    'build_delete_users_script']
