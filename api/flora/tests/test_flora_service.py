
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from rest_framework.exceptions import ValidationError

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
                "symptoms": "Pode causar intoxicacao em animais.",
                "image": imagem,
            },
        )

        self.addCleanup(especie.image.delete, save=False)

        self.assertIsInstance(especie, FloraSpecies)
        self.assertEqual(especie.status, SpeciesStatus.PENDING)
        self.assertEqual(especie.submitted_by, self.technician)
        self.assertEqual(especie.scientific_name, "Mimosa tenuiflora")

    def test_bloqueia_nome_cientifico_duplicado(self):
        imagem1 = SimpleUploadedFile(
            name="planta1.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        especie = FloraService.create_submission(
            user=self.technician,
            validated_data={
                "scientific_name": "Mimosa tenuiflora",
                "popular_name": "Jurema-preta",
                "symptoms": "",
                "image": imagem1,
            },
        )

        self.addCleanup(especie.image.delete, save=False)

        imagem2 = SimpleUploadedFile(
            name="planta2.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        with self.assertRaises(ValidationError):
            FloraService.create_submission(
                user=self.technician,
                validated_data={
                    "scientific_name": "Mimosa tenuiflora",
                    "popular_name": "Outra jurema",
                    "symptoms": "",
                    "image": imagem2,
                },
            )

    def test_bloqueia_nome_popular_duplicado(self):
        imagem1 = SimpleUploadedFile(
            name="planta1.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        especie = FloraService.create_submission(
            user=self.technician,
            validated_data={
                "scientific_name": "Mimosa tenuiflora",
                "popular_name": "Jurema-preta",
                "symptoms": "",
                "image": imagem1,
            },
        )

        self.addCleanup(especie.image.delete, save=False)

        imagem2 = SimpleUploadedFile(
            name="planta2.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        with self.assertRaises(ValidationError):
            FloraService.create_submission(
                user=self.technician,
                validated_data={
                    "scientific_name": "Outra especie",
                    "popular_name": "Jurema-preta",
                    "symptoms": "",
                    "image": imagem2,
                },
            )
    def test_cadastra_especie_apenas_com_nome_cientifico(self):
        imagem = SimpleUploadedFile(
            name="planta.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        especie = FloraService.create_submission(
            user=self.technician,
            validated_data={
                "scientific_name": "Mimosa tenuiflora",
                "popular_name": "",
                "symptoms": "",
                "image": imagem,
                "is_definitive": False,
            },
        )

        self.addCleanup(especie.image.delete, save=False)

        self.assertEqual(especie.scientific_name, "Mimosa tenuiflora")
        self.assertEqual(especie.popular_name, "")
        self.assertFalse(especie.is_definitive)
        self.assertEqual(especie.status, SpeciesStatus.PENDING)

    def test_cadastra_especie_apenas_com_nome_popular(self):
        imagem = SimpleUploadedFile(
            name="planta.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        especie = FloraService.create_submission(
            user=self.technician,
            validated_data={
                "scientific_name": "",
                "popular_name": "Jurema-preta",
                "symptoms": "",
                "image": imagem,
                "is_definitive": False,
            },
        )

        self.addCleanup(especie.image.delete, save=False)

        self.assertEqual(especie.scientific_name, "")
        self.assertEqual(especie.popular_name, "Jurema-preta")
        self.assertFalse(especie.is_definitive)
        self.assertEqual(especie.status, SpeciesStatus.PENDING)

    def test_impede_cadastro_sem_nomes(self):
        imagem = SimpleUploadedFile(
            name="planta.jpg",
            content=b"imagem de teste",
            content_type="image/jpeg",
        )

        with self.assertRaises(ValidationError):
            FloraService.create_submission(
                user=self.technician,
                validated_data={
                    "scientific_name": "",
                    "popular_name": "",
                    "symptoms": "",
                    "image": imagem,
                    "is_definitive": False,
                },
            )