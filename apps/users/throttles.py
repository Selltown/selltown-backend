from ..common.throttles.base import FormattedThrottleMixin
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class RegistrationThrottle(FormattedThrottleMixin, AnonRateThrottle):
    scope = "registration"


class LoginThrottle(FormattedThrottleMixin, AnonRateThrottle):
    scope = "login"


class SendOTPThrottle(FormattedThrottleMixin, AnonRateThrottle):
    scope = "send_otp"


class VerifyOTPThrottle(FormattedThrottleMixin, AnonRateThrottle):
    scope = "verify_otp"


class LogoutThrottle(FormattedThrottleMixin, UserRateThrottle):
    scope = "logout"


class PasswordResetRequestThrottle(FormattedThrottleMixin, AnonRateThrottle):
    scope = "password_reset_request"


class PasswordResetVerifyThrottle(FormattedThrottleMixin, AnonRateThrottle):
    scope = "password_reset_verify"


class PasswordResetConfirmThrottle(FormattedThrottleMixin, AnonRateThrottle):
    scope = "password_reset_confirm"


class ChangePasswordThrottle(FormattedThrottleMixin, UserRateThrottle):
    scope = "change_password"


class UpdateUserThrottle(FormattedThrottleMixin, UserRateThrottle):
    scope = "update_user"


class DeleteUserThrottle(FormattedThrottleMixin, UserRateThrottle):
    scope = "delete_user"
