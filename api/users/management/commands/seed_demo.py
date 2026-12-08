
import base64
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.hashers import make_password
from django.db import connection, transaction
from django.utils import timezone

from users.models.user_model import (
    User,
    UserRole,
    UserStatus,
    TechnicianApprovalStatus,
)
from users.models.farm_model import Farm
from users.models.technician_profile_model import (
    TechnicianProfile,
    TechnicianType,
)
from analysis.models.search_request_model import SearchRequest
from analysis.models.plant_analysis_result_model import PlantAnalysisResult
from analysis.models.search_error_log_model import SearchErrorLog
from flora.models import FloraSpecies, SpeciesStatus


DEMO_PASSWORD = "Demo@12345"
DEMO_ADMIN_LOGIN = "demo.admin"

# Imagem PNG sintética de 1x1 pixel.
PNG_DATA = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/kXcAAAAASUVORK5CYII="
)


class Command(BaseCommand):
    help = "Cria dados sintéticos para demonstração do AnalisaAI."

    def add_arguments(self, parser):
        parser.add_argument(
            "--confirm",
            action="store_true",
            help="Confirma a criação dos dados de demonstração.",
        )

    def handle(self, *args, **options):
        if not options["confirm"]:
            self.stdout.write(
                self.style.WARNING(
                    "Prévia: serão criados/atualizados 1 administrador, "
                    "15 produtores, 2 técnicos, 15 fazendas, "
                    "24 solicitações e 6 espécies da flora."
                )
            )
            self.stdout.write(
                "Para executar, use: python manage.py seed_demo --confirm"
            )
            return

        db_host = connection.settings_dict.get("HOST") or "localhost"

        if db_host not in ("localhost", "127.0.0.1", "::1", "db"):
            raise CommandError(
                f"Banco remoto não permitido para esta seed (host: {db_host}). "
                "Execute somente no ambiente local."
            )

        with transaction.atomic():
            admin = self.create_admin()
            producers = self.create_producers()
            technicians = self.create_technicians()
            self.create_farms(producers)
            self.create_analyses(producers)
            self.create_flora(producers[0], admin)

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS("Seed de demonstração concluída!"))
        self.stdout.write(f"Administrador: {DEMO_ADMIN_LOGIN}")
        self.stdout.write(f"Produtor: {producers[0].phone}")
        self.stdout.write(f"Técnico aprovado: {technicians[0].phone}")
        self.stdout.write(f"Técnico pendente: {technicians[1].phone}")
        self.stdout.write(f"Senha de todas as contas: {DEMO_PASSWORD}")
        self.stdout.write(
            self.style.WARNING(
                "Todos os dados e credenciais acima são exclusivamente sintéticos."
            )
        )

    def create_admin(self):
        admin, _ = User.objects.update_or_create(
            login_identifier=DEMO_ADMIN_LOGIN,
            defaults={
                "name": "[DEMO] Administrador",
                "phone": None,
                "password_hash": make_password(DEMO_PASSWORD),
                "terms_accepted": True,
                "terms_accepted_at": timezone.now(),
                "is_admin": True,
                "role": UserRole.ADMIN,
                "status": UserStatus.ACTIVE,
                "approval_status": TechnicianApprovalStatus.NOT_REQUIRED,
                "can_approve_technicians": True,
            },
        )
        return admin

    def create_producers(self):
        producers = []

        for number in range(1, 16):
            phone = f"88990000{100 + number}"

            producer = User.objects.filter(phone=phone).first()

            defaults = {
                "name": f"[DEMO] Produtor {number:02d}",
                "password_hash": make_password(DEMO_PASSWORD),
                "terms_accepted": True,
                "terms_accepted_at": timezone.now(),
                "is_admin": False,
                "role": UserRole.PRODUCER,
                "status": UserStatus.ACTIVE,
                "approval_status": TechnicianApprovalStatus.NOT_REQUIRED,
                "can_approve_technicians": False,
            }

            if producer:
                for field, value in defaults.items():
                    setattr(producer, field, value)
                producer.save()
            else:
                producer = User.objects.create(phone=phone, **defaults)

            producers.append(producer)

        return producers

    def create_technicians(self):
        technicians = []

        technician_data = [
            {
                "phone": "88990000201",
                "name": "[DEMO] Técnico Profissional",
                "type": TechnicianType.PROFESSIONAL,
                "approval": TechnicianApprovalStatus.APPROVED,
                "professor": True,
                "can_approve": True,
            },
            {
                "phone": "88990000202",
                "name": "[DEMO] Técnico Estudante Pendente",
                "type": TechnicianType.STUDENT,
                "approval": TechnicianApprovalStatus.PENDING,
                "professor": False,
                "can_approve": False,
            },
        ]

        for data in technician_data:
            technician = User.objects.filter(phone=data["phone"]).first()

            defaults = {
                "name": data["name"],
                "password_hash": make_password(DEMO_PASSWORD),
                "terms_accepted": True,
                "terms_accepted_at": timezone.now(),
                "is_admin": False,
                "role": UserRole.TECHNICIAN,
                "status": UserStatus.ACTIVE,
                "approval_status": data["approval"],
                "can_approve_technicians": data["can_approve"],
            }

            if technician:
                for field, value in defaults.items():
                    setattr(technician, field, value)
                technician.save()
            else:
                technician = User.objects.create(
                    phone=data["phone"],
                    **defaults,
                )

            TechnicianProfile.objects.update_or_create(
                user=technician,
                defaults={
                    "technician_type": data["type"],
                    "is_professor": data["professor"],
                    "institution": "Instituição fictícia - Demonstração",
                    "course": (
                        "Zootecnia"
                        if data["type"] == TechnicianType.STUDENT
                        else "Medicina Veterinária"
                    ),
                    "qualification_description": (
                        "Perfil sintético para demonstração do sistema."
                    ),
                },
            )

            technicians.append(technician)

        return technicians

    def create_farms(self, producers):
        municipalities = [
            "Crateús",
            "Nova Russas",
            "Ipaporanga",
            "Poranga",
            "Tamboril",
            "Independência",
            "Novo Oriente",
            "Quiterianópolis",
            "Ararendá",
            "Ipueiras",
            "Monsenhor Tabosa",
            "Santa Quitéria",
            "Catunda",
            "Hidrolândia",
            "Ipu",
        ]

        for index, producer in enumerate(producers):
            Farm.objects.update_or_create(
                user=producer,
                name=f"[DEMO] Fazenda {index + 1:02d}",
                defaults={
                    "state": "Ceará",
                    "location": "Zona rural - localização fictícia",
                    "municipality": municipalities[index],
                },
            )

    def save_demo_image(self, relative_path):
        destination = Path(settings.MEDIA_ROOT) / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)

        if not destination.exists():
            destination.write_bytes(PNG_DATA)

        return relative_path

    def create_analyses(self, producers):
        examples = [
            {
                "type": SearchRequest.RESULT_COMPLETE,
                "name": "Maniçoba",
                "scientific": "Manihot glaziovii",
                "confidence": Decimal("96.50"),
            },
            {
                "type": SearchRequest.RESULT_PARTIAL,
                "name": "Mamona",
                "scientific": "Ricinus communis",
                "confidence": Decimal("72.00"),
            },
            {
                "type": SearchRequest.RESULT_NOT_FOUND,
                "name": None,
                "scientific": None,
                "confidence": None,
            },
            {
                "type": SearchRequest.RESULT_ERROR,
                "name": None,
                "scientific": None,
                "confidence": None,
            },
        ]

        plants = [
            ("Jurema-preta", "Mimosa tenuiflora"),
            ("Sabiá", "Mimosa caesalpiniifolia"),
            ("Angico", "Anadenanthera colubrina"),
            ("Cansanção", "Cnidoscolus urens"),
            ("Melão-de-são-caetano", "Momordica charantia"),
            ("Erva-de-rato", "Palicourea marcgravii"),
        ]

        for number in range(1, 25):
            example = examples[(number - 1) % len(examples)]
            producer = producers[(number - 1) % len(producers)]

            image_path = self.save_demo_image(
                f"analysis/demo_seed_{number:03d}.png"
            )

            request = SearchRequest.objects.filter(
                user=producer,
                image=image_path,
            ).first()

            request_data = {
                "result_type": example["type"],
                "status": (
                    SearchRequest.STATUS_FAILED
                    if example["type"] == SearchRequest.RESULT_ERROR
                    else SearchRequest.STATUS_COMPLETED
                ),
                "api_status_code": (
                    503
                    if example["type"] == SearchRequest.RESULT_ERROR
                    else 200
                ),
                "finished_at": timezone.now() - timedelta(days=number),
            }

            if request:
                for field, value in request_data.items():
                    setattr(request, field, value)
                request.save()
            else:
                request = SearchRequest.objects.create(
                    user=producer,
                    image=image_path,
                    **request_data,
                )

            if example["type"] in (
                SearchRequest.RESULT_COMPLETE,
                SearchRequest.RESULT_PARTIAL,
            ):
                plant_name, scientific_name = plants[
                    (number - 1) % len(plants)
                ]

                result_data = {
                    "common_name": (
                        example["name"] or plant_name
                    ),
                    "scientific_name": (
                        example["scientific"] or scientific_name
                    ),
                    "susceptible_animal_species": (
                        "Bovinos, caprinos e ovinos."
                    ),
                    "description": (
                        "Registro sintético para demonstração do AnalisaAI."
                    ),
                    "human_risks": (
                        "Informação ilustrativa. Consulte fontes técnicas."
                    ),
                    "common_symptoms": (
                        "Exemplo de sintomas para fins de demonstração."
                    ),
                    "recommended_actions": (
                        "Exemplo ilustrativo. Procure orientação profissional."
                    ),
                    "confidence_score": example["confidence"],
                }

                result = request.results.first()

                if result:
                    for field, value in result_data.items():
                        setattr(result, field, value)
                    result.save()
                else:
                    PlantAnalysisResult.objects.create(
                        search_request=request,
                        **result_data,
                    )
            else:
                request.results.all().delete()

            if example["type"] == SearchRequest.RESULT_ERROR:
                SearchErrorLog.objects.update_or_create(
                    search_request=request,
                    defaults={
                        "request_date": timezone.now(),
                        "status_code": 503,
                        "error_type": SearchErrorLog.ERROR_API_UNAVAILABLE,
                        "error_description": (
                            "Falha sintética de serviço para demonstração."
                        ),
                        "error_response": (
                            "Resposta simulada: serviço temporariamente indisponível."
                        ),
                    },
                )
            else:
                SearchErrorLog.objects.filter(
                    search_request=request
                ).delete()

    def create_flora(self, producer, admin):
        species_data = [
            {
                "scientific": "Manihot glaziovii",
                "popular": "Maniçoba",
                "status": SpeciesStatus.PENDING,
            },
            {
                "scientific": "Ricinus communis",
                "popular": "Mamona",
                "status": SpeciesStatus.PENDING,
            },
            {
                "scientific": "Mimosa tenuiflora",
                "popular": "Jurema-preta",
                "status": SpeciesStatus.APPROVED,
            },
            {
                "scientific": "Anadenanthera colubrina",
                "popular": "Angico",
                "status": SpeciesStatus.APPROVED,
            },
            {
                "scientific": "Cnidoscolus urens",
                "popular": "Cansanção",
                "status": SpeciesStatus.REJECTED,
            },
            {
                "scientific": "Momordica charantia",
                "popular": "Melão-de-são-caetano",
                "status": SpeciesStatus.REJECTED,
            },
        ]

        for index, data in enumerate(species_data, start=1):
            image_path = self.save_demo_image(
                f"flora/submissions/demo_seed_{index:03d}.png"
            )

            reviewed = data["status"] != SpeciesStatus.PENDING

            FloraSpecies.objects.update_or_create(
                scientific_name=data["scientific"],
                defaults={
                    "popular_name": data["popular"],
                    "symptoms": (
                        "Descrição sintética para demonstração acadêmica."
                    ),
                    "image": image_path,
                    "submitted_by": producer,
                    "status": data["status"],
                    "reviewed_by": admin if reviewed else None,
                    "review_note": (
                        "Registro sintético de demonstração."
                        if reviewed
                        else ""
                    ),
                    "reviewed_at": timezone.now() if reviewed else None,
                },
            )
