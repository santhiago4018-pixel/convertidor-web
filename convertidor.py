import streamlit as st
from PIL import Image
import io

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Convertidor Pro", page_icon="🔄", layout="centered")

st.title("🔄 Convertidor Universal")
st.markdown("Sube tu archivo, elige el formato y descarga. Ahora soporta PDF.")

# --- LÓGICA DE CONVERSIÓN ---
def convert_image(image_file, output_format):
    """
    Toma un archivo de imagen y lo devuelve convertido en bytes.
    """
    image = Image.open(image_file)
    
    # IMPORTANTE: PDF y JPEG no soportan transparencia (canales Alpha).
    # Si la imagen tiene transparencia (RGBA) y vamos a PDF o JPEG, convertimos a RGB (fondo blanco).
    if output_format.upper() in ["JPEG", "PDF"] and image.mode in ("RGBA", "P"):
        image = image.convert("RGB")
        
    buf = io.BytesIO()
    image.save(buf, format=output_format)
    buf.seek(0)
    return buf

# --- INTERFAZ DE USUARIO ---

# 1. Área de subida
uploaded_file = st.file_uploader("Sube tu imagen aquí", type=["png", "jpg", "jpeg", "webp", "bmp"])

if uploaded_file is not None:
    # Información del archivo
    file_details = {"Nombre": uploaded_file.name, "Tipo": uploaded_file.type, "Tamaño": f"{uploaded_file.size / 1024:.2f} KB"}
    st.write(file_details)

    # Vista previa
    st.image(uploaded_file, caption="Imagen Original", width=300)

    st.markdown("---")

    # 2. Selector de opciones
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Convertir a:")
        # AGREGADO: "PDF" a la lista de opciones
        format_option = st.selectbox("Selecciona el formato", ["PNG", "JPEG", "PDF", "WEBP", "BMP", "ICO"])
    
    with col2:
        st.subheader("Acción")
        convert_btn = st.button("🚀 Convertir Ahora")

    # 3. Procesamiento y Descarga
    if convert_btn:
        try:
            with st.spinner('Procesando...'):
                if format_option:
                    # Llamada a la función
                    converted_file = convert_image(uploaded_file, format_option)
                    
                    st.success(f"¡Convertido a {format_option} exitosamente!")
                    
                    # Definir la extensión y el tipo MIME correcto
                    ext = format_option.lower()
                    if format_option == "PDF":
                        mime_type = "application/pdf"
                    else:
                        mime_type = f"image/{ext}"
                    
                    # Nombre del nuevo archivo
                    new_name = uploaded_file.name.split(".")[0] + f".{ext}"
                    
                    # 4. Botón de descarga
                    st.download_button(
                        label=f"📥 Descargar {format_option}",
                        data=converted_file,
                        file_name=new_name,
                        mime=mime_type
                    )
        except Exception as e:
            st.error(f"Ocurrió un error: {e}")

# --- PIE DE PÁGINA ---
st.markdown("---")
st.caption("Hecho con Python y Streamlit")