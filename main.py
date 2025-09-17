import time
from google import genai
from google.genai import types

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()
history_question_0 = "What number state was Ohio when it joined the United States? Only answer with an integer (ex. 20)."

start_time = time.monotonic()
response = client.models.generate_content(
    model="gemini-2.5-flash", contents=history_question_0
)
end_time = time.monotonic()

print(f"Time taken: {end_time - start_time} seconds")
print(response.text)

start_time_thinking_disabled = time.monotonic()
response_thinking_disabled = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=history_question_0,
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=0),
    )
)
end_time_thinking_disabled = time.monotonic()

print(f"Time taken (thinking disabled): {end_time_thinking_disabled - start_time_thinking_disabled} seconds")
print(response_thinking_disabled.text)
