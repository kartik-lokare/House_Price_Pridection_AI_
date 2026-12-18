import os
import requests
import streamlit as st

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://localhost:8000"
)

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")

st.write(
    "Enter the house details to predict its estimated price."
)


@st.cache_data(ttl=300)
def get_suburbs():

    response = requests.get(
        f"{BACKEND_URL}/suburbs",
        timeout=30
    )

    response.raise_for_status()

    return response.json()["suburbs"]


try:

    suburbs = get_suburbs()

except requests.RequestException as error:

    st.error(f"Backend connection failed: {error}")
    st.stop()


with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        suburb = st.selectbox(
            "Suburb",
            suburbs
        )

        house_type = st.selectbox(
            "Type",
            [
                "House",
                "Unit",
                "Townhouse"
            ]
        )

        rooms = st.number_input(
            "Rooms",
            min_value=1,
            max_value=16,
            value=3
        )

        bathroom = st.number_input(
            "Bathroom",
            min_value=0,
            max_value=12,
            value=1
        )

    with col2:

        car = st.number_input(
            "Car Spaces",
            min_value=0,
            max_value=10,
            value=1
        )

        landsize = st.number_input(
            "Landsize",
            min_value=0,
            max_value=5000,
            value=300
        )

        building_area = st.number_input(
            "Building Area (Optional, 0 if unknown)",
            min_value=0,
            max_value=1000,
            value=0
        )

        year_built = st.number_input(
            "Year Built (Optional, 0 if unknown)",
            min_value=0,
            max_value=2018,
            value=0
        )

    submit = st.form_submit_button(
        "Predict House Price"
    )


if submit:

    input_data = {

        "suburb": suburb,
        "type": house_type,
        "rooms": rooms,
        "bathroom": bathroom,
        "car": car,
        "landsize": landsize,

        "building_area": (
            building_area if building_area > 10 else None
        ),

        "year_built": (
            year_built if year_built > 1800 else None
        )
    }

    try:

        response = requests.post(
            f"{BACKEND_URL}/predict",
            json=input_data,
            timeout=30
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction Successful!")

            st.metric(
                "Predicted House Price",
                f"AUD ${result['predicted_price']:,.2f}"
            )

        else:

            st.error(response.text)

    except requests.RequestException as error:

        st.error(f"Backend connection failed: {error}")


st.divider()

st.caption(
    "House Price Prediction | Gradient Boosting Regression"
)
