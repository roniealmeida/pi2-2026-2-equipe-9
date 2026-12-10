
from io import BytesIO

from PIL import Image

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from rest_framework.test import APIClient
from rest_framework import status

from flora.models import FloraSpecies, SpeciesStatus
from users.models.user_model import (
    User,
    UserRole,
    UserStatus,
    TechnicianApprovalStatus,
)


class FloraReviewAndCatalogTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.technician = User.objects.create(
            name="Tecnico Revisor",
            phone="88992222221",
            password_hash="senha123",
            role=UserRole.TECHNICIAN,
            status=UserStatus.ACTIVE,
            approval_status=TechnicianApprovalStatus.APPROVED,
            can_approve_technicians=True,
        )

        self.admin = User.objects.create(
            name="Administrador",
            login_identifier="admin_teste",
            password_hash="senha123",
            role=UserRole.ADMIN,
            status=UserStatus.ACTIVE,
            is_admin=True,
        )

        self.producer = User.objects.create(
            name="Produtor",
            phone="88992222222",
            password_hash="senha123",
            role=UserRole.PRODUCER,
            status=UserStatus.ACTIVE,
        )

        self.unauthorized_technician = User.objects.create(
            name="Tecnico Sem Permissao",
            phone="88992222223",
            password_hash="senha123",
            role=UserRole.TECHNICIAN,
            status=UserStatus.ACTIVE,
            approval_status=TechnicianApprovalStatus.APPROVED,
            can_approve_technicians=False,
        )

        self.inactive_technician = User.objects.create(
            name="Tecnico Inativo",
            phone="88992222224",
            password_hash="senha123",
            role=UserRole.TECHNICIAN,
            status=UserStatus.INACTIVE,
            approval_status=TechnicianApprovalStatus.APPROVED,
            can_approve_technicians=True,
        )

    def gerar_imagem(self):
        imagem = Image.new("RGB", (300, 300), color="green")
        arquivo = BytesIO()
        imagem.save(arquivo, format="JPEG")

        return SimpleUploadedFile(
            "planta.jpg",
            arquivo.getvalue(),
            content_type="image/jpeg",
        )

    def criar_especie(self, status_especie=SpeciesStatus.PENDING, autor=None):
        return FloraSpecies.objects.create(
            scientific_name="Mimosa tenuiflora",
            popular_name="Jurema-preta",
            symptoms="Sintomas de teste",
            image=self.gerar_imagem(),
            submitted_by=autor or self.producer,
            status=status_especie,
        )

    def autenticar(self, usuario):
        self.client.force_authenticate(user=usuario)

    # RF013 - Revisão e validação de espécies

    def test_tecnico_autorizado_lista_especies_pendentes(self):
        self.criar_especie()

        self.autenticar(self.technician)

        resposta = self.client.get("/api/plants/pending/")

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)

    def test_administrador_consegue_aprovar_especie(self):
        especie = self.criar_especie()
        self.autenticar(self.admin)

        resposta = self.client.patch(
            f"/api/plants/{especie.id}/review/",
            {
                "status": SpeciesStatus.APPROVED,
                "review_note": "Espécie validada.",
            },
            format="json",
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        especie.refresh_from_db()

        self.assertEqual(especie.status, SpeciesStatus.APPROVED)
        self.assertEqual(especie.reviewed_by, self.admin)
        self.assertEqual(especie.review_note, "Espécie validada.")
        self.assertIsNotNone(especie.reviewed_at)

    def test_tecnico_autorizado_consegue_rejeitar_especie(self):
        especie = self.criar_especie()
        self.autenticar(self.technician)

        resposta = self.client.patch(
            f"/api/plants/{especie.id}/review/",
            {
                "status": SpeciesStatus.REJECTED,
                "review_note": "Informações insuficientes.",
            },
            format="json",
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        especie.refresh_from_db()

        self.assertEqual(especie.status, SpeciesStatus.REJECTED)
        self.assertEqual(especie.reviewed_by, self.technician)
        self.assertEqual(especie.review_note, "Informações insuficientes.")
        self.assertIsNotNone(especie.reviewed_at)

    def test_produtor_nao_consegue_listar_pendentes(self):
        self.autenticar(self.producer)

        resposta = self.client.get("/api/plants/pending/")

        self.assertEqual(
            resposta.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_produtor_nao_consegue_revisar_especie(self):
        especie = self.criar_especie()
        self.autenticar(self.producer)

        resposta = self.client.patch(
            f"/api/plants/{especie.id}/review/",
            {"status": SpeciesStatus.APPROVED},
            format="json",
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_tecnico_sem_permissao_nao_consegue_revisar(self):
        especie = self.criar_especie()
        self.autenticar(self.unauthorized_technician)

        resposta = self.client.patch(
            f"/api/plants/{especie.id}/review/",
            {"status": SpeciesStatus.APPROVED},
            format="json",
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_tecnico_inativo_nao_consegue_revisar(self):
        especie = self.criar_especie()
        self.autenticar(self.inactive_technician)

        resposta = self.client.patch(
            f"/api/plants/{especie.id}/review/",
            {"status": SpeciesStatus.APPROVED},
            format="json",
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_tecnico_nao_pode_revisar_propria_especie(self):
        especie = self.criar_especie(autor=self.technician)
        self.autenticar(self.technician)

        resposta = self.client.patch(
            f"/api/plants/{especie.id}/review/",
            {"status": SpeciesStatus.APPROVED},
            format="json",
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_nao_permite_revisar_especie_ja_revisada(self):
        especie = self.criar_especie(
            status_especie=SpeciesStatus.APPROVED
        )
        self.autenticar(self.technician)

        resposta = self.client.patch(
            f"/api/plants/{especie.id}/review/",
            {"status": SpeciesStatus.REJECTED},
            format="json",
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_revisao_de_especie_inexistente_retorna_404(self):
        self.autenticar(self.technician)

        resposta = self.client.patch(
            "/api/plants/99999/review/",
            {"status": SpeciesStatus.APPROVED},
            format="json",
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    # RF015 - Consulta de informações sobre espécies

    def test_catalogo_lista_apenas_especies_aprovadas(self):
        aprovada = self.criar_especie(
            status_especie=SpeciesStatus.APPROVED
        )
        self.criar_especie(
            status_especie=SpeciesStatus.PENDING
        )
        self.criar_especie(
            status_especie=SpeciesStatus.REJECTED
        )

        self.autenticar(self.producer)

        resposta = self.client.get("/api/plants/")

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["id"], aprovada.id)

    def test_catalogo_retorna_lista_vazia_sem_especies_aprovadas(self):
        self.criar_especie(
            status_especie=SpeciesStatus.PENDING
        )
        self.criar_especie(
            status_especie=SpeciesStatus.REJECTED
        )

        self.autenticar(self.producer)

        resposta = self.client.get("/api/plants/")

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 0)

    def test_catalogo_exige_autenticacao(self):
        resposta = self.client.get("/api/plants/")

        self.assertEqual(
            resposta.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
