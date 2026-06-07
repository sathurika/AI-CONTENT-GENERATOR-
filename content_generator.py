from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

topic = input("Enter a topic: ")

prompt = f"""
Create:
1. An Instagram caption
2. 10 hashtags
3. An AI image prompt

Topic: {topic}
"""

response = model.generate_content(prompt)

print("\n")
print(response.text)