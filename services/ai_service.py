from openai import OpenAI
from config import GROQ_API_KEY
from prompts import ASSISTANT_PROMPT, TITLE_PROMPT

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
    )
MODEL="llama-3.3-70b-versatile"

def get_ai_response(prompt, ASSISTANT_PROMPT):
    try: 
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": ASSISTANT_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
        
        )
        return response.choices[0].message.content
    except Exception as ex:
        return f"Error: {ex}"


def generate_title(prompt, TITLE_PROMPT):
    try: 
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system","content": TITLE_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=15,
        
        )
        return response.choices[0].message.content.strip()
    
    except Exception as ex:
        return f"Error: {ex}"