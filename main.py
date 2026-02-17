from src.vosk_recognizer import VoskRecognizer
from src.ollama_client import OllamaClient
import src.utils as utils
import json

def main():
    MODEL_PATH = "./models/vosk-model-small-ru-0.22"
    vosk_rec = VoskRecognizer(MODEL_PATH)
    ollama = OllamaClient()

    last_text = ""
    last_generated = ""

    try:
        for accepted, result_str in vosk_rec.run():
            if accepted:
                result = json.loads(result_str)
                text = result.get("text", "").strip()
                if text:
                    text = utils.fix_last_word(last_text, text)
                    last_text = text
                    answer = ollama.ask(text)
                    last_generated = text
                    utils.clear_console()
                    print("🎤 Ты:", text)
                    if answer:
                        print("\n Ответ:\n", answer)
            else:
                partial = json.loads(result_str)
                part = partial.get("partial", "").strip()
                if part and not ollama.is_generating:
                    part = utils.fix_last_word(last_text, part)
                    utils.clear_console()
                    print("Слушаю:", part)
    except KeyboardInterrupt:
        print("\nВыход.")

if __name__ == "__main__":
    main()
