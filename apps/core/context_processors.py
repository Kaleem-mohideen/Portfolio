"""Values injected into every template."""
from apps.profiles.models import Profile, SocialLink

from .models import NavItem, SiteSettings


def site_context(request):
    return {
        "site": SiteSettings.load(),
        "profile": Profile.load(),
        "nav_items": NavItem.objects.filter(is_active=True),
        "social_links": SocialLink.objects.filter(is_active=True),
    }
