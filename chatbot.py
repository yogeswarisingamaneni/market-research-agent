from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os

# Load variables from .env
load_dotenv()

# Create Hugging Face client
client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)

# Memory
messages = []

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Store user message
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    print("Bot is thinking...")

    # Send entire conversation history
    response = client.chat_completion(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=messages
    )

    
    bot_reply = response.choices[0].message.content

    print("Bot:", bot_reply)

    
    messages.append(
        {
            "role": "assistant",
            "content": bot_reply
        }
    )