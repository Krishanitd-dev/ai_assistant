# ai_assistant

## Overview 

## Features
## Technologies Used
- Python
- OpenAI API
- SQLite
- python-dotenv

## 
## 
## 
## OpenAI-compatible API  - Groq's free API
https://console.groq.com
api_key=os.getenv("GROQ_API_KEY")
base_url="https://api.groq.com/openai/v1"
client.chat.completions.create(...)
model="llama-3.3-70b-versatile"
return response.choices[0].message.content

## Installation
python -m venv venv
venv\Scripts\activate
pip install openai python-dotenv

Save the dependencies:
pip freeze > requirements.txt

## Screenshots

## Future Improvements
PDF export
Markdown export