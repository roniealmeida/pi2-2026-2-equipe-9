
import base64
import binascii
from io import BytesIO
from uuid import uuid4

from PIL import Image, UnidentifiedImageError
from django.core.files.base import ContentFile
from rest_framework import serializers

from flora.models import FloraSpecies, SpeciesStatus


class FloraSpeciesSerializer(serializers.ModelSerializer):

    MAX_IMAGE_SIZE = 10 * 1024 * 1024
    MIN_IMAGE_DIMENSION = 300

    ALLOWED_MIME_TYPES = {
        "image/jpeg": ("JPEG", "jpg"),
        "image/png": ("PNG", "png"),
    }

    image = serializers.CharField(
        write_only=True,
        required=True,
        allow_blank=False,
    )

    image_url = serializers.SerializerMethodField()

    submitted_by_name = serializers.CharField(
        source="submitted_by.name",
        read_only=True
    )

    class Meta:
        model = FloraSpecies
        fields = [
            "id",
            "scientific_name",
            "popular_name",
            "is_definitive",
            "symptoms",
            "image",
            "image_url",
            "submitted_by_name",
            "status",
            "submitted_at",
        ]
        read_only_fields = [
            "id",
            "image_url",
            "submitted_by_name",
            "status",
            "submitted_at",
        ]

    def get_image_url(self, obj) -> str | None:
        request = self.context.get("request")

        if not obj.image:
            return None

        url = obj.image.url

        if request:
            return request.build_absolute_uri(url)

        return url

    def validate(self, attrs):
        scientific_name = (attrs.get("scientific_name") or "").strip()
        popular_name = (attrs.get("popular_name") or "").strip()

        if not scientific_name and not popular_name:
            raise serializers.ValidationError(
                "Informe pelo menos o nome científico ou o nome popular."
            )

        attrs["scientific_name"] = scientific_name
        attrs["popular_name"] = popular_name

        return attrs

    def validate_image(self, value):
        if not value.startswith("data:image/"):
            raise serializers.ValidationError(
                "A imagem deve estar no formato Base64 Data URI."
            )

        if ";base64," not in value:
            raise serializers.ValidationError(
                "Formato Base64 inválido."
            )

        header, base64_content = value.split(",", 1)

        mime_type = (
            header.replace("data:", "")
            .replace(";base64", "")
        )

        if mime_type not in self.ALLOWED_MIME_TYPES:
            raise serializers.ValidationError(
                "A imagem deve estar no formato JPG ou PNG."
            )

        try:
            image_bytes = base64.b64decode(
                base64_content,
                validate=True
            )
        except (binascii.Error, ValueError):
            raise serializers.ValidationError(
                "O conteúdo Base64 da imagem é inválido."
            )

        if len(image_bytes) > self.MAX_IMAGE_SIZE:
            raise serializers.ValidationError(
                "A imagem não pode ultrapassar 10 MB."
            )

        try:
            with Image.open(BytesIO(image_bytes)) as img:
                expected_format, extension = (
                    self.ALLOWED_MIME_TYPES[mime_type]
                )

                if img.format != expected_format:
                    raise serializers.ValidationError(
                        "O conteúdo não corresponde ao formato informado."
                    )

                width, height = img.size
                img.verify()

        except serializers.ValidationError:
            raise
        except (
            UnidentifiedImageError,
            OSError,
            ValueError
        ):
            raise serializers.ValidationError(
                "Não foi possível ler a imagem enviada."
            )

        if (
            width < self.MIN_IMAGE_DIMENSION
            or height < self.MIN_IMAGE_DIMENSION
        ):
            raise serializers.ValidationError(
                "A imagem deve ter resolução mínima de 300x300 pixels."
            )

        nome_arquivo = f"{uuid4().hex}.{extension}"

        return ContentFile(
            image_bytes,
            name=nome_arquivo
        )


class FloraReviewSerializer(serializers.Serializer):

    status = serializers.ChoiceField(
        choices=[
            SpeciesStatus.APPROVED,
            SpeciesStatus.REJECTED,
        ]
    )

    review_note = serializers.CharField(
        required=False,
        allow_blank=True,
        max_length=2000
    )
