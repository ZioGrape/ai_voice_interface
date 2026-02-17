import queue
import sys
import sounddevice as sd
from vosk import Model, KaldiRecognizer

q = queue.Queue()

def audio_callback(indata, frames, time_, status):
    if status:
        print(status, file=sys.stderr)
    q.put(bytes(indata))

class VoskRecognizer:
    def __init__(self, model_path: str, samplerate: int = 16000):
        print("Загрузка Vosk модели...")
        self.model = Model(model_path)
        self.samplerate = samplerate
        self.rec = KaldiRecognizer(self.model, samplerate)
        print("Vosk готов.\n")

    def run(self):
        import vosk
        with sd.RawInputStream(
            samplerate=self.samplerate,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=audio_callback
        ):
            print("Говори. Ctrl+C чтобы выйти.\n")
            while True:
                data = q.get()
                if self.rec.AcceptWaveform(data):
                    result = self.rec.Result()
                    yield True, result
                else:
                    partial = self.rec.PartialResult()
                    yield False, partial
