# Source Generated with Decompyle++
# File: 130384d5d027aefa9ea8fde9.pyc (Python 3.12)

'''
تكامل ميكروتك (RouterOS).

يوفر جلسة RouterOS API وملحقات داعمة (مثل إعداد RADIUS للهوتسبوت).
'''
__all__ = [
    'RouterOsApiSession']

def __getattr__(name = None):
    if name == 'RouterOsApiSession':
        RouterOsApiSession = RouterOsApiSession
        import mkcards.infra.mikrotik.routeros_api
        return RouterOsApiSession
    raise None(name)

