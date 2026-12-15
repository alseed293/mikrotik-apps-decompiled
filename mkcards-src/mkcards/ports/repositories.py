# Source Generated with Decompyle++
# File: repositories.pyc (Python 3.12)

'''Import voucher credentials from Excel/CSV/text files into local batches.

The module deliberately keeps workbook parsing separate from persistence so the
UI can show a complete duplicate/validation preview before anything is written.
'''
from __future__ import annotations
import csv
import io
import json
import math
import re
import unicodedata
from dataclasses import dataclass, replace
from datetime import date, datetime, time, timezone
from enum import Enum
from itertools import chain
from pathlib import Path
from typing import Iterable, Mapping
from openpyxl import load_workbook
from openpyxl.cell.cell import Cell
from mkcards.domain.entities import Batch, Plan, Voucher
from mkcards.domain.enums import AuthMode, VoucherStatus
from mkcards.ports.repositories import BatchRepository, PlanRepository, RouterRepository, VoucherRepository

class ExcelCardType(Enum, str):
    '''Shape selected explicitly by the user before reading the workbook.'''
    EMPTY = 'EMPTY'
    SAME_AS_USERNAME = 'SAME_AS_USERNAME'
    RANDOM = 'RANDOM'
    FIXED = 'FIXED'

ExcelCredentialRow = <NODE:12>()
ExcelRowIssue = <NODE:12>()
ExcelUsernameRepair = <NODE:12>()
VoucherExcelRepairResult = <NODE:12>()
ParsedVoucherExcel = <NODE:12>()
VoucherExcelAnalysis = <NODE:12>()
MAX_CARDS_PER_IMPORTED_BATCH = 1000
MAX_EXTERNAL_UM_REPAIR_MISMATCHES = 20
ImportVoucherBatchRequest = <NODE:12>()
ImportVoucherBatchResult = <NODE:12>()
_ARABIC_DIACRITICS = re.compile('[\\u0610-\\u061a\\u064b-\\u065f\\u0670\\u06d6-\\u06ed]')
_HEADER_SEPARATORS = re.compile('[\\s_\\-./\\\\:()\\[\\]{}]+')
_ZERO_NUMBER_FORMAT = re.compile('0+')
_USERNAME_HEADERS = {
    'يوزر',
    'اليوزر',
    'اسميوزر',
    'المستخدم',
    'اسمالمستخدم',
    'user',
    'login',
    'account',
    'username',
    'loginname',
    'accountname'}
_PASSWORD_HEADERS = {
    'باسورد',
    'الباسورد',
    'كلمةالسر',
    'كلمهالسر',
    'رمزالمرور',
    'كلمةالمرور',
    'كلمهالمرور',
    'pwd',
    'pass',
    'passwd',
    'passcode',
    'password'}
_SUPPORTED_SUFFIXES = {
    '.xlsm',
    '.xlsx',
    '.csv',
    '.pdf',
    '.txt'}
_MAX_IMPORT_ROWS = 100000
MAX_AUTO_REPAIR_DUPLICATES = 20
_PDF_DIGIT_TRANSLATION = str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')
_PDF_CARD_NUMBER = re.compile('(?<![A-Za-z0-9])([0-9]{1,128})(?![A-Za-z0-9])')
_PDF_USERNAME_LABEL = re.compile('(?:user(?:\\s*name)?|login(?:\\s*name)?|account(?:\\s*name)?|voucher(?:\\s*(?:number|no\\.?))?|card(?:\\s*(?:number|no\\.?))?|اسم\\s*المستخدم|المستخدم|اليوزر|يوزر|رقم\\s*(?:الكرت|الكارت|البطاقة))\\s*[:#\\-]?\\s*([0-9]{1,128})(?![A-Za-z0-9])', re.IGNORECASE)
_PDF_REVERSED_USERNAME_LABEL = re.compile('(?<![A-Za-z0-9])([0-9]{1,128})\\s*[:#\\-]?\\s*(?:مدختسملا\\s*مسا|مدختسملا|رزويلا|رزوي|تركلا\\s*مقر|تراكلا\\s*مقر|ةقاطبلا\\s*مقر)')
_PDF_IGNORED_NUMBER_LABEL = re.compile('(?:pass(?:word|code)?|passwd|pwd|pin|price|cost|phone|tel(?:ephone)?|page|validity|duration|days?|hours?|minutes?|speed|كلمة\\s*المرور|كلمه\\s*المرور|كلمة\\s*السر|كلمه\\s*السر|باسورد|السعر|القيمة|القيمه|الهاتف|التلفون|الصفحة|الصفحه|المدة|المده|السرعة|السرعه)\\s*[:#\\-]?\\s*([0-9]{1,128})(?![A-Za-z0-9])', re.IGNORECASE)
_PDF_REVERSED_IGNORED_NUMBER_LABEL = re.compile('(?<![A-Za-z0-9])([0-9]{1,128})\\s*[:#\\-]?\\s*(?:رورملا\\s*ةملك|رسلا\\s*ةملك|دروسباب|رعسلا|ةميقلا|فتاهلا|نوفلتلا|ةحفصلا|ةدملا|ةعرسلا)')
_TextCell = <NODE:12>()

