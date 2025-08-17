#Create a project folder.

#Create and activate a virtual environment:
#bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
#Install the OpenAI package:
#bash
pip install openai python-dotenv
#Create a file .env in your project folder, and add your OpenAI API key there:
#text
OPENAI_API_KEY=your_openai_api_key_here
#Create main.py and Import Dependencies
import os
from dotenv import load_dotenv
import openai
# Load environment variables from .env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
#Implement Text Generation Function
#This function sends a conversation (messages) to OpenAI GPT and receives a response.
def generate_response(messages, model="gpt-4"):
    response = openai.ChatCompletion.create(
        model=model,
        messages=messages,
        temperature=0.7,
        max_tokens=500,
    )
    return response.choices[0].message["content"]
#Define Agent Actions (in actions.py)
#Create a file actions.py and define functions your AI agent can call. For example, simulate a website response time:

#python
import time
import random

def get_website_response_time(url):
    # Simulate checking a website's response time (in seconds)
    time.sleep(1)  # simulate delay
    response_time = round(random.uniform(0.1, 1.5), 2)
    return f"The response time for {url} is {response_time} seconds."
#Create System Prompt (in prompts.py)
#Create a file prompts.py and define instructions that teach the AI agent how to behave.
system_prompt = """
You are an AI agent that can answer questions and call external Python functions when needed.
If the user asks for something that requires a function, decide which function to call and provide the necessary parameters.
Return only the final answer or the function call result.
"""
#Implement AI Agent Logic in main.py
#Add action importing and a helper routine to decide when to call functions.
from actions import get_website_response_time
from prompts import system_prompt

def run_agent():
    print("AI Agent is running. Ask anything:")
    messages = [{"role": "system", "content": system_prompt}]
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting AI Agent. Goodbye!")
            break
        
        messages.append({"role": "user", "content": user_input})
        
        # Call AI for decision (simulate thought process)
        ai_thought = generate_response(messages)
        
        # Check if function call is needed (very simple keyword check)
        if "response time" in user_input.lower():
            # Extract URL (simple example, real app would need robust parsing)
            words = user_input.split()
            url = None
            for w in words:
                if w.startswith("http"):
                    url = w
                    break
            if url is None:
                url = "example.com"
            
            # Call the function
            function_result = get_website_response_time(url)
            messages.append({"role": "assistant", "content": function_result})
            print("Agent:", function_result)
        else:
            # Regular AI response
            messages.append({"role": "assistant", "content": ai_thought})
            print("Agent:", ai_thought)

if __name__ == "__main__":
    run_agent()
'''Summary
You set up OpenAI API in Python.

Created an AI agent with instructions.

Added custom external functions your agent calls.

The agent interacts dynamically based on user input.

To Run:
Make sure your .env has your OpenAI API key.

Run in terminal:

bash
python main.py
Ask questions or request things like:

text
What is the response time for http://google.com?
The agent will simulate calling your function then return the output.

 '''