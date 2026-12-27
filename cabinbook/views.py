from django.conf import settings
from django.views.generic import TemplateView


class LandingPageView(TemplateView):
    template_name = "index.html"


class BookingPageView(TemplateView):
    template_name = "booking.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Sans clé API, la recherche par phrase n'est pas proposée au patient.
        context["ai_enabled"] = bool(settings.ANTHROPIC_API_KEY)
        return context


class MentionsLegalesView(TemplateView):
    template_name = "mentions-legales.html"


class PolitiqueConfidentialiteView(TemplateView):
    template_name = "politique-de-confidentialite.html"


class ContactPageView(TemplateView):
    template_name = "contact.html"


class AnnuaireView(TemplateView):
    template_name = "annuaire.html"


class ReviewPageView(TemplateView):
    template_name = "avis.html"
