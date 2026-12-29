from ..serializers.item import (
    CreateItemSerializer,
    ReadItemSerializer,
    UpdateItemSerializer,
    RetrieveItemSerializer,
)
from ..models.item import Item
from ..throttles import CreateItemThrottle, UpdateItemThrottle, DeleteItemThrottle
from rest_framework.permissions import IsAuthenticated
from ..permissions import IsArtisan
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from ...common.pagination import StandardResultSetPagination
from ...storefronts.models.storefront_slug import StorefrontSlug
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from ...utils import delete_cloudinary_image


class CreateItemAPIView(generics.CreateAPIView):
    serializer_class = CreateItemSerializer
    queryset = Item.objects.select_related(
        "storefront", "storefront__artisan__user", "status"
    )
    throttle_classes = [CreateItemThrottle]
    permission_classes = [IsAuthenticated, IsArtisan]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        headers = self.get_success_headers(serializer.data)

        read_item = ReadItemSerializer(
            serializer.instance, context=self.get_serializer_context()
        ).data

        return Response(read_item, status=status.HTTP_201_CREATED, headers=headers)


class RetrieveItemAPIView(generics.RetrieveAPIView):
    serializer_class = RetrieveItemSerializer
    queryset = Item.objects.select_related(
        "storefront", "storefront__artisan__user", "status"
    )
    lookup_field = "pk"
    throttle_classes = []
    permission_classes = [IsAuthenticated]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        read_item = ReadItemSerializer(
            serializer.instance, context=self.get_serializer_context()
        ).data

        return Response(read_item, status=status.HTTP_200_OK)


class UpdateItemAPIView(generics.UpdateAPIView):
    serializer_class = UpdateItemSerializer
    lookup_field = "pk"
    throttle_classes = [UpdateItemThrottle]
    permission_classes = [IsAuthenticated, IsArtisan]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        return Item.objects.filter(
            storefront__artisan__user=self.request.user
        ).select_related("storefront", "storefront__artisan__user", "status")

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        read_item = ReadItemSerializer(
            serializer.instance, context=self.get_serializer_context()
        ).data

        return Response(read_item, status=status.HTTP_200_OK)


class DeleteItemAPIView(generics.DestroyAPIView):
    throttle_classes = [DeleteItemThrottle]
    permission_classes = [IsAuthenticated, IsArtisan]

    def get_queryset(self):
        return Item.objects.filter(storefront__artisan__user=self.request.user)

    def perform_destroy(self, instance):
        delete_cloudinary_image(instance.image)
        instance.delete()


class AllStorefrontItemsAPIView(generics.ListAPIView):
    serializer_class = ReadItemSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = StandardResultSetPagination

    def get_queryset(self):
        slug = self.kwargs.get("slug")
        storefront_slug = get_object_or_404(
            StorefrontSlug.objects.select_related("storefront"), slug=slug
        )
        items = Item.objects.filter(
            storefront=storefront_slug.storefront
        ).select_related("storefront", "storefront__artisan__user", "status")

        return items
