import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(
    page_title="фотошоп короч",
    page_icon="🖼️",
    layout="centered"
)

st.title("фотошоп короч")
st.write("шо то типо редактор фоток шоб быстро чето намутить")

uploaded_file = st.file_uploader("закинь фотку:", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    img = Image.open(uploaded_file)
    img_array = np.array(img.convert("RGB"))

    filter_option = st.sidebar.selectbox(
        "выбери че делать с фоткой:",
        [
            "без фильтра",
            "Отзеркаливание",
            "Настройка яркости",
            "Настройка контраста",
            "Цветной всплеск"
        ]
    )

    if filter_option == "Отзеркаливание":
        img_array = cv2.flip(img_array, 1)

    elif filter_option == "Настройка яркости":
        brightness_val = st.sidebar.slider("Уровень яркости", -100, 100, 0)
        img_array = cv2.convertScaleAbs(img_array, alpha=1.0, beta=brightness_val)

    elif filter_option == "Настройка контраста":
        contrast_val = st.sidebar.slider("Уровень контраста", 0.5, 3.0, 1.0, step=0.1)
        img_array = cv2.convertScaleAbs(img_array, alpha=contrast_val, beta=0)

    elif filter_option == "Цветной всплеск":
        color = st.sidebar.selectbox(
            "какой цвет оставить ярким:",
            ["Красный", "Зеленый", "Синий"]
        )

        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)

        if color == "Красный":
            low1 = np.array([0, 50, 50])
            high1 = np.array([10, 255, 255])
            low2 = np.array([170, 50, 50])
            high2 = np.array([180, 255, 255])
            mask = cv2.inRange(hsv, low1, high1) | cv2.inRange(hsv, low2, high2)

        elif color == "Зеленый":
            low = np.array([40, 50, 50])
            high = np.array([80, 255, 255])
            mask = cv2.inRange(hsv, low, high)

        else:
            low = np.array([100, 50, 50])
            high = np.array([130, 255, 255])
            mask = cv2.inRange(hsv, low, high)

        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        gray_rgb = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

        mask_3d = np.stack([mask, mask, mask], axis=-1) > 0
        img_array = np.where(mask_3d, img_array, gray_rgb)

    st.divider()
    st.image(img_array, caption="ну вот че получилось", use_container_width=True)

        mask_3d = np.stack([mask, mask, mask], axis=-1) > 0
        img_array = np.where(mask_3d, img_array, gray_rgb)

    st.divider()
    st.image(img_array, caption="ну вот че получилось", use_container_width=True)

