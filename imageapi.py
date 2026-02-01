import requests
import streamlit as st

#prepare API key and API Url
api_key = "0S3es0hr0Vvby3dPBvnVzQeO7bBotIYIQGfeVuDt"
url = "https://api.nasa.gov/planetary/apod?" \
    f"api_key={api_key}"

#get the request data as dictionary
response1 = requests.get(url)
data = response1.json()
print(data)

#Extract the image, title, url and explanation
title = data["title"]
image_url = data["url"]
explanation = data["explanation"]

#download the image
image_filepath = "img.png"
response2 = requests.get(image_url)
with open(image_filepath, "wb") as file:
    file.write(response2.content)

st.title(title)
st.image(image_filepath)
st.write(explanation)

