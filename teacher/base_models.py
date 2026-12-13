import re
from django.db import models
from django.db.models import Q
from django.utils import timezone


class SequentialCodeModel(models.Model):
    code_field = None
    code_prefix = None

    class Meta:
        abstract = True

    @classmethod
    def next_code(cls, year=None):
        year = year or timezone.localdate().year
        prefix = f"{cls.code_prefix}-{year}-"
        legacy_prefix = f"{year}-"
        identifiers = cls.objects.filter(
            Q(**{f"{cls.code_field}__startswith": prefix})
            | Q(**{f"{cls.code_field}__startswith": legacy_prefix})
        ).values_list(cls.code_field, flat=True)
        used = [int(match.group(1)) for value in identifiers if (match := re.search(r"(\d+)$", value))]
        return f"{prefix}{max(used, default=0) + 1:03d}"

    def save(self, *args, **kwargs):
        if not getattr(self, self.code_field):
            setattr(self, self.code_field, self.next_code())
        super().save(*args, **kwargs)
