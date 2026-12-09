from django import forms
from .models import Athlete

class AthleteForm(forms.ModelForm):
    class Meta:
        model = Athlete
        fields = [ 'surname', 'name', 'sport', 'age', 'coach', 'image']

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 5 or age > 100):
            raise forms.ValidationError("Sportchining yoshi 5 dan 100 gacha bo'lishi kerak!")
        return age