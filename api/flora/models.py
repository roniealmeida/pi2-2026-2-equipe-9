
from django.db import models

from users.models.user_model import User


class SpeciesStatus(models.TextChoices):
    PENDING = "pendente", "Pendente"
    APPROVED = "aprovado", "Aprovado"
    REJECTED = "rejeitado", "Rejeitado"


class FloraSpecies(models.Model):
    id = models.BigAutoField(primary_key=True)

    scientific_name = models.CharField(
        max_length=150,
        blank=True
    )

    popular_name = models.CharField(
        max_length=150,
        blank=True
    )

    is_definitive = models.BooleanField(
    default=True
    )

    symptoms = models.TextField(
        max_length=500,
        blank=True
    )

    image = models.ImageField(
        upload_to="flora/submissions/"
    )

    submitted_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="flora_submissions"
    )

    status = models.CharField(
        max_length=20,
        choices=SpeciesStatus.choices,
        default=SpeciesStatus.PENDING
    )

    reviewed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="flora_reviews"
    )

    review_note = models.TextField(
        blank=True
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    reviewed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        db_table = "FloraSpecies"
        ordering = ["-submitted_at"]

    def __str__(self):
        return self.scientific_name
