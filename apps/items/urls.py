from django.urls import path
from .views.item import (
    CreateItemAPIView,
    AllStorefrontItemsAPIView,
    UpdateItemAPIView,
    RetrieveItemAPIView,
    DeleteItemAPIView,
)
from .views.status import AllStatusesAPIView

urlpatterns = [
    path("create/", CreateItemAPIView.as_view(), name="create-item"),
    path("<uuid:pk>/update/", UpdateItemAPIView.as_view(), name="update-item"),
    path("<uuid:pk>/detail/", RetrieveItemAPIView.as_view(), name="retrieve-item"),
    path("<uuid:pk>/delete/", DeleteItemAPIView.as_view(), name="delete-item"),
    path(
        "storefront/<slug:slug>/",
        AllStorefrontItemsAPIView.as_view(),
        name="all-storefront-items",
    ),
    path("status/all/", AllStatusesAPIView.as_view(), name="all-statuses"),
]
