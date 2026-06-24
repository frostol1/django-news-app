from django.db import models
from django.contrib.auth.models import User
from django.db.models import CASCADE


class Articles(models.Model):
    Name = models.CharField('Имя',max_length=50)
    anons = models.CharField('Анонс', max_length=250)
    full_text = models.TextField('Текст')
    date = models.DateTimeField('Дата')
    likes = models.ManyToManyField(User, related_name='liked_articles')
    media = models.ImageField('Фото', upload_to='photos/', blank=True, null=True)

    author = models.ForeignKey(User, on_delete=CASCADE, related_name='articles')

    def __str__(self):
        return self.Name

class Comment(models.Model):
    article = models.ForeignKey(Articles, on_delete=models.CASCADE, related_name='comment')
    #ForeignKey Это связь, связать одну модель с другой. А CASCADE Удалит коментарии если Новость удалится Не on_delete - это что удалить?
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comment_author')
    text = models.TextField()
    # это способ связать записи из двух таблиц так, что один объект может быть связан с несколькими другими, и наоборот
    like_comment = models.ManyToManyField(User, related_name='like_comment')

    def __str__(self):
        return str(self.article)

class Reply(models.Model):
    # related_name - имя для «обратной связи» между моделями
    comment_comments = models.ForeignKey(Comment, on_delete=CASCADE, related_name='comments')
    author_comments = models.ForeignKey(User, on_delete=CASCADE, related_name='comments_author')
    text_comments = models.TextField()

    def __str__(self):
        return self.text_comments[:20]