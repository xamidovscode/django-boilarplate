from django.contrib import admin

from . import models

admin.site.register(models.Pipeline)
admin.site.register(models.Status)
admin.site.register(models.Lead)
