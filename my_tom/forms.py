from django import forms


class TDECadenceForm(forms.Form):

    initial_cadence = forms.FloatField(
        label="Initial cadence",
        help_text="Time between the first observations, in days.",
        initial=1.0,
        min_value=0.01,
    )

    rapid_fade_threshold = forms.FloatField(
        label="Rapid fading threshold",
        help_text="Fading rate that triggers the rapid cadence, in mag/day.",
        initial=0.20,
        min_value=0.0,
    )

    rapid_fade_cadence = forms.FloatField(
        label="Rapid-fade cadence",
        help_text="Time between observations during rapid fading, in days.",
        initial=0.5,
        min_value=0.01,
    )

    slow_fade_cadence = forms.FloatField(
        label="Slow-fade cadence",
        help_text="Time between observations during slow fading, in days.",
        initial=3.0,
        min_value=0.01,
    )

    maximum_cadence = forms.FloatField(
        label="Maximum cadence",
        help_text="Maximum allowed time between observations, in days.",
        initial=7.0,
        min_value=0.01,
    )

    max_observations = forms.IntegerField(
        label="Maximum number of observations",
        initial=20,
        min_value=1,
    )