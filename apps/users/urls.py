from django.urls import path
from .views.user import (
    CreateUserView,
    LoginView,
    VerifyOTPView,
    ResendOTPView,
    LogoutView,
    UpdateUserAPIView,
    OtpDeliveryAPIView,
    PhoneNumberVerificationOTPView,
    DeleteUserAPIView,
)
from .views.password_reset import (
    PasswordResetRequestAPIView,
    PasswordResetVerifyAPIView,
    PasswordResetConfirmAPIView,
)
from .views.change_password import ChangePasswordAPIView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("register/", CreateUserView.as_view(), name="create-user"),
    path("login/", LoginView.as_view(), name="login"),
    path("verify-otp/", VerifyOTPView.as_view(), name="verify-otp"),
    path("resend-otp/", ResendOTPView.as_view(), name="resend-otp"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("update/", UpdateUserAPIView.as_view(), name="update-user"),
    path("delete/", DeleteUserAPIView.as_view(), name="delete-user"),
    path(
        "password-reset/request/",
        PasswordResetRequestAPIView.as_view(),
        name="password-reset-request",
    ),
    path(
        "password-reset/verify/",
        PasswordResetVerifyAPIView.as_view(),
        name="password-reset-verify",
    ),
    path(
        "password-reset/confirm/",
        PasswordResetConfirmAPIView.as_view(),
        name="password-reset-confirm",
    ),
    path("change-password/", ChangePasswordAPIView.as_view(), name="change-password"),
    path("token-refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    # verifying a newly updated phone number
    path("send-otp/", OtpDeliveryAPIView.as_view(), name="send-otp"),
    path(
        "phone-number-verification/",
        PhoneNumberVerificationOTPView.as_view(),
        name="verify-phone-number",
    ),
]
