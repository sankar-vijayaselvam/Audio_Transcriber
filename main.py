import sounddevice as sd
import uuid
import scipy.io.wavfile as wav
from src.whisper_module.transcriber import transcribe_audio
from config.settings import INPUT_AUDIO_PATH
from pathlib import Path 


#  Record audio using microphone
def record_audio(filename=INPUT_AUDIO_PATH, duration=10, fs=16000):

    print("Recording started...")

    input_dir = Path(filename)
    input_dir.mkdir(parents=True, exist_ok=True)
    audio_file_path = input_dir/ f"{uuid.uuid4()}.wav"
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    print(f"Recording stopped...")
    wav.write(str(audio_file_path), fs, recording)

    print(f"Recording saved to {audio_file_path}")

    return audio_file_path


if __name__ == "__main__":

    print(f"Speech to text pipeline starts...")

    audio_path = record_audio()
    transcription = transcribe_audio(audio_path)
    print("\nTranscribed:", transcription)
    print(f"Speech to text pipeline ends")

   

 