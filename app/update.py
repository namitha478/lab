from.models import lab
from django import forms

class sample_form(forms.ModelForm):
    class Meta:
        model=lab
        fields='__all__'