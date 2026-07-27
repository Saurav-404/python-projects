                                # EXERCISE 11 #
                         
                         # DRINKING WATER REMAINDER #
                         
                         
import subprocess
import time
import random

def speak(text):
    subprocess.run(["say",text])

alarms = ["Drink Water","Time to Hydrate yourself..","I know you are thirsty.","Quench Your Thrust"]

def notify():
    notification = random.choice(alarms)

    subprocess.run(["osascript","-e",f'display notification "{notification}" with title "Hydration Reminder"'])
    speak(notification)
    
while True:
    print(notify())
    time.sleep(3600)
