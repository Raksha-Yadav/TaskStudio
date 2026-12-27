from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Workspace, Board, Group, Task, Comment

admin.site.register(Workspace)
admin.site.register(Board)
admin.site.register(Group)
admin.site.register(Task)
admin.site.register(Comment)
