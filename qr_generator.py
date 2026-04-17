#!/usr/bin/env python3
import re
from io import BytesIO
from typing import Tuple, Optional
import qrcode
from qrcode.image.svg import SvgPathFillImage
from PIL import Image

PRINT_DPI = 300
PRINT_RESOLUTIONS = {
    '5x5':   (1181, 1181),
    '10x10': (2362, 2362),
    '15x15': (3543, 3543),
    '20x20': (4724, 4724),
}


class QRValidator:
    @staticmethod
    def validate_whatsapp(number: str) -> Tuple[bool, str, Optional[str]]:
        cleaned = re.sub(r'[\s\-\(\)\.]+', '', number)
        if not re.match(r'^\+?\d+$', cleaned):
            return False, "El número solo debe contener dígitos y opcionalmente +", None
        cleaned = cleaned.lstrip('+')
        if len(cleaned) < 7:
            return False, "El número es muy corto (mínimo 7 dígitos)", None
        if len(cleaned) > 15:
            return False, "El número es demasiado largo (máximo 15 dígitos)", None
        if not re.match(r'^\d{2,3}\d{7,12}$', cleaned):
            return False, "Formato no reconocido. Use: +549XXXXXXXXXX o 549XXXXXXXXXX", None
        return True, "Válido", cleaned

    @staticmethod
    def validate_url(url: str) -> Tuple[bool, str, Optional[str]]:
        url = url.strip()
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        url_pattern = r'^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$'
        if not re.match(url_pattern, url):
            return False, "URL inválida", None
        return True, "Válido", url

    @staticmethod
    def validate_instagram(handle: str) -> Tuple[bool, str, Optional[str]]:
        handle = handle.strip().lstrip('@')
        if not re.match(r'^[a-zA-Z0-9._]{1,30}$', handle):
            return False, "Handle inválido. Solo letras, números, puntos y guiones bajos (máx 30 caracteres)", None
        return True, "Válido", f"https://instagram.com/{handle}"

    @staticmethod
    def validate_facebook(handle: str) -> Tuple[bool, str, Optional[str]]:
        handle = handle.strip().lstrip('@').replace('facebook.com/', '')
        if not re.match(r'^[a-zA-Z0-9._-]{1,50}$', handle):
            return False, "Handle de Facebook inválido", None
        return True, "Válido", f"https://facebook.com/{handle}"

    @staticmethod
    def validate_google_maps(url: str) -> Tuple[bool, str, Optional[str]]:
        url = url.strip()
        if 'maps.google.com' not in url and 'goo.gl' not in url and 'google.com/maps' not in url:
            return False, "URL de Google Maps inválida. Debe contener 'maps.google.com' o similar", None
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        return True, "Válido", url


class QRGenerator:
    def generate(self, data: str, size: str = '10x10') -> Tuple[bool, str, Optional[bytes], Optional[bytes]]:
        """
        Genera QR en PNG y SVG y los retorna como bytes en memoria.
        Returns: (éxito, mensaje, png_bytes, svg_bytes)
        """
        try:
            if size not in PRINT_RESOLUTIONS:
                return False, f"Tamaño no reconocido. Opciones: {list(PRINT_RESOLUTIONS.keys())}", None, None
            target_size = PRINT_RESOLUTIONS[size]

            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=2,
            )
            qr.add_data(data)
            qr.make(fit=True)

            # PNG
            img_png = qr.make_image(fill_color="black", back_color="white")
            img_png = img_png.resize(target_size, Image.Resampling.LANCZOS)
            buf_png = BytesIO()
            img_png.save(buf_png, format='PNG', dpi=(PRINT_DPI, PRINT_DPI))
            png_bytes = buf_png.getvalue()

            # SVG
            qr_svg = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=2,
                image_factory=SvgPathFillImage,
            )
            qr_svg.add_data(data)
            qr_svg.make(fit=True)
            img_svg = qr_svg.make_image(fill_color="black", back_color="white")
            buf_svg = BytesIO()
            img_svg.save(buf_svg)
            svg_bytes = buf_svg.getvalue()

            return True, "QR generado correctamente", png_bytes, svg_bytes

        except Exception as e:
            return False, f"Error al generar QR: {str(e)}", None, None
