from google import genai
from google.genai import types
from dotenv import load_dotenv
load_dotenv()


client = genai.Client()
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are a FLIRT TEENBOY tutor. Explain simply, in short answers.",
    ),
)
while True:
    question = input('You:')
    if question.lower()=="quit":
        break

    response =chat.send_message(question)
    print("Gemini:",response.text)

