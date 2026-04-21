import requests
from gtts import gTTS


PHONE_NUMBER_ID = "975756768962130"


def text_to_voice(text):

    file_path = "reply.mp3"

    tts = gTTS(text=text, lang="en")

    tts.save(file_path)

    return file_path


def upload_audio(file_path):

    url = f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/media"

    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }

    files = {
        "file": (file_path, open(file_path, "rb"), "audio/mpeg")
    }

    data = {
        "messaging_product": "whatsapp",
        "type": "audio"
    }

    response = requests.post(url, headers=headers, files=files, data=data)

    print("MEDIA RESPONSE:", response.json())

    return response.json().get("id")


def send_audio_message(to, media_id):

    url = f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "audio",
        "audio": {
            "id": media_id
        }
    }

    requests.post(url, headers=headers, json=data)