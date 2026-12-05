
import base64
import logging

from google import genai
from google.genai import types
from decouple import config

from core.ai.prompt import PROMPT
from core.ai.responses.plant_analysis_response import PlantAnalysisResponse


logger = logging.getLogger(__name__)


class GeminiService:

    @staticmethod
    def analyse_image(image_data: str, mime_type: str) -> PlantAnalysisResponse:

        response = None
        client = None

        try:
            image_bytes = base64.b64decode(image_data)

            client = genai.Client(
                api_key=config("GEMINI_API_KEY"),
                http_options=types.HttpOptions(
                    timeout=30000,
                    retry_options=types.HttpRetryOptions(
                        attempts=3,
                        initial_delay=1,
                        max_delay=5,
                        exp_base=2,
                        jitter=1,
                        http_status_codes=[408, 429, 500, 502, 503, 504]
                    )
                )
            )

            response = client.models.generate_content(
                model=config("GEMINI_MODEL", default="gemini-3.1-flash-lite"),
                contents=[
                    PROMPT,
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=mime_type
                    )
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )

            result = PlantAnalysisResponse.from_json(response.text)

        except Exception as ex:

            logger.error(
                "Falha na análise com Gemini. Tipo: %s",
                type(ex).__name__
            )

            result = PlantAnalysisResponse(
                ResultType=4,
                ResponseContent="",
                ErrorMessage=(
                    "Não foi possível concluir a análise da imagem. "
                    "Tente novamente mais tarde."
                ),
                AnalysisResults=[]
            )

        finally:
            if client is not None:
                client.close()

        return result
