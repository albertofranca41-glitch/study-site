from django.contrib import admin

from .models import Note, Subject, Topic

admin.site.register([Subject, Topic, Note])
