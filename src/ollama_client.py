import subprocess
from . import utils
OLLAMA_PATH = r"C:\Users\Zio\AppData\Local\Programs\Ollama\ollama.exe"

class OllamaClient:
    def __init__(self, model: str = "mistral"):
        self.model = model
        self.is_generating = False

    def ask(self, question: str) -> str:
        if not question:
            return None
        self.is_generating = True
        utils.clear_console()
        print("Слушаю:", question)
        print("Думаю...\n")

        try:
            # Windows-safe вызов
            result = subprocess.run(
                [OLLAMA_PATH, "run", self.model, question],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                shell=True
            )
            output = result.stdout.decode("utf-8").strip()
            return output if output else "(пустой ответ)"
        except Exception as e:
            return f"[Ошибка Ollama: {e}]"
        finally:
            self.is_generating = False
