# Source Generated with Decompyle++
# File: card_image_processing.pyc (Python 3.12)

'''Safe, bounded image preparation for card-design artwork.

Card images arrive from desktop files and mobile galleries.  Camera images can
be many times larger than the small physical card they are eventually drawn
onto, so they must not be decoded or passed to Flet without explicit limits.
'''
from __future__ import annotations
import io
import math
from dataclasses import dataclass
from PIL import Image, ImageOps, UnidentifiedImageError
MAX_CARD_IMAGE_FILE_BYTES = 25165824
MAX_CARD_IMAGE_SOURCE_PIXELS = 64000000
MAX_CARD_IMAGE_FULL_DECODE_PIXELS = 24000000
MAX_CARD_IMAGE_STORED_PIXELS = 3000000
MAX_CARD_IMAGE_STORED_EDGE = 2000
CARD_IMAGE_JPEG_QUALITY = 90
CARD_PREVIEW_JPEG_QUALITY = 82
_DIRECTLY_SUPPORTED_FORMATS = {
    'PNG',
    'JPEG',
    'WEBP'}

class CardImageProcessingError(ValueError):
    pass
# WARNING: Decompyle incomplete

PreparedCardImage = <NODE:12>()

def _bounded_size(width = None, height = None, *, max_edge, max_pixels):
    width = max(1, int(width))
    height = max(1, int(height))
    scale = min(1, max(1, int(max_edge)) / width, max(1, int(max_edge)) / height, math.sqrt(max(1, int(max_pixels)) / (width * height)))
    return (max(1, round(width * scale)), max(1, round(height * scale)))


def _has_alpha(image = None):
    if not 'A' in image.getbands():
        'A' in image.getbands()
        if image.mode == 'P':
            image.mode == 'P'
    return 'transparency' in image.info


def _encode_image(image = None, *, jpeg_quality):
    output = io.BytesIO()
    if _has_alpha(image):
        if image.mode not in frozenset({'LA', 'RGBA'}):
            image = image.convert('RGBA')
        image.save(output, format = 'PNG', optimize = True)
        return (output.getvalue(), 'PNG')
    if None.mode not in frozenset({'L', 'RGB'}):
        image = image.convert('RGB')
    image.save(output, format = 'JPEG', quality = max(60, min(95, int(jpeg_quality))), optimize = True)
    return (output.getvalue(), 'JPEG')


def _open_image(raw_bytes = None):
    
    try:
        image = Image.open(io.BytesIO(raw_bytes))
        xmp = image.info.get('xmp')
        if isinstance(xmp, str):
            image.info['xmp'] = xmp.encode('utf-8')
        return image
    except (UnidentifiedImageError, OSError, ValueError):
        exc = None
        raise CardImageProcessingError('invalid'), exc
        exc = None
        del exc



def prepare_card_image(raw_bytes = None):
    """Validate and cap a newly selected background or logo.

    Large JPEG camera images use Pillow's draft decoder before the full load,
    which materially reduces peak memory on mobile.  Smaller already-optimized
    images are kept byte-for-byte when re-encoding would only make them larger.
    """
    if not isinstance(raw_bytes, bytes) or raw_bytes:
        raise CardImageProcessingError('invalid')
    if len(raw_bytes) > MAX_CARD_IMAGE_FILE_BYTES:
        raise CardImageProcessingError('too_large')
    
    try:
        source = _open_image(raw_bytes)
        if not source.format:
            source.format
        source_format = str('').upper()
        if not source.width:
            source.width
        source_width = int(0)
        if not source.height:
            source.height
        source_height = int(0)
        source_pixels = source_width * source_height
        if source_width <= 0 or source_height <= 0:
            raise CardImageProcessingError('invalid')
        if source_pixels > MAX_CARD_IMAGE_SOURCE_PIXELS:
            raise CardImageProcessingError('too_large')
        if source_pixels > MAX_CARD_IMAGE_FULL_DECODE_PIXELS and source_format not in frozenset({'JPG', 'JPEG'}):
            raise CardImageProcessingError('too_large')
        is_animated = bool(getattr(source, 'is_animated', False))
        orientation = 1
        if not source.getexif().get(274, 1):
            source.getexif().get(274, 1)
        orientation = int(1)
        drafted = False
        if source_format in frozenset({'JPG', 'JPEG'}):
            if source_pixels > MAX_CARD_IMAGE_STORED_PIXELS or max(source_width, source_height) > MAX_CARD_IMAGE_STORED_EDGE:
                source.draft('RGB', _bounded_size(source_width, source_height, max_edge = MAX_CARD_IMAGE_STORED_EDGE, max_pixels = MAX_CARD_IMAGE_STORED_PIXELS))
                drafted = (int(source.width), int(source.height)) != (source_width, source_height)
        if is_animated:
            source.seek(0)
        image = ImageOps.exif_transpose(source)
        image.load()
        target_size = _bounded_size(image.width, image.height, max_edge = MAX_CARD_IMAGE_STORED_EDGE, max_pixels = MAX_CARD_IMAGE_STORED_PIXELS)
        resized = target_size != image.size
        if resized:
            image = image.resize(target_size, Image.Resampling.LANCZOS)
        (encoded, encoded_format) = _encode_image(image, jpeg_quality = CARD_IMAGE_JPEG_QUALITY)
        if not drafted:
            drafted
            if not resized:
                resized
                if not is_animated:
                    is_animated
                    if not orientation not in frozenset({0, 1}):
                        orientation not in frozenset({0, 1})
        transformed = bool(source_format not in _DIRECTLY_SUPPORTED_FORMATS)
        if transformed and len(encoded) >= len(raw_bytes):
            if not source_format:
                source_format
            
            try:
                None(None, None)
                return 
                
                try:
                    None(None, None)
                    return 
                    except Exception:
                        continue
                    with None:
                        if not None:
                            pass
                    
                    try:
                        return None
                        
                        try:
                            pass
                        except CardImageProcessingError:
                            raise 
                            except (Image.DecompressionBombError, MemoryError):
                                None = None
                                raise CardImageProcessingError('too_large'), exc
                                exc = None
                                del exc
                            except (OSError, ValueError):
                                exc = None
                                raise CardImageProcessingError('invalid'), exc
                                exc = None
                                del exc







