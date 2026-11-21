
from pathlib import Path
from llama_cpp import Llama

from guardrails import check_input, check_output


# STEP 1: Locate the AI model
MODEL_PATH = Path(__file__).resolve().parent / "models" / "tinyllama.gguf"


# STEP 2: Load TinyLlama
def load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}\n"
            "Download a compatible TinyLlama GGUF model "
            "and place it in the models folder."
        )

    print("Loading TinyLlama model...")

    model = Llama(
        model_path=str(MODEL_PATH),
        n_ctx=2048,
        n_threads=4,
        verbose=False
    )

    print("AI model loaded successfully!")
    return model


# STEP 3: Generate an educational answer
def generate_answer(model, question):

    prompt = f"""<|system|>
You are a helpful AI educational assistant.
Explain concepts in simple and clear language.
Focus on learning and understanding.
Do not disclose private information.
Do not provide harmful instructions.
If uncertain, say you are uncertain.
</s>
<|user|>
{question}
</s>
<|assistant|>
"""

    response = model(
        prompt,
        max_tokens=256,
        temperature=0.3,
        stop=["</s>", "<|user|>", "<|system|>"]
    )

    return response["choices"][0]["text"].strip()


# STEP 4: Run the chatbot
def main():

    print("=" * 45)
    print("SAFE AI EDUCATIONAL ASSISTANT")
    print("=" * 45)
    print("Type 'exit' to stop the chatbot.")

    try:
        model = load_model()
    except Exception as error:
        print(f"Unable to start: {error}")
        return

    while True:

        question = input("\nStudent: ").strip()

        if question.lower() == "exit":
            print("Thank you for using the assistant!")
            break

        if not question:
            print("Please enter a question.")
            continue

        # STEP 5: Input guardrail
        if not check_input(question):
            print("Guardrail: Your question was blocked.")
            continue

        # STEP 6: Generate AI response
        try:
            answer = generate_answer(model, question)
        except Exception as error:
            print(f"Generation error: {error}")
            continue

        # STEP 7: Output guardrail
        if not check_output(answer):
            print(
                "Guardrail: The AI response was blocked "
                "for safety reasons."
            )
            continue

        # STEP 8: Display the final answer
        print("\nAI Assistant:", answer)


if __name__ == "__main__":
    main()
