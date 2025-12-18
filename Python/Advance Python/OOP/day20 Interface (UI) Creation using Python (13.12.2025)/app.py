import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai
import os

load_dotenv()

# Configure page settings
st.set_page_config(page_title="NLP Project UI",page_icon="🤖", layout="wide")

class NLPModel:
    def get_model(self):
        try:
            genai.configure(api_key=os.getenv("gemini_api_key"))
            model=genai.GenerativeModel("gemini-2.5-flash")
            return model
        except Exception as e:
            st.error(f"Error configuring model: {e}")
            return None
        
def main():
    st.title("NLP Application",)
    # Initialize session state
    if 'database' not in st.session_state:
        st.session_state.database={}
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in=False
    if 'current_user' not in st.session_state:
        st.session_state.current_user=None

    with st.sidebar:
        st.header("Navigation")
        if not st.session_state.logged_in:
            option=st.radio("Choose option:",["Login","Register"])
        else:
            st.success(f"Wellcome, {st.session_state.database[st.session_state.current_user]['name']}!")
            if st.button("Logout"):
                st.session_state.logged_in=False
                st.session_state.current_user=None
                st.rerun()
    
    if not st.session_state.logged_in:
        if option=="Register":
            st.subheader("Create a New Account")
            with st.form("register_form"):
                name=st.text_input("Name")
                email=st.text_input("Email")
                password=st.text_input("Password",type="password")
                submit=st.form_submit_button("Register")
            
            if submit:
                if email in st.session_state.database:
                    st.error("Email already exists!")
                elif name and email and password:
                    st.session_state.database[email]={'name': name, 'password': password}
                    st.success("Registration Succesfull! Please Login.")
                else:
                    st.warning("Please fill up form")
        elif option=="Login":
            st.subheader("Login here")
            with st.form("login_form"):
                email=st.text_input("Email")
                password=st.text_input("Password", type="password")
                submit=st.form_submit_button("Login")

                if submit:
                    if email in st.session_state.database:
                        if st.session_state.database[email]['password']==password:
                            st.session_state.logged_in=True
                            st.session_state.current_user=email
                            st.success("Login Succcessful!")
                            st.rerun()
                        else:
                            st.error("InCorrect Password")
                    else:
                        st.error("Email not found, please register")
    else:
        st.subheader("NLP Features")
        features=st.selectbox("Select a Service",["Sentiment analysis",
                                                  "Language Detection", 
                                                  "Language Translation",
                                                  "Summerize Text",
                                                  "Grammar & Spelling Correction",
                                                  "Keyword Extraction",
                                                  "Tone Detection",
                                                  "Question Answering",
                                                  "Code Correction"
                                                  ])

        nlp=NLPModel()
        model=nlp.get_model()

        if features == "Sentiment analysis":
            st.info("Analyze the sentiment of sentence.")
            user_text=st.text_area("Enter text for your sentiment analysis")
            if st.button("Analyze Sentiment"):
                if user_text:
                    with st.spinner("Analyzing..."):
                        response=model.generate_content(f"Give me the sentiment of this sentence: {user_text}")
                        st.write("### Result: ")
                        st.write(response.text)
                else:
                    st.warning("Please Enter some text.")
        
        elif features == "Language Translation":
            st.info("Translate text to Bangla.")
            user_text = st.text_area("Enter text to translate")
            if st.button("Translate"):
                if user_text:
                    with st.spinner("Translating..."):
                        response = model.generate_content(f"Give me Bangla transilation of this sentence: {user_text}")
                        st.write("### Result:")
                        st.write(response.text)
                else:
                    st.warning("Please enter some text.")

        elif features=="Language Detection":
            st.info("Detect language")
            user_text=st.text_area("Enter your language")
            if st.button("Detect Language"):
                if user_text:
                    with st.spinner("Detecting..."):
                        response=model.generate_content(f"Detect the language of this text, text is: {user_text}")
                        st.write("### Result: ")
                        st.write(response.text)
                else:
                    st.warning(f"Please enter your text")

        elif features=="Summerize Text":
            st.info("Text Summerization")
            user_text=st.text_area("Enter your text")
            if st.button("Text Summerize"):
                if user_text:
                    with st.spinner("Summerizing..."):
                        response=model.generate_content(f"Summarize the following text:, text is: {user_text}")
                        st.write("### Result: ")
                        st.write(response.text)
                else:
                    st.warning(f"Please enter your text")
        
        elif features=="Grammar & Spelling Correction":
            st.info("Grammar & Spelling Correction")
            user_text=st.text_area("Enter your Grammar or Spelling")
            if st.button("Correction"):
                if user_text:
                    with st.spinner("Correcting..."):
                        response=model.generate_content(f"Correct grammar and spelling of this text:, text is: {user_text}")
                        st.write("### Result: ")
                        st.write(response.text)
                else:
                    st.warning(f"Please enter your text")

        elif features == "Keyword Extraction":
            st.info("Extract important keywords from text")
            user_text = st.text_area("Enter your text")
            if st.button("Extract Keywords"):
                if user_text:
                    with st.spinner("Extracting..."):
                        response = model.generate_content(
                            f"Extract important keywords from the following text as a bullet list:\n{user_text}"
                        )
                        st.write("### Result:")
                        st.write(response.text)
                else:
                    st.warning("Please enter your text")

        elif features == "Tone Detection":
            st.info("Detect the tone of the text")
            user_text = st.text_area("Enter your text")
            if st.button("Detect Tone"):
                if user_text:
                    with st.spinner("Detecting..."):
                        response = model.generate_content(
                            f"Detect the tone of this text (formal, informal, polite, angry, happy, sad etc):\n{user_text}"
                        )
                        st.write("### Result:")
                        st.write(response.text)
                else:
                    st.warning("Please enter your text")

        elif features == "Question Answering":
            st.info("Answer questions based on a passage")
            question = st.text_area("Enter your Question")
            if st.button("Get Answer"):
                if question:
                    with st.spinner("Answering..."):
                        response = model.generate_content(
                            f"Answer the question.\n\nQuestion:\n{question}"
                        )
                        st.write("### Answer:")
                        st.write(response.text)
                else:
                    st.warning("Please enter both passage and question")

        elif features == "Code Correction":
            st.info("Correct and improve your code")

            language = st.selectbox(
                "Select Programming Language",
                ["Python", "C", "C++", "Java", "JavaScript"]
            )

            user_code = st.text_area(
                "Paste your code here",
                height=250
            )

            if st.button("Correct Code"):
                if user_code:
                    with st.spinner("Correcting code..."):
                        response = model.generate_content(
                            f"""
                                You are an expert {language} programmer.
                                Correct the following code.
                                Fix syntax errors, logical errors, and improve readability.
                                Explain briefly what was corrected.

                                Code:
                                {user_code}
                                """
                        )
                        st.write("### Corrected Code & Explanation")
                        st.write(response.text)
                else:
                    st.warning("Please paste your code")





if __name__=="__main__":
    main()