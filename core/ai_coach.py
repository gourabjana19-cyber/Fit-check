from google import genai
from google.genai import types


def ask_ai(
    api_key,
    model_name,
    question,
    context="",
    chat_history=None,
):
    if not api_key:
        return "Enter your Gemini API key in the sidebar."
    try:
        client = genai.Client(api_key=api_key.strip())
        system_msg = (
            "You are an expert fitness coach and nutritionist. "
            "Give concise, practical, encouraging advice. "
            + (f"User context: {context}" if context else "")
        )

        contents = []
        if chat_history:
            for m in chat_history[-6:]:
                role = "model" if m["role"] == "assistant" else "user"
                part = types.Part.from_text(text=m["content"])
                contents.append(types.Content(role=role, parts=[part]))

        contents.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=question)],
            )
        )

        response = client.models.generate_content(
            model=model_name,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_msg,
                max_output_tokens=400,
            ),
        )
        return response.text or "No response returned by Gemini."
    except Exception as e:
        return f"API Error: {e}"