class _TextWorksheet:
    
    def __init__(self = None, rows = None, *, title):
        self.title = title
        self._rows = rows

    
    def iter_rows(self):
        pass
    # WARNING: Decompyle incomplete



def _normalize_header(value = dataclass(frozen = True)):
    if not value:
        value
    text = unicodedata.normalize('NFKC', str('')).strip().casefold()
    text = _ARABIC_DIACRITICS.sub('', text)
    text = text.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
    return _HEADER_SEPARATORS.sub('', text)


def _simple_zero_width(number_format = dataclass(frozen = True)):
    if not number_format:
        number_format
    primary = str('').split(';', 1)[0].strip()
    if _ZERO_NUMBER_FORMAT.fullmatch(primary):
        return len(primary)


def _cell_text(cell = dataclass(frozen = True)):
    '''Convert a cell to credential text while preserving simple leading-zero formats.'''
    value = cell.value
# WARNING: Decompyle incomplete


def _row_has_value(cells = None):
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(cells())


def _split_delimited_cell(text = None):
    if ',' in text:
        
        try:
            return (lambda .0: pass# WARNING: Decompyle incomplete
)(next(csv.reader([
                text], skipinitialspace = True))())
            if '،' in text:
                return (lambda .0: pass# WARNING: Decompyle incomplete
)(text.split('،')())
            return (tuple,)
        except Exception:
            return 



def _logical_row_values(cells = None, *, split_delimited):
    values = (lambda .0: pass# WARNING: Decompyle incomplete
)(cells())
    if not split_delimited:
        return values
# WARNING: Decompyle incomplete


def _header_indexes(values = None):
    username_idx = None
    password_idx = None
# WARNING: Decompyle incomplete


def _parse_worksheet(worksheet = None, *, source_name, card_type, fixed_password):
    rows_iter = worksheet.iter_rows()
    first_cells = None
    first_row_number = 0
    skipped_blank_rows = 0
    for cells_raw in rows_iter:
        cells = tuple(cells_raw)
        if not _row_has_value(cells):
            skipped_blank_rows += 1
            continue
        first_cells = cells
        first_row_number = int(cells[0].row if cells else skipped_blank_rows + 1)
        rows_iter
# WARNING: Decompyle incomplete


def _decode_text_bytes(payload = None):
    if payload.startswith((b'\xff\xfe', b'\xfe\xff')):
        encodings = ('utf-16', 'utf-8-sig', 'cp1256', 'cp1252')
    else:
        encodings = ('utf-8-sig', 'cp1256', 'cp1252')
    for encoding in encodings:
        
        return encodings, payload.decode(encoding)
    raise ValueError('err_excel_import_invalid_file')
    except (UnicodeDecodeError, UnicodeError):
        continue


def _text_delimiter(text = None, *, csv_file):
    pass
# WARNING: Decompyle incomplete


def _parse_text_file(source = None, *, card_type, fixed_password):
    pass
# WARNING: Decompyle incomplete


def _pdf_card_numbers(text = None):
    '''Return numeric voucher usernames while ignoring passwords and other PDF text.'''
    if not text:
        text
    normalized = unicodedata.normalize('NFKC', str('')).translate(_PDF_DIGIT_TRANSLATION)
# WARNING: Decompyle incomplete


def _parse_pdf_file(source = None, *, card_type, fixed_password):
    '''Extract card numbers from a text-based PDF and ignore PDF passwords.'''
    pass
# WARNING: Decompyle incomplete


