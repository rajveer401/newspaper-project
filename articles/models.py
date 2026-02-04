from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models
from django.urls import reverse


class Article(models.Model):
    title = models.CharField(max_length=255)
    body = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("article_detail", kwargs={"pk": self.pk})
    
class Comment(models.Model): #Comments is basically refers to a table added to article via a Many to one rel which means many comment can be in one article.
    article = models.ForeignKey(Article, related_name='comments', on_delete=models.CASCADE)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    comment = models.CharField(max_length=150)
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # return f'Comment by {self.author} on {self.article}'
        return self.comment
    
    def get_absolute_url(self):
        return reverse("article_list")  # Redirect to article list after comment is added