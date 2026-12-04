
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from flora.serializers.flora_species_serializer import (
    FloraSpeciesSerializer,
    FloraReviewSerializer,
)
from flora.services.flora_service import FloraService


class FloraSpeciesViewSet(viewsets.ViewSet):

    def get_permissions(self):
        return [IsAuthenticated()]

    @extend_schema(
        summary="Cadastrar espécie na flora",
        request=FloraSpeciesSerializer,
        responses={201: FloraSpeciesSerializer},
    )
    def create(self, request):
        serializer = FloraSpeciesSerializer(
            data=request.data,
            context={"request": request}
        )

        serializer.is_valid(raise_exception=True)

        species = FloraService.create_submission(
            user=request.user,
            validated_data=serializer.validated_data
        )

        response_serializer = FloraSpeciesSerializer(
            species,
            context={"request": request}
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )

    @extend_schema(
        summary="Listar catálogo oficial da flora",
        responses={200: FloraSpeciesSerializer(many=True)},
    )
    def list(self, request):
        species = FloraService.list_approved_species()

        serializer = FloraSpeciesSerializer(
            species,
            many=True,
            context={"request": request}
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    @extend_schema(
        summary="Listar espécies pendentes de aprovação",
        responses={200: FloraSpeciesSerializer(many=True)},
    )
    @action(
        detail=False,
        methods=["get"],
        url_path="pending"
    )
    def pending(self, request):
        species = FloraService.list_pending_submissions(
            requester=request.user
        )

        serializer = FloraSpeciesSerializer(
            species,
            many=True,
            context={"request": request}
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    @extend_schema(
        summary="Aprovar ou rejeitar espécie",
        description="Permite que um usuário autorizado aprove ou rejeite uma espécie cadastrada na flora.",
        parameters=[
            OpenApiParameter(
                name="id",
                type=OpenApiTypes.INT,
                location=OpenApiParameter.PATH,
                required=True,
                description="ID da espécie",
            ),
        ],
        request=FloraReviewSerializer,
        responses={
            200: FloraSpeciesSerializer,
        },
    )
    @action(
        detail=True,
        methods=["patch"],
        url_path="review",
    )
    def review(self, request, pk=None):
        serializer = FloraReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        species = FloraService.review_submission(
            requester=request.user,
            species_id=pk,
            status=serializer.validated_data["status"],
            review_note=serializer.validated_data.get(
                "review_note",
                ""
            )
        )

        response_serializer = FloraSpeciesSerializer(
            species,
            context={"request": request}
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK
        )
