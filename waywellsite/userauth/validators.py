import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

class SpecialPasswordValidator:
    # checks for non-alphanumeric characters with a negative match
    def validate(self, password, user=None):
        if not re.search(r"[^A-Za-z0-9]", password):
            raise ValidationError(
                _("This password must contain special characters."),
                code="password_too_short",
            )

    def get_help_text(self):
        return _(
            "Your password must contain special characters."
        )