def make_card_preview_image(raw_bytes = None, *, max_width, max_height):
    """Create a small raster matching Flet's final ``BoxFit.FILL`` bounds."""
    if not isinstance(raw_bytes, bytes) or raw_bytes:
        raise CardImageProcessingError('invalid')
    if len(raw_bytes) > MAX_CARD_IMAGE_FILE_BYTES:
        raise CardImageProcessingError('too_large')
    target_width = max(1, int(max_width))
    target_height = max(1, int(max_height))
    
    try:
        source = _open_image(raw_bytes)
        if not source.format:
            source.format
        source_format = str('').upper()
        if not source.width:
            source.width
        if not source.height:
            source.height
        source_pixels = int(0) * int(0)
        if source_pixels <= 0:
            raise CardImageProcessingError('invalid')
        if source_pixels > MAX_CARD_IMAGE_SOURCE_PIXELS:
            raise CardImageProcessingError('too_large')
        if source_pixels > MAX_CARD_IMAGE_FULL_DECODE_PIXELS and source_format not in frozenset({'JPG', 'JPEG'}):
            raise CardImageProcessingError('too_large')
        if source_format in frozenset({'JPG', 'JPEG'}):
            source.draft('RGB', (target_width, target_height))
        if bool(getattr(source, 'is_animated', False)):
            source.seek(0)
        image = ImageOps.exif_transpose(source)
        image.load()
        output_width = min(int(image.width), target_width)
        output_height = min(int(image.height), target_height)
        output_size = (max(1, output_width), max(1, output_height))
        if output_size == image.size:
            
            try:
                None(None, None)
                return 
                (encoded, _) = _encode_image(image, jpeg_quality = CARD_PREVIEW_JPEG_QUALITY)
                
                try:
                    None(None, None)
                    return 
                    with None:
                        if not image.resize(output_size, Image.Resampling.LANCZOS), encoded:
                            pass
                    None, raw_bytes
                    
                    try:
                        return None
                        
                        try:
                            pass
                        except CardImageProcessingError:
                            raise 
                            except (Image.DecompressionBombError, MemoryError):
                                raise CardImageProcessingError('too_large'), exc
                                None = None
                                del exc
                            except (OSError, ValueError):
                                exc = None
                                raise CardImageProcessingError('invalid'), exc
                                exc = None
                                del exc






__all__ = [
    'CARD_IMAGE_JPEG_QUALITY',
    'CARD_PREVIEW_JPEG_QUALITY',
    'MAX_CARD_IMAGE_FILE_BYTES',
    'MAX_CARD_IMAGE_FULL_DECODE_PIXELS',
    'MAX_CARD_IMAGE_SOURCE_PIXELS',
    'MAX_CARD_IMAGE_STORED_EDGE',
    'MAX_CARD_IMAGE_STORED_PIXELS',
    'CardImageProcessingError',
    'PreparedCardImage',
    'make_card_preview_image',
    'prepare_card_image']
