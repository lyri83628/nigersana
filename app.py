import cv2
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
    result_img = cv2.flip(img_array, 1)

  elif filter_option == "настройка яркости":
    brightness_val = st.sidebar.slider("уровень яркости", -100, 100, 0)
    result_img = cv2.convertScaleAbs(img_array, alpha=1.0, beta=brightness_val)

  elif filter_option == "настройка контраста":
    contrast_val = st.sidebar.slider(
        "уровень контраста", 0.5, 3.0, 1.0, step=0.1
    )
    result_img = cv2.convertScaleAbs(img_array, alpha=contrast_val, beta=0)

  elif filter_option == "цветовой всплеск":
    color_choice = st.sidebar.selectbox(
        "выберите цвет для выделения", ["красный", "зеленый", "синий"]
    )

    hsv_img = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)

    if color_choice == "красный":
      low_red1 = np.array([0, 50, 50])
      high_red1 = np.array([10, 255, 255])
      low_red2 = np.array([170, 50, 50])
      high_red2 = np.array([180, 255, 255])

      mask1 = cv2.inRange(hsv_img, low_red1, high_red1)
      mask2 = cv2.inRange(hsv_img, low_red2, high_red2)
      mask = cv2.bitwise_or(mask1, mask2)

    elif color_choice == "зеленый":
      low_green = np.array([35, 50, 50])
      high_green = np.array([85, 255, 255])
      mask = cv2.inRange(hsv_img, low_green, high_green)

    elif color_choice == "синий":
      low_blue = np.array([95, 50, 50])
      high_blue = np.array([135, 255, 255])
      mask = cv2.inRange(hsv_img, low_blue, high_blue)

    gray_img = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    gray_3ch = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2RGB)

    mask_3ch = np.stack([mask] * 3, axis=-1)
    result_img = np.where(mask_3ch > 0, img_array, gray_3ch)

  col1, col2 = st.columns(2)
  with col1:
    st.subheader("оригинал")
    st.image(img_array, use_container_width=True)
  with col2:
    st.subheader("результат")
    st.image(result_img, use_container_width=True)
else:
    st.info("пожалуйста, загрузите изображение в боковой панели.")


    st.divider()
    st.image(img_array, caption="ну вот че получилось", use_container_width=True)
