from django import forms


class PredictionForm(forms.Form):

    study_hours = forms.FloatField(
        label="Daily Study Hours",
        min_value=0,
        max_value=24
    )

    sleep_hours = forms.FloatField(
        label="Daily Sleep Hours",
        min_value=0,
        max_value=24
    )

    physical_activity_hours = forms.FloatField(
        label="Daily Physical Activity Hours",
        min_value=0,
        max_value=24
    )

    social_hours = forms.FloatField(
        label="Daily Social Hours",
        min_value=0,
        max_value=24
    )

    extracurricular_hours = forms.FloatField(
        label="Daily Extracurricular Hours",
        min_value=0,
        max_value=24
    )

    def clean(self):

        cleaned_data = super().clean()

        if len(cleaned_data) < 5:
            return cleaned_data

        total_hours = sum(cleaned_data.values())

        if total_hours > 24:
            raise forms.ValidationError(
                "The total of all daily activities cannot exceed 24 hours."
            )

        return cleaned_data