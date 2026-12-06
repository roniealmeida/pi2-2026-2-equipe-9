
import logging

from openai import OpenAI
from decouple import config

from core.ai.prompt import PROMPT
from core.ai.responses.plant_analysis_response import PlantAnalysisResponse


logger = logging.getLogger(__name__)


class GPTService:

    @staticmethod
    def analyse_image(image_data: str, mime_type: str) -> PlantAnalysisResponse:
        response = None

        try:
            client = OpenAI(api_key=config("OPENAI_API_KEY"))

            # GPT Vision usa data URL
            image_url = f"data:{mime_type};base64,{image_data}"

            response = client.responses.create(
                model="gpt-4.1-mini",
                input=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "input_text",
                                "text": PROMPT
                            },
                            {
                                "type": "input_image",
                                "image_url": image_url
                            }
                        ]
                    }
                ],
                text={
                    "format": {
                        "type": "json_object"
                    }
                }
            )

            result = PlantAnalysisResponse.from_json(response.output_text)

        except Exception as ex:
            logger.error(
                "Falha na análise com OpenAI. Tipo: %s",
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

        return result
