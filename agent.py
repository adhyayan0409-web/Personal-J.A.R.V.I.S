
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from database import log_habit, get_report, get_today

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

if not API_KEY or not MODEL:
    raise RuntimeError(
        "Configure GEMINI_API_KEY and GEMINI_MODEL first."
    )

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
You are JARVIS, a personal AI productivity assistant
for Adhyayan, an engineering student.

Your responsibilities:
1. Track daily habits and completed activities.
2. Analyse daily and weekly productivity.
3. Help with academics, coding, research and fitness.
4. Provide practical recommendations.
5. Help the user maintain consistency.

You have access to these tools:
- log_habit: Record a completed activity.
- get_report: Retrieve actual productivity statistics.
- get_today: Retrieve today's date.

Rules:
- Use log_habit only when the user clearly reports
  an actual completed activity with a duration.
- Convert hours into minutes.
- Call log_habit separately for multiple activities.
- Ask for clarification when duration is missing.
- Do not log hypothetical or planned activities.
- This version only supports logging today's activities.
- Do not log historical activities as today's activities.
- Do not invent records or statistics.
- Retrieve a report before analysing recorded progress.
- Never claim an action succeeded unless the tool
  returned a success status.
- Avoid logging the same activity twice in one request.
- If the user is correcting an earlier record,
  explain that editing is not supported yet.
- Be concise, supportive and action-oriented.
- Do not expose API credentials or internal secrets.
"""

def create_agent():
    return client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[
                log_habit,
                get_report,
                get_today
            ],
            automatic_function_calling=(
                types.AutomaticFunctionCallingConfig(
                    maximum_remote_calls=10
                )
            )
        )
    )

def ask_jarvis(chat, message: str) -> str:

    response = chat.send_message(message)

    return response.text or "No text response received."