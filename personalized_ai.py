

import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 120)
    engine.say(text)
    engine.runAndWait()

print('ChatBot started:')
b = ('Hello Hani, How can I help you today?')
print(b)
speak(b)

while True:
    response = input('Enter a question:').lower()

    if response == 'q' or 'thankyou' in response:
        a = ("You're welcome, Goodbye")
        print(a)
        speak(a)
        break

    elif 'tell' in response or 'about doxpro robotics' in response :
        a = ('It is a service based company, willing to help students to sharpen their technical skills. Industry type: IT Services and IT Consulting. It was founded in the year 2017.Visit this website for more information https://www.doxprorobotics.com. Phone: 8237270001')
        print(a)
        speak(a)

    elif 'location' in response or 'located' in response:
        a = ('Headquarters are located in Amravati, Maharashtra 444605, IN')
        print(a)
        speak(a)

    elif 'speciality' in response:
        a = ('Following are the Specialties: Embedded Systems, Internet Of Things, PLC/SCADA, LoRaWAN Technology, Image Processing, MATLAB, and Machine Learning.')
        print(a)
        speak(a)

    elif 'company size' in response:
        a = ('Company size: 11-50 employees and 17 associated members LinkedIn members who’ve listed DoxPro Robotics Pvt Ltd as their current workplace on their profile.')
        print(a)
        speak(a)

    else:
        a =('This chatbot is specifically designed for DoxPro Robotic. Try again')
        print(a)
        speak(a)
