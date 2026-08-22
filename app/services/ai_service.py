import requests

from config import Config


class AIServiceError(Exception):
    """Yapay zekâ servisinden kaynaklanan hatalar için özel hata sınıfı."""
    pass


class AIService:
    def __init__(self):
        self.api_key = Config.GROQ_API_KEY
        self.model = "openai/gpt-oss-120b"
        self.url = "https://api.groq.com/openai/v1/chat/completions"

    def _sistem_talimati(self):
        return Config.BUSINESS_CONTEXT

    def _groq_istek(self, messages):
        if not self.api_key:
            return (
                "Demo modundasınız. Şu anda yapay zekâ bağlantısı aktif değil. "
                "Lütfen daha sonra tekrar deneyin."
            )

        try:
            response = requests.post(
                self.url,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "messages": messages,
                    "temperature": 0.7
                },
                timeout=30
            )

            response.raise_for_status()

            data = response.json()
            return data["choices"][0]["message"]["content"]

        except Exception as e:
            print(f"GROQ HATASI: {e}")
            raise AIServiceError(
                f"Yapay zekâ servisine bağlanırken hata oluştu: {e}"
            ) from e




    def yanit_uret(self, mesaj, gecmis):
        messages = [
            {
                "role": "system",
                "content": self._sistem_talimati()
            }
        ]

        if gecmis:
            messages.extend(gecmis)

        messages.append(
            {
                "role": "user",
                "content": mesaj
            }
        )

        return self._groq_istek(messages)


ai_service = AIService()