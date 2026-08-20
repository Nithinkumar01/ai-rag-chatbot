#def generate_answer(
#    question,
    #context
#):

    # We will connect the actual LLM here.
    # Ollama / OpenAI / another model.

    #return (
    #    "LLM integration will be added here."
   # )

def generate_answer(question, context):

    return (
        f"Question:\n"
        f"{question}\n\n"
        f"Retrieved Context:\n"
        f"{context}"
    )




