# Modules Used
import operator
import time
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import instaloader
import pyttsx3
import requests
import speech_recognition as sr
import datetime
import os
import cv2
import random
from PyPDF2 import PdfReader
from requests import get
import wikipedia
import webbrowser
import pywhatkit as kit
import smtplib
import sys
import pyjokes
import pyautogui
from pywikihow import search_wikihow
from bs4 import BeautifulSoup
import psutil
import speedtest # pip install speedtest-cli
import alarm
import struct
import pyaudio
import pvporcupine

# verifying engine for voice command
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 200)


# function for speaking sentences
def speak(audio):
    engine.say(audio)
    print(audio)
    engine.runAndWait()


# Function for taking the command
def listen():
        r = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                print("listening...")
                r.pause_threshold = 1
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            try:
                print("Recognizing...")
                query = r.recognize_google(audio, language='en-in')
                print(f"user said:{query}")
            except Exception as e:
                speak("Say that again plz...")
                return "none"
        except:
            return ""
        query = query.lower()
        return query


# Function for greeting on startup
def wish():
    hour = int(datetime.datetime.now().hour)
    tt = time.strftime("%I : %M %p")

    if 8 < hour < 12:
        speak(f"Good Morning Sir, its {tt}")
    elif 12 <= hour < 16:
        speak(f"Good Afternoon Sir, its {tt}")
    else:
        speak(f"Good Evening Sir, its {tt}")
    speak("Myself Jarvis, How may i help you.")


