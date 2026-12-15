# Source Generated with Decompyle++
# File: e1218843da3e21fbf28ad990.pyc (Python 3.12)


try:
    from mikrocards_client_api import MikroCardsClientAPI
    
    def existing_customer_flow():
        api = MikroCardsClientAPI('http://127.0.0.1:8000')
        response = api.check_account(raw_identifier = 'SER123', app_version = '2.0.0', client_device_name = 'Windows Client')
        print('existing_customer_flow', response)
        if not response.get('allowed'):
            return None
        session_token = response['session_token']
        print('heartbeat', api.heartbeat(session_token))
        print('logout', api.logout(session_token))

    
    def first_login_trial_flow():
        api = MikroCardsClientAPI('http://127.0.0.1:8000')
        response = api.login_existing_or_register_trial(device_type = 'mikrotik', raw_identifier = 'SER-NEW-001', customer_name = 'عميل جديد', customer_phone = '0500000000', app_version = '2.0.0', client_device_name = 'Windows Client')
        print('first_login_trial_flow', response)
        if not response.get('allowed'):
            return None
        session_token = response['session_token']
        print('heartbeat', api.heartbeat(session_token))
        print('logout', api.logout(session_token))

    if __name__ == '__main__':
        existing_customer_flow()
        first_login_trial_flow()
        return None
    return None
except ImportError:
    from mikrocards_client_api import MikroCardsClientAPI
    continue

