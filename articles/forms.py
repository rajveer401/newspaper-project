from django import forms
from .models import Comment

class CommentForm(forms.ModelForm): #Modelform is a helper that translates databse models into forms
    class Meta:
        model = Comment
        fields = ("comment",)