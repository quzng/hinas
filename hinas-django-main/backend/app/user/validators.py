import re

from django.contrib.auth.password_validation import UserAttributeSimilarityValidator
from django.core.exceptions import ValidationError

from app.user.models import User


def validate_username(username):
    validators = [
        UsernameRegexValidator(),
    ]
    errors = []
    for validator in validators:
        try:
            validator.validate(username)
        except ValidationError as error:
            errors.append(error)
    if errors:
        raise ValidationError(errors)


def validate_password(password, user=None):
    validators = [
        PasswordRegexValidator(),
        PasswordSimilarityValidator(),
    ]
    errors = []
    for validator in validators:
        try:
            validator.validate(password, user)
        except ValidationError as error:
            errors.append(error)
    if errors:
        raise ValidationError(errors)


def validate_email(email):
    validators = [
        EmailRegexValidator(),
    ]
    errors = []
    for validator in validators:
        try:
            validator.validate(email)
        except ValidationError as error:
            errors.append(error)
    if errors:
        raise ValidationError(errors)


class UsernameExistsValidator:
    def validate(self, username):
        if User.objects.filter(username=username).exists():
            raise ValidationError("The ID you gave is already in use.")


class UsernameRegexValidator:
    def __init__(self):
        regex = r"^[a-z0-9_-]{4,16}$"
        self.p = re.compile(regex)

    def validate(self, username):
        if not self.p.match(username):
            raise ValidationError("ID must be between 4~16 lower-case letters, numbers, '_', and '-'.")


class PasswordSimilarityValidator(UserAttributeSimilarityValidator):
    def __init__(self, user_attributes=("username",), max_similarity=0.5):
        super().__init__(user_attributes, max_similarity)

    def validate(self, password, user=None):
        try:
            super().validate(password, user)
        except ValidationError:
            raise ValidationError("Password is similar to {%s}" % user.username)


class PasswordRegexValidator:
    def __init__(self):
        regex = r"^(?=.*[0-9@_#*!])[\w@_#*!]{8,16}$"
        self.p = re.compile(regex)

    def validate(self, password, user=None):
        if not self.p.match(password):
            raise ValidationError(
                "Passwords must be between 8~16 characters. Include at least one number or symbol(@, _, #, *,!)."
            )


class EmailExistsValidator:
    def validate(self, email):
        if User.objects.filter(email=email).exists():
            raise ValidationError("The email you gave is already in use.")


class EmailRegexValidator:
    def __init__(self):
        regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        self.p = re.compile(regex)

    def validate(self, email):
        if not self.p.match(email):
            raise ValidationError("Email is invalid.")


"""
**ERROR 문구**
[E-mail]
이메일 중복:  The email you gave is already in use.
유효하지 않은 이메일:  Email is invalid. 
"""
