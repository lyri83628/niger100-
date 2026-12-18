import streamlit as st
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

st.set_page_config(
    page_title="фото оброботка",
    layout="wide"
)

st.title("фото обробка")
st.write("шо то короч для фото")

# --- Бічна панель ---
st.sidebar.header("фильтры")

filter_option = st.sidebar.selectbox(
    "выбери фильтер",
    [
        "орих",
        "чорно белое",
        "90 - тые",
        "розмытый",
        "повишеная резкость",
        "инверсия"
    ]
)

uploaded_file = st.sidebar.file_uploader(
    "фото быстро:",
    type=["jpg", "jpeg", "png"]
)


def apply_filter(image: Image.Image, filter_name: str) -> Image.Image:
    if filter_name == "орих":
        return image

    elif filter_name == "чорно белое":
        return ImageOps.grayscale(image).convert("RGB")

    elif filter_name == "90 - тые":
        gray = ImageOps.grayscale(image)
        sepia = ImageOps.colorize(gray, black="#3b2f2f", white="#f0d9b5")
        return sepia

    elif filter_name == "розмытый":
        return image.filter(ImageFilter.GaussianBlur(radius=5))

    elif filter_name == "повишеная резкость":
        return image.filter(ImageFilter.SHARPEN)

    elif filter_name == "инверсия":
        return ImageOps.invert(image.convert("RGB"))

    return image

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
else:
    try:
        image = Image.open("sample_photo.jpg").convert("RGB")
    except FileNotFoundError:
        import urllib.request
        image = Image.open(
            urllib.request.urlopen("https://picsum.photos/800/600")
        ).convert("RGB")

processed_image = apply_filter(image, filter_option)

col1, col2 = st.columns(2)

with col1:
    st.subheader("орих")
    st.image(image, use_container_width=True)

with col2:
    st.subheader("не орих")
    st.image(processed_image, use_container_width=True)

st.caption(f"выбраный фильтыр: **{filter_option}**")