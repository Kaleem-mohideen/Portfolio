"""Contact form endpoint that works with and without JavaScript."""
import time

from django.conf import settings
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect
from django.urls import reverse
from django.views import View

from apps.core.utils import get_client_ip

from .forms import ContactForm

SESSION_KEY = "contact_last_submit"


def _wants_json(request):
    return request.headers.get("X-Requested-With") == "XMLHttpRequest"


class ContactSubmitView(View):
    http_method_names = ["post"]

    def post(self, request):
        wants_json = _wants_json(request)
        last = request.session.get(SESSION_KEY, 0)
        wait = settings.CONTACT_COOLDOWN_SECONDS - (time.time() - last)
        if wait > 0:
            return self._fail(request, wants_json, {"__all__": [f"Please wait {int(wait) + 1} seconds before sending another message."]}, 429)

        form = ContactForm(request.POST)
        if not form.is_valid():
            errors = {field: list(errs) for field, errs in form.errors.items()}
            return self._fail(request, wants_json, errors, 400)

        message = form.save(commit=False)
        message.ip_address = get_client_ip(request)
        message.save()
        request.session[SESSION_KEY] = time.time()

        text = "Thanks! Your message was sent."
        if wants_json:
            return JsonResponse({"ok": True, "message": text})
        messages.success(request, text)
        return redirect(reverse("core:home") + "#contact")

    @staticmethod
    def _fail(request, wants_json, errors, status):
        if wants_json:
            return JsonResponse({"ok": False, "errors": errors}, status=status)
        first = next(iter(errors.values()))[0]
        messages.error(request, first)
        return redirect(reverse("core:home") + "#contact")
