from django.db import models

# Create your models here.

class TranslationJob(models.Model):
    source_text = models.TextField()
    source_language = models.CharField(max_length=10)
    target_language = models.CharField(max_length=10)
    translated_text = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20, default="pending")  
    priority = models.CharField(max_length=10, default="normal")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Job {self.id} ({self.status})"
