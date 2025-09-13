from django import forms
from django.core.exceptions import ValidationError

from .models import *


class AddPostForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cat'].empty_label = 'Категория не выбрана'

    class Meta:
        model = Quote
        fields = ['title', 'slug', 'content', 'weight', 'photo', 'is_published', 'cat']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'content': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(Quote.objects.filter(title=title)) > 3:
            raise ValidationError('Нельзя добавить больше трех цитат из одного произведения')

        return title

    def clean_content(self):
        quote = self.cleaned_data['content']
        if len(Quote.objects.filter(content=quote)) != 0:
            raise ValidationError('Одинаковые цитаты публиковать нельзя')
        return quote


class EditForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = Quote
        fields = ['title', 'slug', 'content', 'weight', 'is_published', 'cat']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'content': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(Quote.objects.filter(title=title)) > 3:
            raise ValidationError('Нельзя добавить больше трех цитат из одного произведения')

        return title

