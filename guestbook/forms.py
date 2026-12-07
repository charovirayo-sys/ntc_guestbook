from django import forms
from .models import Entry

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com (optional)'}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your guestbook message...'}),
        }