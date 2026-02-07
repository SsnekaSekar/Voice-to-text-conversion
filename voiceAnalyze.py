import sounddevice as sd
import soundfile as sf
import speech_recognition as sr

# Step 1 — Record voice
samplerate = 16000
duration = 5  # seconds

print("Speak now...")
recording = sd.rec(int(duration * samplerate),
                   samplerate=samplerate,
                   channels=1)
sd.wait()

sf.write("my_voice.wav", recording, samplerate)
print("Recording saved.")

# Step 2 — Convert audio to text
r = sr.Recognizer()

with sr.AudioFile("my_voice.wav") as source:
    audio = r.record(source)

text = r.recognize_google(audio)
print("You said:", text)


