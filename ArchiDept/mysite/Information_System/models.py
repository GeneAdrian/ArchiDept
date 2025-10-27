from django.db import models

profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
academic_year = models.CharField(max_length=20, blank=True)

