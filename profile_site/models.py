from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    summary = models.CharField(max_length=300)
    description = models.TextField()
    category = models.CharField(max_length=100)
    tools_used = models.JSONField(default=list, blank=True)
    challenges = models.TextField(blank=True)
    lessons_learned = models.JSONField(default=list, blank=True)
    image = models.CharField(max_length=255, blank=True)
    links = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title
