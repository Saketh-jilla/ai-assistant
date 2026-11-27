import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("AI Assistant is started. Type 'exit' to quit.\n")
while True:
    question = input("You: ")
    if question.lower()=="exit":
        print("Exiting AI Assistant. Goodbye!")
        break
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"You are a helpful ai assistant.Anseer clearly in simple language.\n\nQuestion:{question}"
    )
    print(f"\nAI: {response.text}\n")
