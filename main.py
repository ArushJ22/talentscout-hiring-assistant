import streamlit as st
import re
from components.chat_widgets import show_exit_button, show_fallback_message
from utils.data_handler import save_candidate_data
from utils.llm_client import generate_questions_gemini, analyze_sentiment_gemini

st.set_page_config(page_title="TalentScout Hiring Assistant", layout="centered")

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "candidate_info" not in st.session_state:
    st.session_state.candidate_info = {}
if "tech_stack" not in st.session_state:
    st.session_state.tech_stack = ""
if "questions" not in st.session_state:
    st.session_state.questions = []

def greet_user():
    st.markdown("""
    ## Welcome to TalentScout!
    I am your Hiring Assistant chatbot. I'll help you with the initial screening process. Let's get started!
    """)

def collect_candidate_info():
    with st.form("candidate_info_form"):
        full_name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        experience = st.number_input("Years of Experience", min_value=0, max_value=50, step=1)
        position = st.text_input("Desired Position(s)")
        location = st.text_input("Current Location")
        submitted = st.form_submit_button("Submit")
    if submitted:
        info = {
            "Full Name": full_name,
            "Email": email,
            "Phone": phone,
            "Experience": experience,
            "Position": position,
            "Location": location
        }
        st.session_state.candidate_info = info
        st.success("Candidate information submitted!")
        return info
    return st.session_state.candidate_info if st.session_state.candidate_info else None

def prompt_for_tech_stack():
    tech_stack = st.text_area(
        "Please specify your tech stack (e.g., Python, Django, PostgreSQL, Docker)",
        value=st.session_state.tech_stack
    )
    if st.button("Submit Tech Stack"):
        st.session_state.tech_stack = tech_stack
        st.success("Tech stack submitted!")
        return tech_stack
    return st.session_state.tech_stack if st.session_state.tech_stack else None

def select_language():
    lang = st.selectbox("Select your preferred language", ["en", "es", "fr", "de", "hi", "zh"])
    st.session_state.language = lang
    return lang

def generate_technical_questions(tech_stack, language="en"):
    if not tech_stack:
        return []
    return generate_questions_gemini(tech_stack, language)

def main():
    st.markdown("<style>div.stButton > button {background-color: #4CAF50; color: white;}</style>", unsafe_allow_html=True)
    greet_user()
    candidate_info = collect_candidate_info()
    if candidate_info:
        lang = select_language()
        tech_stack = prompt_for_tech_stack()
        if tech_stack:
            questions = generate_technical_questions(tech_stack, lang)
            st.session_state.questions = questions

            if questions:
                st.markdown("---")
                st.subheader("Technical Questions")

                
                filtered_questions = []
                for q in questions:
                    q_lower = q.strip().lower()
                    
                    if re.match(r"^\d+\. ", q.strip()):
                        continue
                    
                    if "rationale:" in q_lower:
                        continue
                   
                    if q_lower.startswith(("okay", "here are", "these questions", "option")):
                        continue
                   
                    if "question:" in q_lower or (len(q.strip()) > 15 and q.strip().endswith("?")):
                       
                        cleaned = re.sub(r"^\*?\s*question:\s*", "", q.strip(), flags=re.IGNORECASE)
                        cleaned = cleaned.strip('"')
                        if len(cleaned) >= 20:
                            filtered_questions.append(cleaned)

                if filtered_questions:
                    answers = []
                    sentiments = []

                    with st.form("answers_form"):
                        for idx, q in enumerate(filtered_questions, 1):
                            st.markdown(f"**Q{idx}. {q}**")
                            ans = st.text_area(f"Your Answer to Q{idx}", key=f"answer_{idx}")
                            answers.append(ans)
                        submitted = st.form_submit_button("Submit Answers")


                    if submitted:
                        st.success("Your answers have been submitted!")
                        for ans in answers:
                            sentiment = analyze_sentiment_gemini(ans, lang)
                            sentiments.append(sentiment)

                        save_candidate_data(candidate_info, tech_stack, answers)

                        st.info("Thank you for completing the initial screening! We will contact you with next steps.")
                        st.markdown("---")
                        st.subheader("Sentiment Analysis of Your Answers")
                        for idx, sentiment in enumerate(sentiments, 1):
                            st.write(f"Q{idx} Sentiment: {sentiment}")
                else:
                    st.warning("No valid technical questions were generated. Try a different tech stack.")

                st.markdown("---")
                if show_exit_button():
                    st.info("Conversation ended. Thank you!")
                    st.stop()

if __name__ == "__main__":
    main()
