from groq import Groq
from dotenv import load_dotenv
import os
import json
import re

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def extract_json(prompt, user_text):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": user_text
            }
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    print("\n===== GROQ RESPONSE =====")
    print(content)
    print("=========================\n")

    # Extract JSON from response
    match = re.search(r'\{[\s\S]*\}', content)

    if match:
        try:
            return json.loads(match.group())
        except Exception as e:
            print("JSON Parse Error:", e)
            return {}

    return {}