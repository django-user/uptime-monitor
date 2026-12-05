from django.db import models
from django.conf import settings


class Monitor(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)
    url = models.URLField()
    interval_minutes = models.IntegerField(default=5)
    expected_status = models.IntegerField(default=200)
    timeout_s = models.IntegerField(default=10)
    is_active = models.BooleanField(default=True)
    last_checked_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name