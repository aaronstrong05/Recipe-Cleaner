import streamlit as st
import sys
import requests
sys.path.append("src/")
from extract import load_ld_blocks, find_recipe, get_steps, steps_from_page, summarize_page, file_to_str,read_recipe_from_input

headers = {"User-Agent" : "RecipeDisplay/0.1 (Personal school project; atstrong@cpp.edu)"}

st.title("Recipe Cleaner")
st.write("This is a test for the streamlit app")

#URL upload functionality
siteURL = st.text_input(label="Paste Recipe URL Here")
if siteURL != "":
    URLresponse = requests.get(siteURL, headers=headers)
    read_recipe_from_input(URLresponse.text)

#file upload functionality
uploaded_file = st.file_uploader(label="File Upload Here")
if uploaded_file is not None:
    #read file and turn bits to text
    contents = uploaded_file.read()
    text = contents.decode(encoding="utf-8")
    read_recipe_from_input(text)