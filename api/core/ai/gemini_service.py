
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

        try:
            image_bytes = base64.b64decode(image_data)

            client = genai.Client(
                api_key=config("GEMINI_API_KEY"),
                http_options=types.HttpOptions(
                    timeout=90000
                )
            )

            response = client.models.generate_content(
                model="gemini-3.8-flash",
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

            logger.exception("Erro ao realizar análise com Gemini")

            result = PlantAnalysisResponse(
                ResultType=4,
                ResponseContent=response.text if response and response.text else "",
                ErrorMessage=str(ex),
                AnalysisResults=[]
            )

        finally:
            if 'client' in locals():
                client.close()

        return result
