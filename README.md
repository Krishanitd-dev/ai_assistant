# ai_assistant

## Overview 
A Python-based AI Assistant that uses the Groq API to answer questions and stores conversation history in SQLite. 

## Features/Menu
====== AI Assistant ======
1. Ask AI
2. View History
3. Search History
4. Delete Conversation
5. Display Statistics
6. Export Conversation
7. Mark Favorite
8. Exit

Enter your choice: 

## Structure 
![alt text](image-2.png)

## Technologies Used
- Python
- OpenAI Python SDK
- SQLite
- python-dotenv

## Run
python app.py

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
![alt text](image.png)

## Future Improvements
PDF export
Markdown export
GUI version
Conversation summaries
AI-powered search
Conversation editing

