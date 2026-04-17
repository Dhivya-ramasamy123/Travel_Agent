import streamlit as st
from src.core.planner import TravelPlanner
from dotenv import load_dotenv
load_dotenv()


st.set_page_config(page_title="AI Travel Planning")
st.title("AI Travel Itineary Planner")
st.write("Plan your day trip by enternig your city and interests")

# creating form for user query

with st.form("planner_form"):
    city=st.text_input("Enter the city name for your trip ")
    interests=st.text_input("Enter the interests in comma- separated fomat")
    submitted=st.form_submit_button("Generate Itineary")

    if submitted:
        if city and interests:
            planner=TravelPlanner() 
            planner.set_city(city)
            planner.set_interests(interests)
            itineary=planner.create_itineary()

            st.subheader("Your Itineary")
            st.markdown(itineary)
        else:
            st.warning("Please fil city and ineterests for you trip")