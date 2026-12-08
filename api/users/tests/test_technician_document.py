
import tempfile

from django.contrib.auth.hashers import make_password
from django.core.files.storage import FileSystemStorage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models.user_model import (
    User,
    UserRole,
    UserStatus,
    TechnicianApprovalStatus,
)
from users.models.technician_profile_model import (
    TechnicianProfile,
    TechnicianType,
)


class TechnicianDocumentTests(APITestCase):

    def setUp(self):
        # Obtém o campo de documento do perfil técnico.
        self.document_field = TechnicianProfile._meta.get_field("document")

        # Guarda o armazenamento original do projeto.
        self.original_storage = self.document_field.storage

        # Cria uma pasta temporária exclusiva para este teste.
        self.temp_storage = tempfile.TemporaryDirectory()

        # Utiliza um armazenamento independente nos testes.
        self.document_field.storage = FileSystemStorage(
            location=self.temp_storage.name
        )

    def tearDown(self):
        # Restaura o armazenamento original do projeto.
        self.document_field.storage = self.original_storage

        # Remove os arquivos temporários.
        self.temp_storage.cleanup()

        super().tearDown()

    def criar_dados_tecnico(self, document=None):
        dados = {
            "name": "Maria da Silva",
            "accept_terms": True,
            "phone": "+5588999999999",
            "password": "123456",
            "confirm_password": "123456",
            "role": UserRole.TECHNICIAN,
            "technician_type": TechnicianType.STUDENT,
            "institution": "UFC",
            "course": "Sistemas de Informação",
        }

        if document is not None:
            dados["document"] = document

        return dados

    def criar_administrador(self):
        return User.objects.create(
            name="Administrador",
            phone=None,
            login_identifier="admin.principal",
            password_hash=make_password("123456"),
            is_admin=True,
            role=UserRole.ADMIN,
            status=UserStatus.ACTIVE,
        )

    def test_cadastrar_tecnico_com_documento_valido(self):
        documento = SimpleUploadedFile(
            "comprovante.pdf",
            b"%PDF-1.4\nDocumento de teste",
            content_type="application/pdf",
        )

        response = self.client.post(
            reverse("users-list"),
            self.criar_dados_tecnico(documento),
            format="multipart",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
            response.data,
        )

        tecnico = User.objects.get(phone="+5588999999999")
        perfil = TechnicianProfile.objects.get(user=tecnico)

        self.assertTrue(perfil.document)

        self.assertTrue(
            perfil.document.path.startswith(self.temp_storage.name),
            (
                f"Caminho encontrado: {perfil.document.path} | "
                f"Pasta temporária: {self.temp_storage.name}"
            ),
        )

        self.assertEqual(
            tecnico.approval_status,
            TechnicianApprovalStatus.PENDING,
        )

    def test_cadastrar_tecnico_sem_documento(self):
        response = self.client.post(
            reverse("users-list"),
            self.criar_dados_tecnico(),
            format="multipart",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            response.data,
        )

        self.assertIn("document", response.data)
        self.assertEqual(User.objects.count(), 0)

    def test_cadastrar_tecnico_com_formato_invalido(self):
        documento = SimpleUploadedFile(
            "comprovante.txt",
            b"Documento de teste",
            content_type="text/plain",
        )

        response = self.client.post(
            reverse("users-list"),
            self.criar_dados_tecnico(documento),
            format="multipart",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            response.data,
        )

        self.assertIn("document", response.data)
        self.assertEqual(User.objects.count(), 0)

    def test_cadastrar_tecnico_com_documento_maior_que_5_mb(self):
        conteudo = b"%PDF-1.4\n" + (
            b"x" * (5 * 1024 * 1024)
        )

        documento = SimpleUploadedFile(
            "comprovante.pdf",
            conteudo,
            content_type="application/pdf",
        )

        response = self.client.post(
            reverse("users-list"),
            self.criar_dados_tecnico(documento),
            format="multipart",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            response.data,
        )

        self.assertIn("document", response.data)
        self.assertEqual(User.objects.count(), 0)

    def test_administrador_pode_baixar_documento(self):
        administrador = self.criar_administrador()

        tecnico = User.objects.create(
            name="Técnico",
            phone="+5588988888888",
            password_hash=make_password("123456"),
            is_admin=False,
            role=UserRole.TECHNICIAN,
            status=UserStatus.ACTIVE,
            approval_status=TechnicianApprovalStatus.PENDING,
        )

        documento = SimpleUploadedFile(
            "comprovante.pdf",
            b"%PDF-1.4\nDocumento de teste",
            content_type="application/pdf",
        )

        TechnicianProfile.objects.create(
            user=tecnico,
            technician_type=TechnicianType.STUDENT,
            document=documento,
            institution="UFC",
            course="Sistemas de Informação",
        )

        self.client.force_authenticate(user=administrador)

        response = self.client.get(
            reverse(
                "users-download-technician-document",
                kwargs={"pk": tecnico.id},
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.assertIn(
            "attachment",
            response["Content-Disposition"],
        )

        conteudo_baixado = b"".join(response.streaming_content)

        self.assertEqual(
            conteudo_baixado,
            b"%PDF-1.4\nDocumento de teste",
        )

    def test_usuario_sem_permissao_nao_pode_baixar_documento(self):
        usuario = User.objects.create(
            name="Usuário comum",
            phone="+5588977777777",
            password_hash=make_password("123456"),
            is_admin=False,
            role=UserRole.PRODUCER,
            status=UserStatus.ACTIVE,
        )

        self.client.force_authenticate(user=usuario)

        response = self.client.get(
            reverse(
                "users-download-technician-document",
                kwargs={"pk": 999},
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
            response.data,
        )
