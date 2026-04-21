import os
from fastapi import FastAPI, Request
from services.whatsapp import text_to_voice,upload_audio,send_audio_message
from openai import OpenAI


app = FastAPI()
client = OpenAI(
    
)

VERIFY_TOKEN = "myverifytoken"
SYSTEM_PROMPT = """
You are a helpful assistant for WhatsApp users.
Whatever the user asks, you respond with a friendly and concise answer.
You should be engaging and provide value in your responses, while keeping them short and to the point.
Do not use emojis
"""

@app.get("/webhook")
async def verify(request: Request):
    params = request.query_params

    if params.get("hub.verify_token") == VERIFY_TOKEN:
        return params.get("hub.challenge")

    return {"error": "Verification failed"}


@app.post("/webhook")
async def webhook(req: Request):
    body = await req.json()

    try:
        msg = body["entry"][0]["changes"][0]["value"]["messages"][0]
        sender = msg["from"]
        text = msg["text"]["body"]

        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": text}
            ]
        )

        reply = response.choices[0].message.content

        # convert text → voice
        voice_file = text_to_voice(reply)

        # upload audio
        media_id = upload_audio(voice_file)

        if media_id:
            send_audio_message(sender, media_id)
        else:
            print("Audio upload failed")

    except Exception as e:
        print("Error:", e)

    return {"status": "ok"}