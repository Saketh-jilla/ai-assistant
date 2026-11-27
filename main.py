import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("AI Assistant is started. Type 'exit' to quit.\n")
history =[]

while True:
    question = input("You: ")
    if question.lower()=="exit":
        print("Exiting AI Assistant. Goodbye!")
        break
    history.append(f"You: {question}")
    full_prompt="You are a helpful AI assistant. Answer clearly in simple language.\n\nConversation so far:\n"+"\n".join(history)+"\n\nAnswer the lat question:"
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=full_prompt
    )
    print(f"\nAI: {response.text}\n")
    history.append(f"AI: {response.text}")
    
