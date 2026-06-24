from django.contrib import admin
from .models import Articles, Comment, Reply

admin.site.register(Articles)
admin.site.register(Comment)
admin.site.register(Reply)

