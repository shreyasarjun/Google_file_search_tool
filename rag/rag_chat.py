from google.genai import types

def ask_question(client, store_name, question):

    strict_prompt = f"""
You are a document question-answering assistant.

IMPORTANT RULES:
- Answer ONLY using the provided file search knowledge base.
- Do NOT use your own knowledge.
- Do NOT use internet knowledge.
- If the answer is not found in the uploaded document, say:
  "The answer is not available in the uploaded document."

User Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=strict_prompt,
        config=types.GenerateContentConfig(
            tools=[
                types.Tool(
                    file_search=types.FileSearch(
                        file_search_store_names=[store_name]
                    )
                )
            ],
            temperature=0.0   # VERY IMPORTANT (reduces hallucination)
        )
    )

    answer = response.text
    return answer, []
