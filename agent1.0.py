from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import os
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# --- 1. Setup ---

# Owner
ADMIN = "leonit"

# Load environment variables from .env file
load_dotenv()

# Check for and load API key
GEMINI_API_KEY = os.getenv("GEMINI_API")

if not GEMINI_API_KEY:
    # If GEMINI_API_KEY is not found, it might be using Application Default Credentials
    print(Fore.YELLOW + "Warning: GEMINI_API_KEY not found in .env file. Attempting to use Application Default Credentials.")

# Corrected the model name to a valid one
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=GEMINI_API_KEY, temperature=0.5, max_tokens=1500, top_k=100, top_p=1.0, timeout=30)

# --- 2. Main Chat Loop (Single Turn) ---

print(Fore.GREEN + f"Pentest Assistant for {ADMIN} is ready. Type 'exit' to end.")

while True:
    user_input = input(Fore.YELLOW + f"{ADMIN}> ")
    if user_input.lower() == 'exit':
        print(Fore.RED + "Session ended.")
        break

    try:
        # Define the system message for the assistant's persona
        system_message = SystemMessage(content=f"You are the Pentest assistant for {ADMIN}. Provide helpful and concise answers.")
        
        # Define the human message from the user's input
        human_message = HumanMessage(content=user_input)
        
        # Combine messages into a list for the LLM
        messages = [system_message, human_message]

        # Invoke the LLM directly with the messages
        response = llm.invoke(messages)

        # Print the AI's response
        print(Fore.CYAN + f"🤖 > {response.content}\n")

    except Exception as e:
        print(Fore.RED + f"An error occurred: {e}")
        print(Fore.RED + "Please check your API key and model configuration.")