class AppError(Exception):
    pass


class DuplicateEmailError(AppError):
    pass


class AuthError(AppError):
    pass
