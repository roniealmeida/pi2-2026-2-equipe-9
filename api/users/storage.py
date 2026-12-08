
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.utils.deconstruct import deconstructible


@deconstructible
class PrivateDocumentStorage(FileSystemStorage):
    """
    Armazenamento privado para documentos comprobatórios
    enviados durante o cadastro de técnicos.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault(
            "location",
            settings.BASE_DIR / "private_media"
        )

        super().__init__(*args, **kwargs)
