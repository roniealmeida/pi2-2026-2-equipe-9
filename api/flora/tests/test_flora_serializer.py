
import base64
from io import BytesIO

from PIL import Image
from django.test import SimpleTestCase
from rest_framework.exceptions import ValidationError

from flora.serializers.flora_species_serializer import FloraSpeciesSerializer


class FloraSpeciesSerializerTests(SimpleTestCase):

    def gerar_imagem(self, formato="JPEG", largura=300, altura=300):
        imagem = Image.new(
            "RGB",
            (largura, altura),
            color="green"
        )

        arquivo = BytesIO()
        imagem.save(arquivo, format=formato)

        conteudo = base64.b64encode(
            arquivo.getvalue()
        ).decode("utf-8")

        mime = "image/jpeg" if formato == "JPEG" else "image/png"

        return f"data:{mime};base64,{conteudo}"

    def test_aceita_imagem_jpg_valida(self):
        imagem = self.gerar_imagem("JPEG")

        serializer = FloraSpeciesSerializer()
        resultado = serializer.validate_image(imagem)

        self.assertTrue(resultado.name.endswith(".jpg"))

    def test_aceita_imagem_png_valida(self):
        imagem = self.gerar_imagem("PNG")

        serializer = FloraSpeciesSerializer()
        resultado = serializer.validate_image(imagem)

        self.assertTrue(resultado.name.endswith(".png"))

    def test_rejeita_formato_nao_permitido(self):
        imagem = self.gerar_imagem("JPEG")

        imagem_gif = imagem.replace(
            "data:image/jpeg",
            "data:image/gif"
        )

        serializer = FloraSpeciesSerializer()

        with self.assertRaises(ValidationError):
            serializer.validate_image(imagem_gif)

    def test_rejeita_base64_invalido(self):
        imagem = "data:image/jpeg;base64,@@@"

        serializer = FloraSpeciesSerializer()

        with self.assertRaises(ValidationError):
            serializer.validate_image(imagem)

    def test_rejeita_imagem_acima_de_10_mb(self):
        conteudo = base64.b64encode(
            b"x" * (10 * 1024 * 1024 + 1)
        ).decode("utf-8")

        imagem = f"data:image/jpeg;base64,{conteudo}"

        serializer = FloraSpeciesSerializer()

        with self.assertRaises(ValidationError):
            serializer.validate_image(imagem)

    def test_rejeita_imagem_menor_que_300x300(self):
        imagem = self.gerar_imagem(
            "JPEG",
            largura=200,
            altura=200
        )

        serializer = FloraSpeciesSerializer()

        with self.assertRaises(ValidationError):
            serializer.validate_image(imagem)

    def test_rejeita_conteudo_com_mime_incorreto(self):
        imagem = self.gerar_imagem("JPEG")

        imagem_png = imagem.replace(
            "data:image/jpeg",
            "data:image/png"
        )

        serializer = FloraSpeciesSerializer()

        with self.assertRaises(ValidationError):
            serializer.validate_image(imagem_png)
