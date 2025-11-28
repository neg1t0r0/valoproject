from django.forms import ModelForm
from .models import CharacterPost, MapPost

class CharacterPostForm(ModelForm):
    class Meta:
        model = CharacterPost
        fields = ['category', 'title', 'comment', 'image1', 'image2']

class MapPostForm(ModelForm):
    class Meta:
        model = MapPost
        fields = ['category', 'title', 'comment', 'image1', 'image2', 'image3']