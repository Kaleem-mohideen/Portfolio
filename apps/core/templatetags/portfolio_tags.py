"""Template helpers used across the section templates."""
from django import template

from apps.core.utils import split_commas, split_lines

register = template.Library()


@register.filter
def lines(value):
    """Turn a textarea string into a list of lines."""
    return split_lines(value)


@register.filter
def commas(value):
    """Turn a comma separated string into a list."""
    return split_commas(value)


@register.filter
def initials(value):
    """'Your Name' -> 'YN'."""
    parts = [p for p in str(value).split() if p]
    return "".join(p[0].upper() for p in parts[:2]) or "?"


@register.filter
def stars(value):
    """Render a 1-5 rating as filled/empty star characters."""
    try:
        score = max(0, min(5, int(value)))
    except (TypeError, ValueError):
        score = 0
    return "★" * score + "☆" * (5 - score)


@register.simple_tag
def hue_shift(base, offset):
    """Return a hue shifted by ``offset`` degrees, wrapped to 0-359."""
    try:
        return (int(base) + int(offset)) % 360
    except (TypeError, ValueError):
        return 200


@register.inclusion_tag("core/partials/section_heading.html")
def section_heading(title, subtitle=""):
    """Consistent heading block used at the top of every section."""
    return {"title": title, "subtitle": subtitle}
