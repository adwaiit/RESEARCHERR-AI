import edge_tts
import tempfile
import asyncio
from app.utils.audio import b64_from_file


class EdgeTTS:
    def __init__(self, voice: str = "en-US-AriaNeural"):
        self.voice = voice

    async def synthesize(self, text: str) -> str:
        # Write to a temp file, read and base64-encode it
        # edge-tts Communicate.save writes the file asynchronously
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
            tmp_path = tmp.name

        communicate = edge_tts.Communicate(text, voice=self.voice)
        await communicate.save(tmp_path)

        b64 = b64_from_file(tmp_path)
        return b64