from llama_cpp import Llama

llm = Llama(model_path="models/mistral.gguf")

def ask_ai(prompt):
    response = llm(
        f"### Instruction:\n{prompt}\n### Response:",
        max_tokens=200,
        stop=["###"]
    )
    return response["choices"][0]["text"].strip()
