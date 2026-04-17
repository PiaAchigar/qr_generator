# QR Code Generator v2.0

**Por qué existe este proyecto:**
Las herramientas online de QR son un dolor. Redirigen a su página, caduca tu prueba gratis a los 14 días, te cobran o te borran el QR. Así que decidí codear mi propio generador — local, gratuito y sin trucos. Genera QRs para WhatsApp, URLs, Google Maps, Instagram y Facebook. Una vez. Para siempre.

Generador de códigos QR **100% local y sin límites**. Alta calidad para impresión (300 DPI). Soporta WhatsApp, URLs, Google Maps, Instagram y Facebook.

Disponible como aplicación web — no requiere instalar nada.

🔗 **App en producción**: *([qr-generator-by-pia](https://qr-generator-by-pia.streamlit.app/))*

---

## Cómo usar la app web

1. Abrí la URL de la app
2. Seleccioná el tipo de QR (WhatsApp, URL, Instagram, etc.)
3. Ingresá los datos — el sistema valida automáticamente
4. Elegí el tamaño de impresión
5. Hacé click en **Generar QR**
6. Descargá el PNG o el SVG con un click

---

## Tipos de QR soportados

| Tipo | Entrada | Abre al escanear |
|---|---|---|
| WhatsApp | +549XXXXXXXXXX | Chat directo en WhatsApp |
| URL | ejemplo.com | Sitio web |
| Google Maps | Link compartido | Ubicación en Maps |
| Instagram | @usuario | Perfil de Instagram |
| Facebook | handle o URL | Perfil de Facebook |

## Tamaños de impresión

| Tamaño | Resolución | Uso |
|---|---|---|
| 5×5 cm | 1181×1181 px | Etiquetas pequeñas |
| 10×10 cm | 2362×2362 px | Estándar (recomendado) |
| 15×15 cm | 3543×3543 px | Pósters |
| 20×20 cm | 4724×4724 px | Pósters grandes |

Todos generados a **300 DPI** (resolución estándar de imprenta).

## Formatos de salida

- **PNG** — Para impresión directa y redes sociales
- **SVG** — Vectorial, escalable infinitamente. Ideal para diseño en Illustrator, Inkscape, etc.

---

## Correr localmente (opcional)

### Requisitos
- Python 3.8 o superior

### Instalación

```bash
# Clonar el repositorio
git clone <url-del-repo>
cd generador_qr_py

# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
.\venv\Scripts\activate         # Windows

# Instalar dependencias
pip install -r requirements.txt
```

### Ejecutar

```bash
streamlit run app.py
```

Se abre automáticamente en `http://localhost:8501`

---

## Estructura del proyecto

```
generador_qr_py/
├── app.py              # Interfaz web (Streamlit)
├── qr_generator.py     # Lógica de validación y generación de QRs
├── requirements.txt    # Dependencias
└── README.md
```

---

## Seguridad

- Los datos **no se envían a ningún servidor externo**
- Todo se procesa en el servidor de Streamlit Cloud (sin almacenamiento permanente)
- No se registran ni guardan datos personales

---

## Dependencias

- [qrcode](https://github.com/lincolnloop/python-qrcode) — Generación de QR
- [Pillow](https://python-pillow.org/) — Procesamiento de imágenes PNG
- [Streamlit](https://streamlit.io/) — Interfaz web

---

**Versión**: 2.0 | **Python requerido**: 3.8+ | **Última actualización**: 2026

## Gracias por leer - Pía ❤️
