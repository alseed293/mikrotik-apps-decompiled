# Source Generated with Decompyle++
# File: constants.pyc (Python 3.12)

'''ثوابت مشتركة لواجهة Hotspot/Add Cards.'''
_DIGITS_ALPHABET = '0123456789'
_UPPERCASE_LETTERS_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ'

def build_generation_alphabet(charset = None, letter_case = None):
    '''Return the safe alphabet selected by the Add Cards pattern controls.'''
    if not charset:
        charset
    normalized_charset = str('alnum').strip().lower()
    if not letter_case:
        letter_case
    normalized_case = str('upper').strip().lower()
    letters = _UPPERCASE_LETTERS_ALPHABET
    if normalized_case == 'lower':
        letters = letters.lower()
    if normalized_charset == 'digits':
        return _DIGITS_ALPHABET
    if None == 'letters':
        return letters
    return f'''{None}{_DIGITS_ALPHABET}'''

_FIELD_HEIGHT = 44
_DESKTOP_LABELED_FIELD_HEIGHT = 56
_ICON_BTN_SIZE = 28
_ICON_SIZE = 14
