
from django.db import transaction
from django.utils import timezone
from django.db.models import Q

from rest_framework.exceptions import (
    PermissionDenied,
    ParseError,
    NotFound,
    ValidationError,
)


from flora.models import FloraSpecies, SpeciesStatus
from users.models.user_model import (
    UserRole,
    UserStatus,
    TechnicianApprovalStatus,
)
from users.services.user_service import UserService


class FloraService:

    @staticmethod
    def _can_register_species(user):
        """
        Verifica se o usuário pode cadastrar espécies.

        Somente técnicos ativos e aprovados podem cadastrar.
        """

        return (
            user.status == UserStatus.ACTIVE
            and user.role == UserRole.TECHNICIAN
            and user.approval_status == TechnicianApprovalStatus.APPROVED
        )

    @staticmethod
    def _can_review_species(user):
        """
        Verifica se o usuário pode aprovar ou rejeitar espécies.

        Reutiliza a regra de autorização já existente no projeto.
        """

        return UserService._can_approve_technicians(user)

    @staticmethod
    @transaction.atomic
    def create_submission(user, validated_data):
        """
        Cadastra uma nova espécie para análise.

        Toda espécie começa com status pendente.
        O responsável pelo cadastro é obtido da autenticação.
        """

        if not FloraService._can_register_species(user):
            raise PermissionDenied(
                "Somente técnicos ativos e aprovados podem cadastrar espécies."
            )

        scientific_name = (
            validated_data.get("scientific_name") or ""
        ).strip()

        popular_name = (
            validated_data.get("popular_name") or ""
        ).strip()
        if not scientific_name and not popular_name:
            raise ValidationError(
                "Informe pelo menos o nome científico ou o nome popular."
            )

        filtros = Q()

        if scientific_name:
            filtros |= Q(scientific_name__iexact=scientific_name)

        if popular_name:
            filtros |= Q(popular_name__iexact=popular_name)

        if filtros and FloraSpecies.objects.filter(filtros).exists():
            raise ValidationError(
                "Já existe uma espécie cadastrada com esse nome científico ou popular."
            )

        validated_data["scientific_name"] = scientific_name
        validated_data["popular_name"] = popular_name

        species = FloraSpecies.objects.create(
            submitted_by=user,
            status=SpeciesStatus.PENDING,
            **validated_data
         )

        return species

    @staticmethod
    def list_approved_species():
        """
        Retorna somente espécies aprovadas para o catálogo oficial.
        """

        return FloraSpecies.objects.filter(
            status=SpeciesStatus.APPROVED
        ).select_related(
            "submitted_by",
            "reviewed_by"
        )

    @staticmethod
    def list_pending_submissions(requester):
        """
        Lista espécies pendentes para administradores
        e técnicos com autorização especial.
        """

        if not FloraService._can_review_species(requester):
            raise PermissionDenied(
                "Você não tem permissão para analisar espécies."
            )

        return FloraSpecies.objects.filter(
            status=SpeciesStatus.PENDING
        ).select_related(
            "submitted_by"
        )

    @staticmethod
    @transaction.atomic
    def review_submission(
        requester,
        species_id,
        status,
        review_note=""
    ):
        """
        Aprova ou rejeita uma espécie cadastrada.
        """

        if not FloraService._can_review_species(requester):
            raise PermissionDenied(
                "Você não tem permissão para aprovar ou rejeitar espécies."
            )

        if status not in [
            SpeciesStatus.APPROVED,
            SpeciesStatus.REJECTED
        ]:
            raise ParseError(
                "Situação de aprovação inválida."
            )

        try:
            species = FloraSpecies.objects.select_for_update().get(
                id=species_id
            )
        except FloraSpecies.DoesNotExist:
            raise NotFound(
                "Espécie não encontrada."
            )

        if species.status != SpeciesStatus.PENDING:
            raise ParseError(
                "Esta espécie não está aguardando aprovação."
            )
        if species.submitted_by_id == requester.id:
            raise PermissionDenied(
                "Você não pode aprovar ou rejeitar uma espécie cadastrada por você."
        )

        species.status = status
        species.reviewed_by = requester
        species.review_note = review_note
        species.reviewed_at = timezone.now()

        species.save(
            update_fields=[
                "status",
                "reviewed_by",
                "review_note",
                "reviewed_at",
            ]
        )

        return species
