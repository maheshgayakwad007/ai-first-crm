from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

prompt = """
Extract:
hcpName
sentiment
topicsDiscussed

Return valid JSON only.
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role":"system","content":prompt},
        {
            "role":"user",
            "content":"Today I met Dr Smith. Discussed Product X. Positive sentiment."
        }
    ],
    temperature=0
)

print(response.choices[0].message.content)