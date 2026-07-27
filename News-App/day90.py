                            # EXERCISE 10 #
                    
                            
                            #  NEWS APP  #    
import requests
import subprocess
def speak(text):
    subprocess.run(["say",text])

speak("Enter your API key :")
your_API = input("Enter your API key :")
speak("Select the topic for news, press(1 for Sports, 2 for Technology, 3 for Business and 4 for Health.")
choose = input("Which news you want press(1 for Sports, 2 for Technology, 3 for Business and 4 for Health):")
choice = ""
if choose=="1":
    choice = "sports"
elif choose == "2":
    choice = "technology"
    
elif choose == "3":
    choice = "business"
    
elif choose == "4":
    choice = "health"

else:
    print("Enter valid Number.")
    speak("Enter valid Number.")
    exit()
url = f"https://newsapi.org/v2/top-headlines?category={choice}&apiKey={your_API}"
try:
    response = requests.get(url)
    print(response.status_code)
    if response.status_code != 200:
        print("Server Error")
    else:
        data = response.json()
        # print(data.keys())
        print(len(data["articles"]))
        # print(data["articles"][0].keys())
    for index, article in enumerate(data["articles"],start=1):
            print(f"{index}:{article['title']}")
            print("="*30)
            speak(article["title"])

except requests.exceptions.RequestException:
    print("Unable to connect.\nTry again later.")
    

    
'''Isme add karna:-

🌍 Country selection
📰 Category selection
🎤 Voice output
🔁 Ask again? (Y/N)
📄 Save headlines to news.txt
⏰ Print current date & time of fetch
Ye project phir resume-worthy beginner project ban jayega.
'''