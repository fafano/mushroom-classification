import streamlit as st
import pandas as pd
import joblib


# --------------------------------
# Page Title
# --------------------------------

st.write("""
# 🍄 Mushroom Prediction App

This app predicts whether a mushroom is **Edible** or **Poisonous**!
""")


# --------------------------------
# Load Model
# --------------------------------

model = joblib.load("mushroom_model.pkl")


# --------------------------------
# Sidebar
# --------------------------------

st.sidebar.header("Mushroom Features")


def user_input_features():

    # -----------------------------
    # Cap Shape
    # -----------------------------

    cap_shape = st.sidebar.selectbox(
        "Cap Shape",
        [
            "Bell",
            "Conical",
            "Convex",
            "Flat",
            "Knobbed",
            "Sunken"
        ]
    )

    cap_shape_map = {
        "Bell": "b",
        "Conical": "c",
        "Convex": "x",
        "Flat": "f",
        "Knobbed": "k",
        "Sunken": "s"
    }


    # -----------------------------
    # Cap Surface
    # -----------------------------

    cap_surface = st.sidebar.selectbox(
        "Cap Surface",
        [
            "Fibrous",
            "Grooves",
            "Scaly",
            "Smooth"
        ]
    )

    cap_surface_map = {
        "Fibrous": "f",
        "Grooves": "g",
        "Scaly": "y",
        "Smooth": "s"
    }


    # -----------------------------
    # Cap Color
    # -----------------------------

    cap_color = st.sidebar.selectbox(
        "Cap Color",
        [
            "Brown",
            "Buff",
            "Cinnamon",
            "Gray",
            "Green",
            "Pink",
            "Purple",
            "Red",
            "White",
            "Yellow"
        ]
    )

    cap_color_map = {
        "Brown": "n",
        "Buff": "b",
        "Cinnamon": "c",
        "Gray": "g",
        "Green": "r",
        "Pink": "p",
        "Purple": "u",
        "Red": "e",
        "White": "w",
        "Yellow": "y"
    }


    # -----------------------------
    # Bruises
    # -----------------------------

    bruises = st.sidebar.selectbox(
        "Bruises",
        [
            "Yes",
            "No"
        ]
    )

    bruises_map = {
        "Yes": "t",
        "No": "f"
    }


    # -----------------------------
    # Odor
    # -----------------------------

    odor = st.sidebar.selectbox(
        "Odor",
        [
            "Almond",
            "Anise",
            "Creosote",
            "Fishy",
            "Foul",
            "Musty",
            "None",
            "Pungent",
            "Spicy"
        ]
    )

    odor_map = {
        "Almond": "a",
        "Anise": "l",
        "Creosote": "c",
        "Fishy": "y",
        "Foul": "f",
        "Musty": "m",
        "None": "n",
        "Pungent": "p",
        "Spicy": "s"
    }


    # -----------------------------
    # Gill Attachment
    # -----------------------------

    gill_attachment = st.sidebar.selectbox(
        "Gill Attachment",
        [
            "Attached",
            "Descending",
            "Free",
            "Notched"
        ]
    )

    gill_attachment_map = {
        "Attached": "a",
        "Descending": "d",
        "Free": "f",
        "Notched": "n"
    }


    # -----------------------------
    # Gill Spacing
    # -----------------------------

    gill_spacing = st.sidebar.selectbox(
        "Gill Spacing",
        [
            "Close",
            "Crowded",
            "Distant"
        ]
    )

    gill_spacing_map = {
        "Close": "c",
        "Crowded": "w",
        "Distant": "d"
    }


    # -----------------------------
    # Gill Size
    # -----------------------------

    gill_size = st.sidebar.selectbox(
        "Gill Size",
        [
            "Broad",
            "Narrow"
        ]
    )

    gill_size_map = {
        "Broad": "b",
        "Narrow": "n"
    }


    # -----------------------------
    # Gill Color
    # -----------------------------

    gill_color = st.sidebar.selectbox(
        "Gill Color",
        [
            "Black",
            "Brown",
            "Buff",
            "Chocolate",
            "Gray",
            "Green",
            "Orange",
            "Pink",
            "Purple",
            "Red",
            "White",
            "Yellow"
        ]
    )

    gill_color_map = {
        "Black": "k",
        "Brown": "n",
        "Buff": "b",
        "Chocolate": "h",
        "Gray": "g",
        "Green": "r",
        "Orange": "o",
        "Pink": "p",
        "Purple": "u",
        "Red": "e",
        "White": "w",
        "Yellow": "y"
    }


    # -----------------------------
    # Stalk Shape
    # -----------------------------

    stalk_shape = st.sidebar.selectbox(
        "Stalk Shape",
        [
            "Enlarging",
            "Tapering"
        ]
    )

    stalk_shape_map = {
        "Enlarging": "e",
        "Tapering": "t"
    }


    # -----------------------------
    # Stalk Root
    # -----------------------------

    stalk_root = st.sidebar.selectbox(
        "Stalk Root",
        [
            "Bulbous",
            "Club",
            "Cup",
            "Equal",
            "Rhizomorphs",
            "Rooted",
            "Unknown"
        ]
    )

    stalk_root_map = {
        "Bulbous": "b",
        "Club": "c",
        "Cup": "u",
        "Equal": "e",
        "Rhizomorphs": "z",
        "Rooted": "r",
        "Unknown": "?"
    }


    # -----------------------------
    # Stalk Surface Above Ring
    # -----------------------------

    stalk_surface_above_ring = st.sidebar.selectbox(
        "Stalk Surface Above Ring",
        [
            "Fibrous",
            "Scaly",
            "Silky",
            "Smooth"
        ]
    )

    stalk_surface_above_ring_map = {
        "Fibrous": "f",
        "Scaly": "y",
        "Silky": "k",
        "Smooth": "s"
    }


    # -----------------------------
    # Stalk Surface Below Ring
    # -----------------------------

    stalk_surface_below_ring = st.sidebar.selectbox(
        "Stalk Surface Below Ring",
        [
            "Fibrous",
            "Scaly",
            "Silky",
            "Smooth"
        ]
    )

    stalk_surface_below_ring_map = {
        "Fibrous": "f",
        "Scaly": "y",
        "Silky": "k",
        "Smooth": "s"
    }


    # -----------------------------
    # Stalk Color Above Ring
    # -----------------------------

    stalk_color_above_ring = st.sidebar.selectbox(
        "Stalk Color Above Ring",
        [
            "Brown",
            "Buff",
            "Cinnamon",
            "Gray",
            "Orange",
            "Pink",
            "Red",
            "White",
            "Yellow"
        ]
    )

    stalk_color_above_ring_map = {
        "Brown": "n",
        "Buff": "b",
        "Cinnamon": "c",
        "Gray": "g",
        "Orange": "o",
        "Pink": "p",
        "Red": "e",
        "White": "w",
        "Yellow": "y"
    }


    # -----------------------------
    # Stalk Color Below Ring
    # -----------------------------

    stalk_color_below_ring = st.sidebar.selectbox(
        "Stalk Color Below Ring",
        [
            "Brown",
            "Buff",
            "Cinnamon",
            "Gray",
            "Orange",
            "Pink",
            "Red",
            "White",
            "Yellow"
        ]
    )

    stalk_color_below_ring_map = {
        "Brown": "n",
        "Buff": "b",
        "Cinnamon": "c",
        "Gray": "g",
        "Orange": "o",
        "Pink": "p",
        "Red": "e",
        "White": "w",
        "Yellow": "y"
    }


    # -----------------------------
    # Veil Type
    # -----------------------------

    veil_type = st.sidebar.selectbox(
        "Veil Type",
        [
            "Partial"
        ]
    )

    veil_type_map = {
        "Partial": "p"
    }


    # -----------------------------
    # Veil Color
    # -----------------------------

    veil_color = st.sidebar.selectbox(
        "Veil Color",
        [
            "Brown",
            "Orange",
            "White",
            "Yellow"
        ]
    )

    veil_color_map = {
        "Brown": "n",
        "Orange": "o",
        "White": "w",
        "Yellow": "y"
    }


    # -----------------------------
    # Ring Number
    # -----------------------------

    ring_number = st.sidebar.selectbox(
        "Ring Number",
        [
            "None",
            "One",
            "Two"
        ]
    )

    ring_number_map = {
        "None": "n",
        "One": "o",
        "Two": "t"
    }


    # -----------------------------
    # Ring Type
    # -----------------------------

    ring_type = st.sidebar.selectbox(
        "Ring Type",
        [
            "Cobwebby",
            "Evanescent",
            "Flaring",
            "Large",
            "None",
            "Pendant",
            "Sheathing",
            "Zone"
        ]
    )

    ring_type_map = {
        "Cobwebby": "c",
        "Evanescent": "e",
        "Flaring": "f",
        "Large": "l",
        "None": "n",
        "Pendant": "p",
        "Sheathing": "s",
        "Zone": "z"
    }


    # -----------------------------
    # Spore Print Color
    # -----------------------------

    spore_print_color = st.sidebar.selectbox(
        "Spore Print Color",
        [
            "Black",
            "Brown",
            "Buff",
            "Chocolate",
            "Green",
            "Orange",
            "Purple",
            "White",
            "Yellow"
        ]
    )

    spore_print_color_map = {
        "Black": "k",
        "Brown": "n",
        "Buff": "b",
        "Chocolate": "h",
        "Green": "r",
        "Orange": "o",
        "Purple": "u",
        "White": "w",
        "Yellow": "y"
    }


    # -----------------------------
    # Population
    # -----------------------------

    population = st.sidebar.selectbox(
        "Population",
        [
            "Abundant",
            "Clustered",
            "Numerous",
            "Scattered",
            "Several",
            "Solitary"
        ]
    )

    population_map = {
        "Abundant": "a",
        "Clustered": "c",
        "Numerous": "n",
        "Scattered": "s",
        "Several": "v",
        "Solitary": "y"
    }


    # -----------------------------
    # Habitat
    # -----------------------------

    habitat = st.sidebar.selectbox(
        "Habitat",
        [
            "Grasses",
            "Leaves",
            "Meadows",
            "Paths",
            "Urban",
            "Waste",
            "Woods"
        ]
    )

    habitat_map = {
        "Grasses": "g",
        "Leaves": "l",
        "Meadows": "m",
        "Paths": "p",
        "Urban": "u",
        "Waste": "w",
        "Woods": "d"
    }


    # -----------------------------
    # Create DataFrame
    # -----------------------------

    data = {
        "cap-shape": cap_shape_map[cap_shape],
        "cap-surface": cap_surface_map[cap_surface],
        "cap-color": cap_color_map[cap_color],
        "bruises": bruises_map[bruises],
        "odor": odor_map[odor],
        "gill-attachment": gill_attachment_map[gill_attachment],
        "gill-spacing": gill_spacing_map[gill_spacing],
        "gill-size": gill_size_map[gill_size],
        "gill-color": gill_color_map[gill_color],
        "stalk-shape": stalk_shape_map[stalk_shape],
        "stalk-root": stalk_root_map[stalk_root],
        "stalk-surface-above-ring": stalk_surface_above_ring_map[stalk_surface_above_ring],
        "stalk-surface-below-ring": stalk_surface_below_ring_map[stalk_surface_below_ring],
        "stalk-color-above-ring": stalk_color_above_ring_map[stalk_color_above_ring],
        "stalk-color-below-ring": stalk_color_below_ring_map[stalk_color_below_ring],
        "veil-type": veil_type_map[veil_type],
        "veil-color": veil_color_map[veil_color],
        "ring-number": ring_number_map[ring_number],
        "ring-type": ring_type_map[ring_type],
        "spore-print-color": spore_print_color_map[spore_print_color],
        "population": population_map[population],
        "habitat": habitat_map[habitat]
    }


    features = pd.DataFrame(data, index=[0])

    return features


# --------------------------------
# Get User Input
# --------------------------------

df = user_input_features()


# --------------------------------
# Show User Input
# --------------------------------

st.subheader("User Input Parameters")

st.write(df)


# --------------------------------
# Prediction
# --------------------------------

prediction = model.predict(df)

prediction_proba = model.predict_proba(df)


# --------------------------------
# Show Prediction
# --------------------------------

st.subheader("Prediction")


if prediction[0] == "p":

    st.error("☠️ This mushroom is Poisonous!")

else:

    st.success("🍄 This mushroom is Edible!")


# --------------------------------
# Show Probability
# --------------------------------

st.subheader("Prediction Probability")

probability = prediction_proba[0].max()

st.write(f"{probability * 100:.2f}%")