from django import forms
from .models import Other

class OtherForm(forms.Form):
    class Meta:
        model = Other
        fields = ['title', 'content', 'email', 'subject']
