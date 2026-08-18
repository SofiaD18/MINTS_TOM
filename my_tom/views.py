from django.views.generic import TemplateView
from tom_observations.models import BaseTarget


class AboutView(TemplateView):
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        return {'targets': BaseTarget.objects.all()}

from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import TDECadenceForm


def create_tde_cadence(request):

    if request.method == "POST":
        form = TDECadenceForm(request.POST)

        if form.is_valid():

            parameters = {
                "initial_cadence": form.cleaned_data["initial_cadence"],
                "rapid_fade_threshold": form.cleaned_data["rapid_fade_threshold"],
                "rapid_fade_cadence": form.cleaned_data["rapid_fade_cadence"],
                "slow_fade_cadence": form.cleaned_data["slow_fade_cadence"],
                "maximum_cadence": form.cleaned_data["maximum_cadence"],
                "max_observations": form.cleaned_data["max_observations"],
            }

            # For now, just print them so we can verify everything works.
            print(parameters)

            messages.success(
                request,
                "TDE cadence parameters received."
            )

            return redirect("create_tde_cadence")

    else:
        form = TDECadenceForm()

    return render(
        request,
        "cadence.html",
        {"form": form},
    )