from .models import *
from django  import forms


class AddBookForm(forms.ModelForm):
    class Meta:
        model=BookModel
        exclude=['provider']