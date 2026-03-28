import pyttsx3
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import subprocess
import webbrowser
import requests 
import time

engine = pyttsx3.init()
rate = engine.getProperty('rate')   # getting details of current speaking rate
print (rate)                        # printing current voice rate
engine.setProperty('rate', 200)     # setting up new voice rate

# VOLUME
volume = engine.getProperty('volume')   # getting to know current volume level (min=0 and max=1)
print (volume)                          # printing current volume level
engine.setProperty('volume', 1.0)        # setting up volume level  between 0 and 1

# VOICE
voices = engine.getProperty('voices')       # getting details of current voice
#engine.setProperty('voice', voices[0].id)  # changing index, changes voices. o for male
engine.setProperty('voice', voices[0].id)   # changing index, changes voices. 1 for female

duration = 5
sample_rate = 44100
language='ru-RU'
def speak(text):
    engine.say(text)
    time.sleep(1)
    engine.runAndWait()
    
speak("Привет, я ваш голосовой помошник!")

# engine.stop()
print('говори....')
recording = sd.rec(int(duration*sample_rate),
                   samplerate=sample_rate,
                   channels=1,
                   dtype='int16'
                   ) 
sd.wait()
wav.write('output.wav', sample_rate, recording)
print('запись завершена, идет распознавание')
recognizer = sr.Recognizer()
with sr.AudioFile('output.wav') as source:
    audio = recognizer.record(source)
try:
    text = recognizer.recognize_google(audio, language=language)
    print("Вы сказали:",text)
    # RATE
 

    if 'Telegram' in text and 'Открой' in text:
        speak('Одну минутку')
        
        subprocess.call(r"C:\Users\liana\AppData\Roaming\Telegram Desktop\Telegram.exe")
    
    elif 'Yandex' in text and 'Открой' in text or 'Яндекс' in text and 'Открой' in text or 'яндекс' in text and 'Открой' in text:
        speak('Одну минутку')
        
        subprocess.call(r"C:\Program Files\Yandex\YandexBrowser\Application\browser.exe")

    elif 'папки' in text and 'Открой' in text or 'проводник' in text and 'Открой' in text:
        speak('Одну минутку')
        
        subprocess.run(['explorer', 'C:\\Users'])

    elif 'Blender' in text and 'Открой' in text or 'блендер' in text and 'Открой' in text:
        speak('Одну минутку')
        
        subprocess.call(r"C:\Program Files\Blender Foundation\Blender 4.2\blender-launcher.exe")
    
    else:
        speak("Повторите,пожалуйста")
        

        API_KEY = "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"  # ключ OpenRouter


        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        # необязательно:
        # "HTTP-Referer": "https://your-site.com",
        # "X-Title": "My Test Bot",
        }

        data = {
        "model": "openrouter/free",
        "messages": [
            {"role": "system", "content": "Одну минутку"},
            {"role": "user", "content": f"{text}"}  
        ]
        }

        try:
            response = requests.post(url, headers=headers, json=data, timeout=60)
            response.raise_for_status()

            result = response.json()
            print(result["choices"][0]["message"]["content"])
            print("Какая модель ответила:", result.get("model"))

        except requests.exceptions.HTTPError:
            print("HTTP ошибка:", response.status_code)
            print(response.text)

        except requests.exceptions.RequestException as e:
            print("Ошибка запроса:", e)


        except KeyError:
            print("Неожиданный формат ответа:")
            print(response.text)
         
except Exception as e:
    print('Ошибка', e)
    