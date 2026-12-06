import datetime
import winsound
#from Jarvis import speak

def sound(timing):
    altime = str(datetime.datetime.now().strptime(timing,"%I:%M %p"))
    altime = altime[11:-3]
    
    hr = altime[:2]
    hr = int(hr)
    min = altime[3:5]
    min = int(min)

    print(f"Alarm is set for {timing}")

    while True:
        if hr == datetime.datetime.now().hour:
            if min == datetime.datetime.now().minute:
                print("Wake Up!!")
                winsound.PlaySound('abc', winsound.SND_LOOP)
            elif min < datetime.datetime.now().minute:
                #speak("Please Wake up the alarm has been ringing.")
                break