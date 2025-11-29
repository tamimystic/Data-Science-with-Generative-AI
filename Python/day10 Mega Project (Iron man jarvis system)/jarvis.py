import speech_recognition as sr
import pyttsx3
import logging
import datetime
import subprocess
import webbrowser
import pywhatkit
import os
import google.generativeai as genai
import time
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# =================== LOAD ENV ===================
from dotenv import load_dotenv
load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_KEY")
WHATSAPP_PROFILE_DIR = os.getenv("WHATSAPP_PROFILE_DIR")
WHATSAPP_PROFILE_NAME = os.getenv("WHATSAPP_PROFILE_NAME")
CHROME_DRIVER_PATH = os.getenv("CHROME_DRIVER_PATH")
VOICE_NAME = os.getenv("VOICE_NAME", "David")

# =================== LOGGING ===================
os.makedirs("logging", exist_ok=True)
logging.basicConfig(
    filename="logging/information.log",
    format="[%(asctime)s] %(levelname)s - %(message)s",
    level=logging.INFO
)

# =================== SPEECH ENGINE ===================
engine = pyttsx3.init("sapi5")
engine.setProperty("rate", 150)
voices = engine.getProperty("voices")
for v in voices:
    if VOICE_NAME.lower() in v.name.lower():
        engine.setProperty("voice", v.id)
        break

def speek(text):
    engine.say(text)
    engine.runAndWait()

# =================== VOICE INPUT ===================
def gettingVoice():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1.0
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language='en-in')
        print(f"You said: {text}")
        return text
    except:
        speek("I did not understand")
        return "none"

# =================== AI ===================
def gemini_model(user_input):
    genai.configure(api_key=GEMINI_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")

    system_instruction = (
        "Your name is Tamimystic. "
        "Your creator and boss is Tamim. "
        "Always answer briefly, clearly, and in 1–2 lines maximum."
    )

    prompt = f"{system_instruction}\nUser: {user_input}\nTamimystic:"

    response = model.generate_content(prompt)
    text = response.text.strip()

    if len(text.split()) > 25:
        text = "Here’s a short answer: " + " ".join(text.split()[:20]) + "..."

    return text


# =================== GLOBALS ===================
whatsapp_driver = None
unread_list = []

# =================== OPEN WHATSAPP ===================
def open_whatsapp():
    global whatsapp_driver
    try:
        chrome_options = Options()
        chrome_options.add_argument(f"user-data-dir={WHATSAPP_PROFILE_DIR}")
        chrome_options.add_argument(f"profile-directory={WHATSAPP_PROFILE_NAME}")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")

        service = Service(CHROME_DRIVER_PATH)
        whatsapp_driver = webdriver.Chrome(service=service, options=chrome_options)
        whatsapp_driver.get("https://web.whatsapp.com")

        speek("Opening WhatsApp, please wait.")
        time.sleep(8)
        return True
    except Exception as e:
        print("Error:", e)
        speek("Unable to open WhatsApp.")
        return False

# =================== CHECK UNREAD ===================
def check_unread():
    global unread_list, whatsapp_driver
    unread_list = []

    if whatsapp_driver is None:
        if not open_whatsapp():
            return "Cannot check WhatsApp now."

    time.sleep(3)

    try:
        unread_badges = whatsapp_driver.find_elements(
            By.XPATH, "//span[contains(@aria-label,'unread')]"
        )

        if len(unread_badges) == 0:
            return "Sir, you have no unread messages."

        for badge in unread_badges:
            try:
                chat_row = badge.find_element(By.XPATH, "./ancestor::div[@role='row']")
                sender = chat_row.find_element(By.XPATH, ".//span[@title]").get_attribute("title")
                unread_list.append(sender)
            except:
                pass

        unread_list = list(set(unread_list))
        return f"Sir, you have unread messages from {len(unread_list)} chats."

    except:
        return "I cannot read WhatsApp messages right now."

# =================== WHO SENT ===================
def who_sent():
    global unread_list
    if len(unread_list) == 0:
        return "Sir, please check unread messages first."

    return "Unread messages sent by: " + ", ".join(unread_list)

# =================== CLOSE WHATSAPP ===================
def close_whatsapp():
    global whatsapp_driver
    if whatsapp_driver:
        whatsapp_driver.quit()
        whatsapp_driver = None
        return "WhatsApp closed."
    return "WhatsApp is not open."

# =================== WELCOME ===================
def wellcome():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        speek("Good morning sir.")
    elif 12 <= hour < 17:
        speek("Good afternoon sir.")
    elif 17 <= hour < 21:
        speek("Good evening sir.")
    else:
        speek("Hello sir.")

# =================== MAIN LOOP ===================
wellcome()

while True:
    voice = gettingVoice().lower()
    if voice == "none":
        continue

    # ------------ WhatsApp Commands (ONLY THESE 4) ------------
    if "open whatsapp" in voice:
        open_whatsapp()

    elif "any message from whatsapp" in voice:
        speek(check_unread())

    elif "who sent" in voice:
        speek(who_sent())

    elif "close whatsapp" in voice:
        speek(close_whatsapp())

    # ------------ Other Tools (UNCHANGED) ------------
    elif "open calculator" in voice:
        subprocess.Popen("calc.exe")
        speek("Opening calculator")

    elif "close calculator" in voice:
        os.system("taskkill /f /im calc.exe")
        speek("Closing calculator")

    elif "open google" in voice:
        speek("What should I search?")
        s = gettingVoice().lower()
        webbrowser.open(f"https://www.google.com/search?q={s}")

    elif "youtube" in voice:
        v = voice.replace("play on youtube", "").strip()
        pywhatkit.playonyt(v)
        speek(f"Playing {v}")

    elif "exit" in voice:
        speek("Ok sir, exiting.")
        break

    # ------------ AI Response ------------
    else:
        speek(gemini_model(voice))
