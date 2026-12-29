import cv2
import numpy as np
import streamlit as st

st.title("шо то с фото")

uploaded_file = st.file_uploader(
    "загрузи фото", type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    filter_option = st.sidebar.selectbox(
        "тип фильтр",
        [
            "орих",
            "инверсия",
            "скок хочешь яркости",
            "контраст",
            "сплеск",
        ],
    )

    result_img = img_rgb.copy()

    if filter_option == "инверсия":
        result_img = cv2.flip(img_rgb, 1)

    elif filter_option == "скок хочешь яркости":
        brightness_val = st.sidebar.slider(
            "Рівень яскравості", -100, 100, 0
        )
        result_img = cv2.convertScaleAbs(
            img_rgb, alpha=1.0, beta=brightness_val
        )

    elif filter_option == "контраст":
        contrast_val = st.sidebar.slider(
            "Рівень контрасту", 0.5, 3.0, 1.0, step=0.1
        )
        result_img = cv2.convertScaleAbs(img_rgb, alpha=contrast_val, beta=0)

    elif filter_option == "сплеск":
        color_choice = st.sidebar.selectbox(
            "вибери цвет", ["красный", "зелений"]
        )

        hsv_img = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)

        if color_choice == "красный ":
            low_red1 = np.array([0, 50, 50])
            high_red1 = np.array([10, 255, 255])
            low_red2 = np.array([170, 50, 50])
            high_red2 = np.array([180, 255, 255])

            mask1 = cv2.inRange(hsv_img, low_red1, high_red1)
            mask2 = cv2.inRange(hsv_img, low_red2, high_red2)
            mask = mask1 + mask2
        else:
            low_green = np.array([35, 50, 50])
            high_green = np.array([85, 255, 255])
            mask = cv2.inRange(hsv_img, low_green, high_green)

        gray_img = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
        gray_rgb = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2RGB)

        result_img = np.where(mask[:, :, None] == 255, img_rgb, gray_rgb)

    st.image(
        result_img,
        caption=f"результат: {filter_option}",
        use_container_width=True,
    )
