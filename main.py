import os
import base64
import chainlit as cl
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise Exception("OPENAI_API_KEY not found in .env file!")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)


# -------------------------
# Helper functions
# -------------------------

def append_messages(image_url=None, query=None, audio_transcript=None):
    """Prepare message list and get GPT response"""
    message_list = []

    if image_url:
        message_list.append({"type": "image_url", "image_url": {"url": image_url}})

    if query and not audio_transcript:
        message_list.append({"type": "text", "text": query})

    if audio_transcript:
        message_list.append({"type": "text", "text": query + "\n" + audio_transcript})

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": message_list}],
        max_tokens=1024,
    )

    return response.choices[0].message


def image2base64(image_path):
    """Convert image file to base64 string"""
    with open(image_path, "rb") as img:
        encoded_string = base64.b64encode(img.read())
    return encoded_string.decode("utf-8")


def audio_process(audio_path):
    """Transcribe audio using OpenAI Whisper"""
    with open(audio_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )
    return transcription.text


# -------------------------
# Chainlit callback
# -------------------------

@cl.on_message
async def chat(msg: cl.Message):
    images = [file for file in msg.elements if "image" in file.mime]
    audios = [file for file in msg.elements if "audio" in file.mime]

    image_url = None
    text = None

    if images:
        base64_image = image2base64(images[0].path)
        image_url = f"data:image/png;base64,{base64_image}"

    if audios:
        text = audio_process(audios[0].path)

    # Decide what content to send to GPT
    if not images and not audios:
        response = append_messages(query=msg.content)
    elif images and not audios:
        response = append_messages(image_url=image_url, query=msg.content)
    else:
        response = append_messages(query=msg.content, audio_transcript=text)

    # Send response back in chat
    response_msg = cl.Message(content=response.content)
    await response_msg.send()
