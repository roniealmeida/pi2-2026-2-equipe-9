
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from flora.models import FloraSpecies, SpeciesStatus
from flora.services.flora_service import FloraService
from users.models.user_model import User


class FloraServiceTests(TestCase):

    def setUp(self):
        self.technician = User.objects.create(
            name="Tecnico Teste",
            phone="88992222222",
            password_hash="senha123",
            role="tecnico",
            status=1,
            approval_status="aprovado",
        )

    def test_tecnico_aprovado_cadastra_especie_pendente(self):
        imagem = SimpleUploadedFile(
            name="planta_teste.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        especie = FloraService.create_submission(
            user=self.technician,
            validated_data={
                "scientific_name": "Mimosa tenuiflora",
                "popular_name": "Jurema-preta",
                "symptoms": "Pode causar intoxicação em animais.",
                "image": imagem,
            },
        )

        self.addCleanup(especie.image.delete, save=False)

        self.assertIsInstance(especie, FloraSpecies)

        self.assertEqual(
            especie.status,
            SpeciesStatus.PENDING,
        )

        self.assertEqual(
            especie.submitted_by,
            self.technician,
        )

        self.assertEqual(
            especie.scientific_name,
            "Mimosa tenuiflora",
        )
