from .models import Experience


def get_experiences():
    return (
        Experience.objects.filter(is_visible=True)
        .prefetch_related("achievements", "technologies")
    )
