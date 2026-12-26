import numpy as np
from PIL import Image
import streamlit as st

st.set_page_config(page_title="фоторедактор", layout="wide")
st.title("фоторедактор на streamlit")

uploaded_file = st.sidebar.file_uploader(
    "загрузите изображение", type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    img_array = np.array(image)

    filter_option = st.sidebar.selectbox(
        "выберите фильтр",
        [
            "оригинал",
            "отражение",
            "настройка яркости",
            "настройка контраста",
            "цветовой всплеск",
        ],
    )

    result_img = img_array.copy()

    if filter_option == "отражение":
        result_img = np.fliplr(img_array)

    elif filter_option == "настройка яркости":
        brightness_val = st.sidebar.slider("уровень яркости", -100, 100, 0)
        result_img = np.clip(
            img_array.astype(np.int16) + brightness_val, 0, 255
        ).astype(np.uint8)

    elif filter_option == "настройка контраста":
        contrast_val = st.sidebar.slider(
            "уровень контраста", 0.5, 3.0, 1.0, step=0.1
        )
        result_img = np.clip(
            img_array.astype(np.float32) * contrast_val, 0, 255
        ).astype(np.uint8)

    elif filter_option == "цветовой всплеск":
        color_choice = st.sidebar.selectbox(
            "выберите цвет для выделения", ["красный", "зеленый", "синий"]
        )

        hsv_img = np.array(image.convert("HSV"))
        h = hsv_img[:, :, 0]
        s = hsv_img[:, :, 1]
        v = hsv_img[:, :, 2]
        sv_mask = (s >= 50) & (v >= 50)

        if color_choice == "красный":
            mask = ((h <= 14) | (h >= 240)) & sv_mask
        elif color_choice == "зеленый":
            mask = (h >= 50) & (h <= 120) & sv_mask
        elif color_choice == "синий":
            mask = (h >= 135) & (h <= 191) & sv_mask

        gray_3ch = np.array(image.convert("L").convert("RGB"))
        result_img = np.where(mask[:, :, None], img_array, gray_3ch)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("оригинал")
        st.image(img_array, use_container_width=True)
    with col2:
        st.subheader("результат")
        st.image(result_img, use_container_width=True)
else:
    st.info("пожалуйста, загрузите изображение в боковой панели.")
