from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.models.textgen import TextGenerator
from app.models.summarize import Summarizer
from app.models.tts import EdgeTTS
from app.schemas.request_schemas import InputText
from app.utils.audio import b64_from_file
import asyncio


app = FastAPI(title="TextGen → Summarize → TTS")


# Instantiate models once
textgen = TextGenerator()
summarizer = Summarizer()
tts = EdgeTTS()


@app.post("/api/process")
async def process(payload: InputText):
    if not payload.text or payload.text.strip() == "":
        raise HTTPException(status_code=400, detail="`text` cannot be empty")

    # 1) Generate
    generated = textgen.generate(payload.text)

    # 2) Summarize (offload to thread if heavy)
    summary = await asyncio.get_event_loop().run_in_executor(None, summarizer.summarize, generated)

    # 3) TTS (async)
    audio_b64 = await tts.synthesize(summary)

    return {"generated": generated, "summary": summary, "audioBase64": audio_b64}