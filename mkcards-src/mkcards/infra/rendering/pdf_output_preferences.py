# Source Generated with Decompyle++
# File: pdf_output_preferences.pyc (Python 3.12)

__doc__ = 'Persistent PDF output preferences and optional on-demand font downloads.'
from __future__ import annotations
import hashlib
import os
import urllib.request as urllib
from dataclasses import dataclass
from pathlib import Path
from typing import Final
PDF_OUTPUT_SETTINGS_KEY: 'Final' = 'pdf_output_preferences'
DEFAULT_PDF_FONT_FAMILY: 'Final' = 'cairo'
DEFAULT_PDF_IMAGE_DPI: 'Final' = 270
PDF_IMAGE_DPI_OPTIONS: 'Final' = (150, 270, 300, 600, 900, 1200)
PdfFontDefinition = <NODE:12>()
_GOOGLE_FONTS_REVISION: 'Final' = '038b637da7b3fd956a4ed93ffc607c3d5e4ce172'
PDF_FONT_CATALOG: 'Final[tuple[PdfFontDefinition, ...]]' = (PdfFontDefinition(key = 'cairo', display_name = 'Cairo'), PdfFontDefinition(key = 'helvetica', display_name = 'Helvetica'), PdfFontDefinition(key = 'noto_naskh_arabic', display_name = 'Noto Naskh Arabic', filename = 'NotoNaskhArabic.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/notonaskharabic/NotoNaskhArabic%5Bwght%5D.ttf''', sha256 = '67b5a525a661b607971fbd3f96a81b89d3a768e74534fca84f18ac97e6fab72f'), PdfFontDefinition(key = 'tajawal', display_name = 'Tajawal', filename = 'Tajawal-Regular.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/tajawal/Tajawal-Regular.ttf''', sha256 = '6882892da3e03527d5db2bbab3b48bde6ef2e878a43f522d1a4eebda90010a19'), PdfFontDefinition(key = 'amiri', display_name = 'Amiri', filename = 'Amiri-Regular.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/amiri/Amiri-Regular.ttf''', sha256 = 'ab391c4147d054c48976e98322ad0eefe1427aa0e0502a12a4c75d80a70cfcd7'), PdfFontDefinition(key = 'almarai', display_name = 'Almarai', filename = 'Almarai-Regular.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/almarai/Almarai-Regular.ttf''', sha256 = '5b5cad33c8e5922083728d271cdcda91f96ba291f1307eccc4f4ef732dc19622'), PdfFontDefinition(key = 'changa', display_name = 'Changa', filename = 'Changa.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/changa/Changa%5Bwght%5D.ttf''', sha256 = '7c4f7a14d4b70ac8816ea8df3a0b127aee4c5f5af7239aca2afecc84ddc7f4d3'), PdfFontDefinition(key = 'ibm_plex_sans_arabic', display_name = 'IBM Plex Sans Arabic', filename = 'IBMPlexSansArabic-Regular.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/ibmplexsansarabic/IBMPlexSansArabic-Regular.ttf''', sha256 = '6f611412270a132bbac838da9259d4c68569b4175f3b3b8fa3fa36a30b56dab9'), PdfFontDefinition(key = 'noto_kufi_arabic', display_name = 'Noto Kufi Arabic', filename = 'NotoKufiArabic.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/notokufiarabic/NotoKufiArabic%5Bwght%5D.ttf''', sha256 = '494f6b61469d7a02a2d63f0fc4930bb007388d8cfe551de5eb98354e100889f3'), PdfFontDefinition(key = 'reem_kufi', display_name = 'Reem Kufi', filename = 'ReemKufi.ttf', download_url = f'''https://raw.githubusercontent.com/google/fonts/{_GOOGLE_FONTS_REVISION}/ofl/reemkufi/ReemKufi%5Bwght%5D.ttf''', sha256 = '33ead1986cd48c138c4d906c9e5a6341877268461f97623409a2014de1cd4aa4'))
# WARNING: Decompyle incomplete
