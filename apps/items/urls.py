from django.urls import path
from .views.item import CreateItemAPIView, AllStorefrontItemsAPIView, UpdateItemAPIView
from .views.status import AllStatusesAPIView

urlpatterns = [
    path("create/", CreateItemAPIView.as_view(), name="create-item"),
    path("<uuid:pk>/update/", UpdateItemAPIView.as_view(), name="update-item"),
    path(
        "storefront/<slug:slug>/",
        AllStorefrontItemsAPIView.as_view(),
        name="all-storefront-items",
    ),
    path("status/all/", AllStatusesAPIView.as_view(), name="all-statuses"),
]
