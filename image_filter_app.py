import cv2
from PIL import Image
import streamlit as st
from io import BytesIO
import numpy as np


st.title("Image - Filter - App")

file = st.file_uploader("Upload Image",type=["jpg","png","jpeg"])

filters=["GreyScale","Sepia","Blur","Invert Color"]
selection = st.selectbox("Select Your Choice",filters)

if file:
    image = Image.open(file).convert("RGB")
    image_array = np.array(image)

    if selection == "GreyScale":
        image_array = cv2.cvtColor(image_array,cv2.COLOR_RGB2GRAY)

    elif selection == "Sepia":
        kernel = np.array([
                            [0.393, 0.769, 0.189],
                            [0.349, 0.686, 0.168],
                            [0.272, 0.534, 0.131]
                            ])
    
        image_array = cv2.transform(image_array,kernel)
        image_array = np.clip(image_array,0,255)

    elif selection == "Blur":
        image_array = cv2.GaussianBlur(image_array,(15,15),0)

    else:
        image_array = cv2.bitwise_not(image_array)

    if selection == "GreyScale":

        result = Image.fromarray(image_array)
    else:
        result = Image.fromarray(np.uint8(image_array))

    st.image(result, caption = "The New Image",use_container_width = True )

    buf = BytesIO()
    result.save(buf,format = "JPEG")
    byte_image = buf.getvalue()

    st.download_button(label = "Download_Image",data = byte_image , file_name = "NewImage.jpg", mime="image/jpeg")