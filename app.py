import streamlit as st
from qr_generator import QRValidator, QRGenerator

st.set_page_config(page_title="QR Code Generator", page_icon="📱", layout="centered")

st.title("📱 QR Code Generator")
st.caption("Genera QRs de alta calidad para impresión (300 DPI) — PNG y SVG")

validator = QRValidator()
generator = QRGenerator()

qr_type = st.selectbox("Tipo de QR", ["WhatsApp", "URL de sitio web", "Google Maps", "Instagram", "Facebook"])

normalized = None
filename_prefix = ""

if qr_type == "WhatsApp":
    st.info("Formatos aceptados: +549XXXXXXXXXX, 549XXXXXXXXXX")
    number = st.text_input("Número de WhatsApp")
    if number:
        valid, msg, norm = validator.validate_whatsapp(number)
        if valid:
            normalized = f"https://wa.me/{norm}"
            filename_prefix = f"whatsapp_{norm}"
            st.success(f"✓ {msg}")
        else:
            st.error(f"✗ {msg}")

elif qr_type == "URL de sitio web":
    url = st.text_input("URL del sitio web", placeholder="ejemplo.com o https://ejemplo.com")
    if url:
        valid, msg, norm = validator.validate_url(url)
        if valid:
            normalized = norm
            domain = norm.replace('https://', '').replace('http://', '').split('/')[0].replace('.', '_')
            filename_prefix = f"url_{domain}"
            st.success(f"✓ {msg}")
        else:
            st.error(f"✗ {msg}")

elif qr_type == "Google Maps":
    st.info("Pegá el link de compartir de Google Maps")
    url = st.text_input("URL de Google Maps")
    if url:
        valid, msg, norm = validator.validate_google_maps(url)
        if valid:
            normalized = norm
            filename_prefix = "googlemaps_location"
            st.success(f"✓ {msg}")
        else:
            st.error(f"✗ {msg}")

elif qr_type == "Instagram":
    handle = st.text_input("Usuario de Instagram", placeholder="@usuario o usuario")
    if handle:
        valid, msg, norm = validator.validate_instagram(handle)
        if valid:
            normalized = norm
            filename_prefix = f"instagram_{handle.lstrip('@')}"
            st.success(f"✓ {msg}")
        else:
            st.error(f"✗ {msg}")

elif qr_type == "Facebook":
    handle = st.text_input("Handle o URL de Facebook")
    if handle:
        valid, msg, norm = validator.validate_facebook(handle)
        if valid:
            normalized = norm
            filename_prefix = f"facebook_{handle.split('/')[-1]}"
            st.success(f"✓ {msg}")
        else:
            st.error(f"✗ {msg}")

size_labels = {
    "5×5 cm — etiquetas pequeñas":    "5x5",
    "10×10 cm — estándar (recomendado)": "10x10",
    "15×15 cm — pósters":              "15x15",
    "20×20 cm — pósters grandes":      "20x20",
}
size_label = st.selectbox("Tamaño de impresión", list(size_labels.keys()), index=1)
size = size_labels[size_label]

st.divider()

if st.button("Generar QR", type="primary", disabled=(normalized is None)):
    with st.spinner("Generando..."):
        success, msg, png_bytes, svg_bytes = generator.generate(normalized, size)

    if success:
        st.image(png_bytes, caption="Vista previa del QR", width=300)
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="⬇ Descargar PNG",
                data=png_bytes,
                file_name=f"{filename_prefix}.png",
                mime="image/png",
                use_container_width=True,
            )
        with col2:
            st.download_button(
                label="⬇ Descargar SVG",
                data=svg_bytes,
                file_name=f"{filename_prefix}.svg",
                mime="image/svg+xml",
                use_container_width=True,
            )
    else:
        st.error(msg)
