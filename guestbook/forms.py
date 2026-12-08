
from django import forms  # type: ignore
from .models import Entry

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['name', 'message']

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter your name'
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Write your message here',
                'rows': 4
            }),
        }
