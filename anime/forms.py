from django import forms
from .models import Anime

class AnimeForm(forms.ModelForm):
    class Meta:
        model = Anime
        fields = ["title", "text", "category", "image"]

        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "text": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),
            "category": forms.Select(attrs={
                "class": "form-select"
            }),
        }