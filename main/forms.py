from .models import Articles, Comment, Reply
from django import forms

class ArticlesForm(forms.ModelForm):
    class Meta:
        model = Articles
        fields = ['anons','full_text','date','media']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']

class ReplyForm(forms.ModelForm):
    class Meta:
        model = Reply
        fields = ['text_comments']