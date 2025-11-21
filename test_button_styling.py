import streamlit as st

# Custom CSS for modern styling
st.markdown("""
<style>
    /* Button styling - Modern light blue with rounded corners */
    .stButton > button {
        background-color: #4A90E2;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 16px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .stButton > button:hover {
        background-color: #357ABD;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.15);
    }
    
    .stButton > button:active {
        transform: translateY(0);
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

st.title("Button Styling Test")

if st.button("Send Email"):
    st.success("Button styling is working correctly!")