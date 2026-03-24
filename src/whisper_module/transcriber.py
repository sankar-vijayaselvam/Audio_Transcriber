import whisper
import librosa

model = whisper.load_model("small")

def transcribe_audio(audio_path):
    audio,sr = librosa.load(audio_path, sr=16000)
    result = model.transcribe(audio)
    text = result["text"]
    with open("output\transcribed_text.txt", "a") as f:
        f.write(text)
    return text