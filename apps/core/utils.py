"""Small helpers shared by several apps."""
from django.utils.text import slugify


def unique_slugify(instance, source_value, slug_field="slug"):
    """
    Build a slug from ``source_value`` that is unique for ``instance``'s model.

    Appends ``-2``, ``-3`` ... when the plain slug already exists.
    """
    model = instance.__class__
    base = slugify(source_value) or "item"
    candidate = base
    counter = 2
    queryset = model._default_manager.all()
    if instance.pk:
        queryset = queryset.exclude(pk=instance.pk)
    while queryset.filter(**{slug_field: candidate}).exists():
        candidate = f"{base}-{counter}"
        counter += 1
    return candidate


def split_lines(text):
    """Split a textarea value into a list of non-empty, stripped lines."""
    return [line.strip() for line in (text or "").splitlines() if line.strip()]


def split_commas(text):
    """Split a comma separated string into a list of non-empty items."""
    return [part.strip() for part in (text or "").split(",") if part.strip()]


def get_client_ip(request):
    """Best effort client IP lookup that honours a reverse proxy header."""
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")
