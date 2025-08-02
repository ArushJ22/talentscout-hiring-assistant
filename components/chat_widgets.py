"""
Custom Streamlit components for chatbot UI.
"""
import streamlit as st

def show_exit_button():
    return st.button("End Conversation")

def show_fallback_message():
    st.warning("Sorry, I didn't understand that. Please try again or click 'End Conversation'.")
