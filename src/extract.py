import pandas as pd 
from pathlib import Path
from bs4 import BeautifulSoup
import json
import html
import streamlit as st
import requests
from streamlit.errors import StreamlitDuplicateElementKey

def file_to_str(path):
    page_text = Path(path).read_text(encoding="utf-8")
    return page_text

def load_ld_blocks(page_text):
    soup = BeautifulSoup(page_text, 'html.parser')

    ld_blocks = soup.find_all('script', type = "application/ld+json" )
    ld_parsed = []
    ld_flattened = []

    for block in ld_blocks:
        ld_flattened.append(block.get_text())
    for block in ld_flattened:
        parsed_block = json.loads(block)
        ld_parsed.append(parsed_block)
    return ld_parsed

def find_recipe(graph):
    recipe = None
    if isinstance(graph, list):
         items = graph
    elif "@graph" in graph:
         items = graph["@graph"]
    else:
         items = [graph]

    for item in items:
        if not isinstance(item, dict):
            continue
        item_type = item.get("@type", "none")
        if isinstance(item_type, str):
            match  = item_type == "Recipe"
        
        else:
            match = "Recipe" in item_type
        
        if match:
            recipe = item
    return recipe
    

def get_steps(recipe):

    all_steps = []
    for sections in recipe["recipeInstructions"]:
        if sections.get("@type") == "HowToStep":
            all_steps.append(sections['text'])    
        elif sections.get('@type') == "HowToSection":
            for step in sections['itemListElement']:
                all_steps.append(step['text'])
        else:
             continue
    return all_steps

def steps_from_page(path):
    blocks = load_ld_blocks(file_to_str(path))
    steps = get_steps(find_recipe(blocks[0]))
    return steps

def summarize_page(path): #call this function with the file path to the recipes .HTML content
    blocks = load_ld_blocks(file_to_str(path))
    recipe = find_recipe(blocks[0])
    nutritionBool = "nutrition" in recipe
    page_data ={"Name": html.unescape(recipe["name"]), "Step count": len(steps_from_page(path)), "Ingredients": len(recipe["recipeIngredient"]), "Has Nutrition": nutritionBool}
    return page_data

def read_recipe_from_input(siteText):
        #store the ld_blocks of site data
        blocks = load_ld_blocks(siteText)
        try:
        #locate recipe dictionary within @graph
            recipe = find_recipe(blocks[0])
        except IndexError:
            st.error("Sorry! No recipe data found for this webpage. Please try another.")
            return

        #locate recipe steps
        steps = get_steps(recipe)
        #display recipe name
        #display name, ingredients and steps
        st.subheader(recipe['name'])
        try:
            for i, ingredient in enumerate(recipe["recipeIngredient"]):
                st.checkbox(label=ingredient, key = f"ingredient_{i}")
            for i, step in enumerate(steps, start=1):
                        st.text(f"{i}. {step}")
        except StreamlitDuplicateElementKey:
            st.error("Only 1 recipe at a time!")
