import whisper
import sounddevice as sd
from scipy.io.wavfile import write

model = whisper.load_model("base")

def listen():
    fs = 44100
    seconds = 5
    print("Listening...")
    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
    sd.wait()
    write("input.wav", fs, recording)

    result = model.transcribe("input.wav")
    return result["text"]
