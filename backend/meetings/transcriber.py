import tempfile
from django.core.files.uploadedfile import UploadedFile
import whisper

model = whisper.load_model("small")

def transcribe_audio_file(uploaded_file: UploadedFile) -> str:
    # Save uploaded file to a temporary file
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=True) as tmp:
        for chunk in uploaded_file.chunks():
            tmp.write(chunk)
        tmp.flush()

        # Transcribe with Whisper
        result = model.transcribe(tmp.name)
        text = result.get("text", "").strip()
        return text
