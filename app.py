import streamlit as st
from modules.data_loader import load_data
from modules.model_trainer import train_model
from modules.visualizer import show_mse
from modules.utils import log_message, handle_error, format_currency

st.set_page_config(page_title="Real Estate Price Prediction", layout="centered")

st.title("Real Estate Price Prediction")
st.write("Upload housing data to train a price prediction model.")

# Initialize session state
if "trained_model" not in st.session_state:
    st.session_state.trained_model = None
if "features" not in st.session_state:
    st.session_state.features = []

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        df = load_data(uploaded_file)
        log_message("Dataset loaded.")
        st.write("Preview of data:", df.head())
        
        features = st.multiselect("Select features for price prediction", df.columns.tolist(), default=df.columns[:-1].tolist())
        target = st.selectbox("Select target column (price)", df.columns, 
                              index=df.columns.get_loc("price") if "price" in df.columns else 0)
        
        if st.button("Train Model"):
            log_message("Training Linear Regression model.")
            model, mse = train_model(df, features, target)
            st.session_state.trained_model = model
            st.session_state.features = features
            show_mse(mse)
            st.success("Model trained successfully.")
            
        if st.session_state.trained_model:
            st.write("### Predict New Price")
            input_data = []
            for feature in st.session_state.features:
                val = st.number_input(f"Enter value for {feature}", value=float(df[feature].mean()))
                input_data.append(val)
            if st.button("Predict Price"):
                predicted = st.session_state.trained_model.predict([input_data])[0]
                st.write(f"Predicted Price: {format_currency(predicted)}")
    except Exception as e:
        handle_error(e)
