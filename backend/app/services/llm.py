import os
import requests


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def generate_answer(question: str, context: str) -> str:

    print("\n========== LLM START ==========")
    print("Question:")
    print(question)

    print("\nContext length:")
    print(len(context))

    print("\nCalling OpenRouter...")
    print("URL:", OPENROUTER_URL)

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError(
            "OPENROUTER_API_KEY environment variable is not set"
        )

    prompt = f"""
You are a helpful RAG assistant.

Answer the user's question using ONLY the information
provided in the context below.

If the answer cannot be found in the context,
say:

"I couldn't find the answer in the provided document."

Do not make up information.

--------------------
CONTEXT
--------------------

{context}

--------------------
QUESTION
--------------------

{question}

--------------------
ANSWER
--------------------
"""

    response = requests.post(
        OPENROUTER_URL,

        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },

        json={
            "model": "openrouter/free",

            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a helpful RAG assistant. "
                        "Answer only from the supplied context."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],

            "temperature": 0.2,
            "stream": False,
        },

        timeout=120,
    )

    print("\nOpenRouter HTTP status:")
    print(response.status_code)

    if not response.ok:

        print("\nOpenRouter ERROR:")
        print(response.text)

        raise RuntimeError(
            f"OpenRouter API error "
            f"{response.status_code}: "
            f"{response.text}"
        )

    data = response.json()

    print("\nOpenRouter response received.")

    try:
        answer = data["choices"][0]["message"]["content"]

    except (KeyError, IndexError, TypeError):

        print("\nUnexpected response:")
        print(data)

        raise RuntimeError(
            f"Unexpected OpenRouter response: {data}"
        )

    print("\nLLM ANSWER:")
    print(answer)

    print("\n========== LLM END ==========\n")

    return answer
