import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("AI Assistant is started. Type 'exit' to quit.\n")
history =[]
if os.path.exists("memory.txt"):
    with open("memory.txt", "r",encoding="utf-8") as f:
        history = f.read().splitlines()
        print(f"Loaded {len(history)} lines of memory from last time.\n")

def save_memory():
    with open("memory.txt", "w",encoding="utf-8") as f :
        f.write("\n".join(history))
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

    save_memory()

