import streamlit as st
from dashboard import dashboard_section
from bids import bid_form
from seach_bids import search_bids
from analytics import analytics_section  

def main():
    st.set_page_config(page_title="Bid Management App", layout="wide")

    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Select a Page", ["Dashboard", "Create Bid", "Search Bids","Analytics", "Hawk AI", "Supporting Materials"])

    if page == "Dashboard":
        dashboard_section() 
    elif page == "Create Bid":
        bid_form() 
    elif page == "Search Bids":
        search_bids() 
    elif page == "Analytics":
        analytics_section() 
    elif page == "Hawk AI":
        st.title("📝 Navigating to Hawk AI")
    elif page == "Supporting Materials":
         st.title("📝 Loading Supporitng Documents")

if __name__ == "__main__":
    main()
