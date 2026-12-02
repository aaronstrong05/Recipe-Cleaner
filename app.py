import streamlit as st
import sys
sys.path.append("src/")
from extract import load_ld_blocks, find_recipe, get_steps, steps_from_page, summarize_page, file_to_str


st.title("Recipe Cleaner")
st.write("This is a test for the streamlit app")

uploaded_file = st.file_uploader(label="File Upload Here")
if uploaded_file is not None:
    #read file and turn bits to text
    contents = uploaded_file.read()
    text = contents.decode(encoding="utf-8")
    #store the ld_blocks of site data
    blocks = load_ld_blocks(text)
    block_count = len(blocks)
    #locate recipe dictionary within @graph
    recipe = find_recipe(blocks[0]["@graph"])
    #locate recipe steps
    steps = get_steps(recipe)

    st.write(str(type(text)), len(text), block_count)
    st.text(text[:300])
    st.subheader(recipe['name'])

    for i, ingredient in enumerate(recipe["recipeIngredient"]):
        st.checkbox(label=ingredient, key = f"ingredient_{i}")

    for i, step in enumerate(steps, start=1):
        st.text(f"{i}. {step}")