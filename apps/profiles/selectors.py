from .models import Stat


def get_stats():
    return Stat.objects.all()
