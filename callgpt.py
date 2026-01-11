"""CALLGPT - Sesli Asistan Başlangıç Sürümü.

OpenAI API, SpeechRecognition ve pyttsx3 modülleriyle çalışır.
"""

import os

import openai
import pyttsx3
import speech_recognition as sr

openai.api_key = os.getenv("OPENAI_API_KEY", "")

engine = pyttsx3.init()
r = sr.Recognizer()


def konus(yazi: str) -> None:
    engine.say(yazi)
    engine.runAndWait()


def dinle() -> str:
    with sr.Microphone() as kaynak:
        print("Seni dinliyorum...")
        ses = r.listen(kaynak)
    try:
        text = r.recognize_google(ses, language="tr-TR")
        print(f"Kullanıcı: {text}")
        return text
    except Exception:
        konus("Anlayamadım, tekrar eder misin?")
        return ""


def callgpt() -> None:
    if not openai.api_key:
        raise RuntimeError("OPENAI_API_KEY ortam değişkeni ayarlanmalı.")

    while True:
        girdi = dinle().strip()
        if not girdi:
            continue
        if "kapat" in girdi:
            konus("Görüşürüz Kuziş!")
            break

        yanit = openai.ChatCompletion.create(
            model="gpt-5",
            messages=[{"role": "user", "content": girdi}],
        )

        cevap = yanit["choices"][0]["message"]["content"]
        print("CALLGPT:", cevap)
        konus(cevap)


if __name__ == "__main__":
    callgpt()
