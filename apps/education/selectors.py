from .models import Certificate, Education


def get_education():
    return Education.objects.all()


def get_certificates():
    return Certificate.objects.all()
