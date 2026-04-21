from gtts import gTTS
import os

text = "Hello Sudhindra! Your WhatsApp voice bot is working perfectly."

tts = gTTS(text=text, lang="en")

tts.save("reply.mp3")

print("MP3 file created successfully: reply.mp3")

# auto-play (optional, Windows only)
os.system("start reply.mp3")