# Function to fetch the latest news
def news():
    main_url = "https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=YOUR_API_KEY"
    main_page = requests.get(main_url).json()
    articles = main_page["articles"]
    head = []
    day = ["first", "second", "third", "forth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]
    for ar in articles:
        head.append(ar["title"])
    for i in range(len(day)):
        speak(f"Today's {day[i]} news is: {head[i]}")


# To read a PDF
def pdf_reader():
    speak("please tell me the file name saved in the folder")
    path = listen().lower()
    book = open(f"YOUR_FILE_PATH", "rb")
    reader = PdfReader(book)
    speak("Ok sir reading the book")
    speak("Please tell me the page number that I have to read?")
    query = listen().lower()
    pg = int(query)-1
    speak("please tell me at how much speed should i read at?")
    query2 = listen().lower()
    spd = int(query2)
    engine.setProperty('rate', spd)
    page = reader.pages[pg]
    text = page.extract_text()
    speak(text)


# Function for the program of jarvis
def program():
    # Using wish function
    wish()
    while True:
        # Using query to accept command
        query = listen()
        # To open command prompt
        if "open command" in query:
            speak("ok, opening command prompt")
            os.system("start cmd")
        # To close command prompt
        elif "close command" in query:
            speak("ok, closing command prompt")
            os.system("taskkill /f /im cmd.exe")
        # To open YouTube
        elif "open youtube" in query:
            webbrowser.open("https://www.youtube.com")
        # To open facebook
        elif "open facebook" in query:
            webbrowser.open("https://www.facebook.com")
        # To open instagram
        elif "open instagram" in query:
            webbrowser.open("https://www.instagram.com")
        # To search something on google
        elif "open google" in query:
            speak("Please tell me what I have to search?")
            cn = listen().lower()
            webbrowser.open(f"https://www.google.com/search?q={cn}")
        # To open camera
        elif "open camera" in query:
            speak("ok, opening camera")
            cap = cv2.VideoCapture(0)
            while True:
                a, img = cap.read()
                cv2.imshow('webcam', img)
                k = cv2.waitKey(50)
                if k == 27:
                    break
            cap.release()
            cv2.destroyAllWindows()
        # To close camera
        elif "close camera" in query:
            speak("ok, closing camera")
            os.system("taskkill /f /im webcam.exe")
        # To open any application
        elif "open" in query:
            try:
                query = query.replace("open ", "")
                print(query)
                path = f"YOUR_FILE_PATH"
                os.startfile(path)
                speak(f"Ok Opening {query}")
            except Exception as e:
                print(e)
                speak("Sorry, No File found")
        # To close any application
        elif "close" in query:
            try:
                query = query.replace("close", "")
                print(query)
                os.system(f"taskkill /f /im {query}.exe")
                speak(f"Ok closing {query}")
            except Exception as e:
                print(e)
                speak("Sorry, No Application found")
        # Just an interactive function
        elif "how are you" in query or "how r u" in query:
            speak("I am fine, thank you. How about you?")
            ask = listen()
            if "not fine" in ask or "not okay" in ask or "not ok" in ask:
                speak("I'm sorry to hear that")
                speak("Shall I play something")
                hear = listen()
                if "yes" in hear or "sure" in hear:
                    speak("Alright, I'll play a song for you")
                    music_dir = "music"
                    songs = os.listdir(music_dir)
                    rd = random.choice(songs)
                    os.startfile(os.path.join(music_dir, rd))
                    speak(f"Playing {rd}")
                elif "no" in hear or "later" in hear:
                    speak("Alright")
            elif "good" in ask or "fine" in ask:
                speak("That's great")
        # Just some Random info
        elif "something about yourself" in query:
            speak("Yeah sure!")
            speak("I am an automation program built to help the user and perform actions. I am designed using python, it's a simple program made using conditioning and can be modified easily.")
        # To play random music from computer
        elif "play music" in query:
            music_dir = "music"
            songs = os.listdir(music_dir)
            rd = random.choice(songs)
            os.startfile(os.path.join(music_dir, rd))
        # To find ip address
        elif "ip address" in query:
            ip = get("https://api.ipify.org").text
            speak(f"Your Ip is {ip}")
        # To search something on wikipedia
        elif "wikipedia" in query:
            speak("Searching Wikipedia....")
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=5)
            speak("According to wikipedia..")
            speak(result)
        # To send a whatsapp message
        elif "send a message" in query:
            speak("Whom should I send message to?")
            name = listen().lower()
            # To create contacts
            if name == "NAME1":
                no = "NUMBER1"
            elif name == "NAME2":
                no = "NUMBER2"
            elif name == "NAME3":
                no = "NUMBER3"
             else:
                speak("No, Such contact found")
            speak("What message should I send?")
            msg = listen().lower()
            hour = int(datetime.datetime.now().hour)
            minute = int(datetime.datetime.now().minute)
            send = minute + 2
            kit.sendwhatmsg(str(no), str(msg), hour, send)
            time.sleep(300)
            pyautogui.press("enter")
        # To play any song on youtube
        elif "play song on youtube" in query:
            speak("which song should i play?")
            sng = listen().lower()
            kit.playonyt(str(sng))
        # To send an email
        elif "send an email" in query:
            speak("sir, what should i send")
            query = listen().lower()
            # To send a file in email
            if "send a file" in query:
                email = "YOUR_BOT_MAIL"
                password = "YOUR_BOT_MAIL_PASSWORD"
                speak("whom should i send email to?")
                name = listen().lower()
                # To create contacts
                if name == "NAME1":
                    no = "EMAIL1"
                elif name == "NAME2":
                    no = "EMAIL2"
                elif name == "NAME3":
                    no = "EMAIL3"
                else:
                    speak("No, Such contact found")
                to = no
                speak("please tell me the subject of the mail")
                sub = listen().lower()
                speak("please tell me the message")
                message = listen().lower()
                speak("please tell the file name")
                query = listen().lower()
                speak("please tell the format")
                filetype = listen().lower()
                file = f"YOUR_FILE_PATH/{query}.{filetype}"

                speak("Please wait sending the mail right now")

                msg = MIMEMultipart()
                msg['From'] = email
                msg['To'] = to
                msg['Subject'] = sub

                msg.attach(MIMEText(message, "plain"))

                file_name = os.path.basename(file)
                attachment = open(file, "rb")
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header("Content-Disposition", "attachment; filename= %s" % file_name)

                msg.attach(part)

                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(email, password)
                text = msg.as_string()
                server.sendmail(email, to, text)
                server.quit()

                speak("Email has been successfully sent")
            # To send text
            else:
                email = "YOUR_BOT_MAIL"
                password = "YOUR_BOT_MAIL_PASSWORD"
                speak("whom should i send email to?")
                name = listen().lower()
                # To create contacts
                if name == "NAME1":
                    no = "EMAIL1"
                elif name == "NAME2":
                    no = "EMAIL2"
                elif name == "NAME3":
                    no = "EMAIL3"
                else:
                    speak("No, Such contact found")
                to = no
                speak("what should i say")
                message = listen().lower()

                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(email, password)
                server.sendmail(email, to, message)
                server.quit()

                speak("Email has been successfully sent")
        # To set an alarm
        elif "alarm" in query:
            speak("Please tell me the time to set alarm, for example, set alarm to 6:30 am")
            tt = listen()
            tt = tt.replace("set alarm to ", "")
            tt = tt.replace(".", "")
            tt = tt.upper()
            alarm.sound(tt)
        # To tell a joke
        elif "tell me a joke" in query or "tell me joke" in query or "tell joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)
        # To shut the system down
        elif "shut down the system" in query:
            os.system("shutdown /s /t 5")
        # To restart the system
        elif "restart the system" in query:
            os.system("shutdown /r /t 5")
        # To sleep the system
        elif "sleep the system" in query:
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        # To switch the tabs
        elif "switch the tab" in query:
            pyautogui.keyDown("alt")
            pyautogui.press("tab")
            time.sleep(1)
            pyautogui.keyUp("alt")
        # To tell the news
        elif "tell me the news" in query:
            speak("Ok, fetching the latest news please wait...")
            news()
        # To sleep the program
        elif "no thanks" in query or "go to sleep" in query or "you can sleep" in query or "get out" in query or "you may go now" in query:
            speak("Ok, I am going now, call me anytime you want.")
            break
        # To post on twitter
        elif "post something on twitter" in query:
            with open('TwitterBot.py', 'r') as f:
                exec(f.read())
        # To check your location
        elif "where are we" in query or "where am i" in query:
            speak("please wait, checking current location")
            try:
                ipAdd = requests.get('https://api.ipify.org').text
                print(ipAdd)
                url = 'https://get.geojs.io/v1/ip/geo/' + ipAdd + '.json'
                geo_requests = requests.get(url)
                geo_data = geo_requests.json()
                print(geo_data)
                city = geo_data['city']
                state = geo_data['region']
                country = geo_data['country']
                speak(f"Sir, we are in {city} city of {state} state of {country}.")
            except Exception as e:
                speak("Sorry, sir unable to fetch the details.")
                pass
        # To see anyone's insta profile
        elif "instagram profile" in query or "profile on instagram" in query:
            speak("sir plz tell me the username")
            usn = input("Please enter the username")
            webbrowser.open(f"https://www.instagram.com/{usn}")
            speak(f"sir here is the profile of {usn}")
            time.sleep(5)
            speak("Sir do you want me to download the profile")
            condition = listen().lower()
            # To download the profile picture or not
            if "yes" in condition:
                mod = instaloader.Instaloader()
                mod.download_profile(usn, profile_pic_only=True)
                speak("profile picture saved")
            else:
                pass
        # To take screenshot
        elif "take a screenshot" in query or "capture the screen" in query or "take screenshot" in query:
            speak("Please tell me what should i name the file?")
            name = listen().lower()
            speak("Please wait taking the screenshot")
            time.sleep(3)
            img = pyautogui.screenshot()
            img.save(f"{name}.png")
            speak("screenshot successfully saved")
        # To read any pdf
        elif "read a pdf" in query or "read pdf" in query:
            pdf_reader()
        # To Show or hide files
        elif "hide all files" in query or "hide this folder" in query or "visible for everyone" in query:
            speak("Sir please confirm shall I hide these files or make them visible?")
            condition = listen().lower()
            # To hide the files
            if "hide" in condition:
                os.system("attrib +h /s /d")
                speak("All files in this folder are now hidden")
            # To show file
            elif "visible" in condition:
                os.system("attrib -h /s /d")
                speak("All files in this folder are now visible")
            # To leave it
            elif "leave it" in condition or "leave for now" in condition:
                speak("Ok sir")
        # To perform mathematical calculation
        elif "calculate" in query or "calculation" in query:
            # Listen command
            r = sr.Recognizer()
            with sr.Microphone() as source:
                speak("plz tell sir what you want to calculate, example 1 plus one")
                print("listening...")
                r.adjust_for_ambient_noise(source)
                audio = r.listen(source)
            my_string = r.recognize_google(audio)
            print(my_string)

            # Function to get operators
            def get_operator_fn(op):
                return {
                    "+": operator.add,
                    "-": operator.sub,
                    "x": operator.mul,
                    "/": operator.__truediv__,
                }[op]

            # Function to perform maths
            def eval_binary_expr(op1, oper, op2):
                op1, op2 = int(op1), int(op2)
                return get_operator_fn(oper)(op1, op2)
            speak("answer is")
            speak(eval_binary_expr(*(my_string.split())))
        # To check the temperature
        elif "temperature" in query or "weather" in query:
            ipAdd = requests.get('https://api.ipify.org').text
            print(ipAdd)
            url = 'https://get.geojs.io/v1/ip/geo/' + ipAdd + '.json'
            geo_requests = requests.get(url)
            geo_data = geo_requests.json()
            #print(geo_data)
            city = geo_data['city']
            search = f"temperature in {city}"
            url2 = f"https://www.google.com/search?q={search}"
            r = requests.get(url2)
            data = BeautifulSoup(r.text, "html.parser")
            temp = data.find("div",class_="BNeawe").text
            speak(f"Current {search} is {temp}")
        # To search anything on google
        elif "activate question mode" in query or "question mode" in query:
            speak("Question mode activated!")
            while True:
                speak("Ask me What you want to know")
                que = listen()
                try:
                    if "exit" in que or "close" in que or "nothing" in que:
                        speak("Ok, Question mode exited")
                        break
                    else:
                        max_results = 1
                        how_to = search_wikihow(que, max_results)
                        assert len(how_to) == 1
                        how_to[0].print()
                        speak(how_to[0].summary)
                except Exception as e:
                    speak("Sorry, There is some issue.")
        # To check battery percentage
        elif "power" in query or "battery" in query:
            battery = psutil.sensors_battery()
            percentage = battery.percent
            speak(f"Our system has {percentage} battery left.")
            if percentage >=75:
                speak("We have enough power to continue.")
            elif percentage >=40 and percentage < 75:
                speak("We may need to charge soon.")
            elif percentage >=15 and percentage < 40:
                speak("We don't have enough power please connect charger immediately.")
            elif percentage <15 :
                speak("Battery critically low device may shutdown soon.")
        # To check internet speed
        elif "internet speed" in query:
            st = speedtest.Speedtest()
            dl = st.download()
            up = st.upload()
            speak(f"we have {int(dl)} bits per second downloading speed and {int(up)} bits per second uploading speed.")
        # To increase the volume
        elif "volume up" in query:
            pyautogui.keyDown("volumeup")
            time.sleep(0.5)
            pyautogui.keyUp("volumeup")
        # To Decrease the volume
        elif "volume down" in query:
            pyautogui.keyDown("volumedown")
            time.sleep(0.5)
            pyautogui.keyUp("volumedown")
        # To mute the system volume
        elif "mute" in query:
            pyautogui.press("volumemute")
        elif "thanks" in query or "thank you" in query:
            speak("You're welcome, I'm here to help you!")
        elif "terminate" in query:
            speak("Sure, I'm here to help you. Have a great day!")
            sys.exit()
        elif "sign language" in query:
            return

        #else:       
            #break
        # speak("Sir do you have any other work for me")


# if __name__ == '__main__':
#     # To wake and exit jarvis
#     # while True:
#     #    query = listen()
#     #    if "wake up" in query:
#     #        program()
#     #    elif "goodbye" in query:
#     #        speak("I am thankful, I helped you, Have a nice day")
#     #        sys.exit()
#     #    else:
#     #        pass
#     program()

#def main():
    wish()
    #To detect hotword and start the program
    porcupine=None
    paud=None
    audio_stream=None
    try:
        porcupine=pvporcupine.create(access_key="YOUR_ACCESS_KEY", keywords=["jarvis","jarvis"]) 
        paud=pyaudio.PyAudio()
        audio_stream=paud.open(rate=porcupine.sample_rate,channels=1,format=pyaudio.paInt16,input=True,frames_per_buffer=porcupine.frame_length)
        while True:
            keyword=audio_stream.read(porcupine.frame_length)
            keyword=struct.unpack_from("h"*porcupine.frame_length,keyword)
            keyword_index=porcupine.process(keyword)
            if keyword_index>=0:
                print("hotword detected")
                program()

    finally:
        if porcupine is not None:
            porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
        if paud is not None:
            paud.terminate()

program()
