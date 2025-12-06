from transformers import pipeline


class TextGenerator:
    def __init__(self, model_name: str = "gpt2", max_length: int = 300):
        # Load a text-generation pipeline; replace model_name to change generator
        self.pipeline = pipeline("text-generation", model=model_name)
        self.max_length = max_length

    def generate(self, prompt: str) -> str:
        # Synchronous call; keep short for responsiveness
        out = self.pipeline(prompt, max_length=self.max_length, num_return_sequences=1)
        return out[0]["generated_text"].strip()