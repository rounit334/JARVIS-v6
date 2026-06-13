import os
import sys
sys.path.append("E:/JARVIS")
from groq import Groq
from dotenv import load_dotenv
import pyaudio
import wave
import tempfile

load_dotenv("config/.env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def record_audio(duration=5):
    try:
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 1
        RATE = 16000

        p = pyaudio.PyAudio()
        stream = p.open(
            format=FORMAT,
            channels=CHANNELS,
            rate=RATE,
            input=True,
            frames_per_buffer=CHUNK
        )

        print("Recording...")
        frames = []

        for i in range(0, int(RATE / CHUNK * duration)):
            data = stream.read(CHUNK)
            frames.append(data)

        print("Done recording!")
        stream.stop_stream()
        stream.close()
        p.terminate()

        # Save to temp file
        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix='.wav'
        )
        temp_path = temp_file.name
        temp_file.close()

        wf = wave.open(temp_path, 'wb')
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(b''.join(frames))
        wf.close()

        return temp_path

    except Exception as e:
        print(f"Recording error: {str(e)}")
        return None

def transcribe_audio(audio_path):
    try:
        with open(audio_path, 'rb') as audio_file:
            transcription = client.audio.transcriptions.create(
                model="whisper-large-v3",
                file=audio_file,
                language="en"
            )
        os.unlink(audio_path)
        return transcription.text

    except Exception as e:
        print(f"Transcription error: {str(e)}")
        return ""

def listen_whisper(duration=5):
    try:
        audio_path = record_audio(duration)
        if audio_path:
            text = transcribe_audio(audio_path)
            print(f"Whisper heard: {text}")
            return text.lower()
        return ""
    except Exception as e:
        print(f"Whisper error: {str(e)}")
        return ""

# Test
if __name__ == "__main__":
    print("Testing Whisper AI...")
    print("Speak something for 5 seconds!")
    result = listen_whisper()
    print(f"You said: {result}")