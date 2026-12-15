# Source Generated with Decompyle++
# File: app_monitor.pyc (Python 3.12)

import time
import logging
import traceback
import functools
import inspect
import threading
import os
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG_FILE_PATH = os.path.join(PROJECT_ROOT, 'flet_monitor.log')
monitor_logger = logging.getLogger('flet_monitor')
monitor_logger.setLevel(logging.INFO)

def _remove_stale_monitor_log():
    
    try:
        if os.path.exists(LOG_FILE_PATH):
            os.remove(LOG_FILE_PATH)
            return None
        return None
    except Exception:
        return None


_remove_stale_monitor_log()
if not monitor_logger.handlers:
    monitor_logger.addHandler(logging.NullHandler())

class AppMonitor:
    
    def __init__(self):
        self.active_loadings = { }
        self.last_action = 'none'
        self.last_route = 'none'
        self.lock = threading.Lock()
        self.watchdog_thread = threading.Thread(target = self._watchdog_loop, daemon = True)
        self.watchdog_thread.start()

    
    def set_last_route(self, route):
        self.lock
        self.last_route = route
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def log_route_change(self, route):
        self.set_last_route(route)
        msg = f'''ROUTE_CHANGE | route: {route} | time: {time.strftime('%Y-%m-%d %H:%M:%S')}'''
        monitor_logger.info(msg)

    
    def track_click(self, action_name):
        pass
    # WARNING: Decompyle incomplete

    
    def loading_start(self, name):
        self.lock
        now = time.monotonic()
        self.active_loadings[name] = {
            'start_time': now,
            'route': self.last_route,
            'last_action': self.last_action,
            'alerted': False }
        msg = f'''LOADING_START | name: {name} | route: {self.last_route} | last_action: {self.last_action}'''
        monitor_logger.info(msg)
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def loading_end(self, name):
        self.lock
        if name in self.active_loadings:
            duration = time.monotonic() - self.active_loadings[name]['start_time']
            del self.active_loadings[name]
            msg = f'''LOADING_END | name: {name} | duration: {duration:.4f}s'''
            monitor_logger.info(msg)
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def check_loading_timeout(self):
        self.lock
        now = time.monotonic()
        for name, data in list(self.active_loadings.items()):
            elapsed = now - data['start_time']
            if not elapsed > 8:
                continue
            if data['alerted']:
                continue
            data['alerted'] = True
            msg = f'''LOADING_SLOW_WARNING | name: {name} | duration: {elapsed:.2f}s | route: {data['route']} | last_action: {data['last_action']}'''
            monitor_logger.warning(msg)
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _watchdog_loop(self):
        time.sleep(2)
        
        try:
            self.check_loading_timeout()
            continue
        except Exception:
            continue



monitor = AppMonitor()