def parse_voucher_excel(path = None, *, card_type, fixed_password):
    '''Read the first non-empty worksheet using the shape chosen by the user.'''
    source = Path(path)
    if source.suffix.lower() not in _SUPPORTED_SUFFIXES:
        raise ValueError('err_excel_import_unsupported_format')
    if not source.exists() or source.is_file():
        raise ValueError('err_excel_import_file_missing')
    normalized_type = ExcelCardType(card_type)
    if source.suffix.lower() == '.pdf':
        return _parse_pdf_file(source, card_type = normalized_type, fixed_password = fixed_password)
    if None.suffix.lower() in frozenset({'.csv', '.txt'}):
        return _parse_text_file(source, card_type = normalized_type, fixed_password = fixed_password)
# WARNING: Decompyle incomplete


def parse_external_um_repair_excel(path = None):
    '''Read an external card file, including card numbers from text-based PDFs.'''
    source = Path(path)
    if source.suffix.lower() not in _SUPPORTED_SUFFIXES:
        raise ValueError('err_excel_import_unsupported_format')
    if not source.exists() or source.is_file():
        raise ValueError('err_excel_import_file_missing')
    if source.suffix.lower() == '.pdf':
        return _parse_pdf_file(source, card_type = ExcelCardType.EMPTY, fixed_password = None)
    
    try:
        return parse_voucher_excel(source, card_type = ExcelCardType.RANDOM)
    except ValueError:
        exc = None
        if not exc:
            exc
        if str('').strip() != 'err_excel_import_password_column_missing':
            raise 
        exc = None
        del exc
    except:
        exc = None
        del exc

    return parse_voucher_excel(source, card_type = ExcelCardType.EMPTY)


def analyze_voucher_excel(parsed = None, *, existing_usernames):
    '''Partition valid rows into ready, repeated-in-file, and already-existing sets.'''
    pass
# WARNING: Decompyle incomplete


def analyze_external_um_repair_excel(parsed = None, *, existing_usernames, repairable_existing_usernames, synced_usernames, synced_remote_ids):
    '''Match new and repairable local rows against the User Manager login sync.

    External applications may have created these users on MikroTik without a
    complete local link. Matching by the cached login snapshot lets us safely
    reuse all normal batch actions without issuing an add command to the router.
    '''
    pass
# WARNING: Decompyle incomplete


def _translated_decimal(value = None, *, width, sample):
    text = str(value).zfill(max(1, width))
    if sample and (lambda .0: pass# WARNING: Decompyle incomplete
)(sample()):
        return text.translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
    if all and (lambda .0: pass# WARNING: Decompyle incomplete
)(sample()):
        return text.translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
    return all


def repair_voucher_excel_duplicates(parsed = None, *, existing_usernames, blocked_usernames, max_repairs):
    '''Replace a small duplicate set with deterministic, locally unique usernames.'''
    pass
# WARNING: Decompyle incomplete


def _normalize_router_uid(value = None):
    if not value:
        value
    text = str('').strip().lower()
    if not text:
        text


def _plan_matches_router(plan = None, router_id = None, router_uid = None):
    plan_uid = _normalize_router_uid(getattr(plan, 'router_uid', None))
    if plan_uid and router_uid:
        return plan_uid == router_uid
# WARNING: Decompyle incomplete


class ImportVoucherBatch:
    '''Persist imported credentials, splitting large files into bounded batches.'''
    
    def __init__(self = None, *, routers, plans, batches, vouchers):
        self._routers = routers
        self._plans = plans
        self._batches = batches
        self._vouchers = vouchers

    
    def handle(self = None, req = None):
        router = self._routers.get(int(req.router_id))
    # WARNING: Decompyle incomplete


__all__ = [
    'ExcelCardType',
    'ExcelCredentialRow',
    'ExcelRowIssue',
    'ParsedVoucherExcel',
    'VoucherExcelAnalysis',
    'ImportVoucherBatchRequest',
    'ImportVoucherBatchResult',
    'ImportVoucherBatch',
    'MAX_CARDS_PER_IMPORTED_BATCH',
    'MAX_EXTERNAL_UM_REPAIR_MISMATCHES',
    'parse_voucher_excel',
    'parse_external_um_repair_excel',
    'analyze_voucher_excel',
    'analyze_external_um_repair_excel']
