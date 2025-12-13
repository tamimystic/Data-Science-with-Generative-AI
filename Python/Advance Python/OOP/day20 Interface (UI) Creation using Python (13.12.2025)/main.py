import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

class GeminiModel:
    def __init__(self):
        pass
    
    def modelInitialize(self):
        try:
            self.geminiApiKey=os.getenv("gemini_api_key")
            genai.configure(api_key=self.geminiApiKey)
            model=genai.GenerativeModel("gemini-2.5-flash")
            #self.response=self.model.generate_content("tell me world best 3 footballer name")
            #print(self.response.text)
            return model
        except Exception as e:
            print(e)

class AIresponse(GeminiModel):
    def __init__(self):
        super().__init__()
        self.__database={}
        
    def first_menu(self):
        first_input = input("""
        Hi! How would you like to proceed?

            1. Not a member? Register
            2. Already a member? Login
            3. Exit
                            
            """)
        if first_input=="1":
            self.__register()
        elif first_input=="2":
            self.__login()
        else:
            exit()

    def second_menu(self):
        second_input = input("""
        Hi! How would you like to proceed?

        1. Sentiment Analysis
        2. Language Transilation
        3. Language Detection
        4. exit
        """)

        if second_input=="1":
            self.__sentimentAnalysis()
        elif second_input=="2":
            self.__languagetransilation()
        elif second_input=="3":
            self.__languagedetection()
        else:
            print("Invalid")
            exit()
    
    def __sentimentAnalysis(self):
        user_input = input("Enter your sentence: ")


        user_input = f"""
        Analyze the sentiment of the following text and give result as:
        - Sentiment: Positive / Negative / Neutral
        - Short reason

        Text: "{user_input}"
        """
        model=super().modelInitialize()
        reponse=model.generate_content(user_input)
        print(reponse.text)
        self.second_menu()

    def __languagetransilation(self):
        user_input = input("Enter your sentence: ")


        user_input = f"""
        Translate the following sentence into Bangla.

        Requirements:
        - Keep the meaning accurate
        - Keep tone and emotion intact
        - If the text contains names, do not translate the name

        Text: "{user_input}"

        Give only the translated Bangla sentence in output.
        """
        model=super().modelInitialize()
        reponse=model.generate_content(user_input)
        print(reponse.text)
        self.second_menu()

    def __languagedetection(self):
        user_text = input("Enter your text: ")
        model = super().modelInitialize()
        response = model.generate_content(f"Detect the language of this sentence: {user_text}")
        results = response.text
        print(results)
        self.second_menu()


    def __register(self):
        name=input("Enter your name: ")
        email=input("Enter your email: ")
        password=input("Enter your password: ")
        
        if email in self.__database:
            print("Invalid! Already have this email.")
            self.first_menu()
        else:
            self.__database[email]=[name,password]
            print("Registration successful")
            self.first_menu()
    
    def __login(self):
        email=input("Enter your email: ")
        password=input("Enter your password: ")

        if email in self.__database:
            if password==self.__database[email][1]:
                print("login successfull")
                self.second_menu()
            else:
                print("password incorrect")
                self.__login()
        else:
            print("Can't found your email")
            self.first_menu()


gmn=AIresponse()
gmn.first_menu()
    
