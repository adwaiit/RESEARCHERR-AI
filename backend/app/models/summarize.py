from transformers import pipeline


class Summarizer:
    def __init__(self, model_name: str = "facebook/bart-large-cnn"):
        self.pipeline = pipeline("summarization", model=model_name)

    def summarize(self, text: str, max_length: int = 120, min_length: int = 30) -> str:
        # Synchronous summarization
        out = self.pipeline(text, max_length=max_length, min_length=min_length, do_sample=False)
        return out[0]["summary_text"].strip()