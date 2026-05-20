import requests
import os
from retrieval import search

#  Working memory
conversation_history = []
# 讀取 API key
API_KEY = os.getenv("BERGET_API_KEY")

#emotion dection
def detect_emotion(user_input):

    text = user_input.lower()

    if "stress" in text or "overwhelmed" in text:
        return "stress"

    elif "anxious" in text or "nervous" in text:
        return "anxiety"

    elif "sad" in text or "depressed" in text:
        return "sadness"

    elif "lonely" in text or "alone" in text:
        return "loneliness"

    else:
        return "general"

#skill routing
def get_skill(emotion):

    skills = {
        "stress": "coping",
        "anxiety": "calming",
        "sadness": "validation",
        "loneliness": "connection",
        "general": "support"
    }

    return skills.get(emotion, "support")

def call_llm(messages):
    response = requests.post(
        'https://api.berget.ai/v1/chat/completions',
        headers={
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {API_KEY}'
        },
        json={
            'model': 'mistralai/Mistral-Small-3.2-24B-Instruct-2506',
            'messages': messages,
            'temperature': 0.7,
            'max_tokens': 300
        }
    )

    data = response.json()

    # 安全檢查（避免 crash）
    if "choices" not in data:
        print("ERROR:", data)
        return "Sorry, something went wrong."

    return data["choices"][0]["message"]["content"]


def agent(user_input):

    # ===== Save user message =====
    conversation_history.append(f"User: {user_input}")

    # ===== Working Memory =====
    recent_memory = "\n".join(conversation_history[-4:])

    # ===== Emotion Detection =====
    emotion = detect_emotion(user_input)

    recent_memory = "\n".join(conversation_history[-4:])

    context = search(user_input)
    # ===== Skill Routing =====
    skill = get_skill(emotion)

    # ===== Retrieval =====
    context = search(user_input)

    # ===== Prompt =====
    messages = [
        {
            "role": "system",
            "content": """
You are a caring emotional support assistant.

Rules:
- Respond with empathy
- Give at most 3 suggestions
- Keep responses supportive and concise
"""
        },

        {
            "role": "user",
            "content": f"""
Detected emotion:
{emotion}
Assigned skill: {skill}
Retrieved support knowledge:
{context}

Recent conversation:
{recent_memory}

Current user message:
{user_input}

Respond supportively.
"""
        }
    ]

    response = call_llm(messages)

    # ===== Save assistant response =====
    conversation_history.append(f"Assistant: {response}")

    return response