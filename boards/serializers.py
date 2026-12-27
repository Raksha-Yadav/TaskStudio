from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Workspace, Board, Group, Task, Comment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class CommentSerializer(serializers.ModelSerializer):
    author_name = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Comment
        fields = ['id', 'task', 'author', 'author_name', 'content', 'created_at']
        read_only_fields = ['author']


class TaskSerializer(serializers.ModelSerializer):
    assignee_name = serializers.ReadOnlyField(source='assignee.username')
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'group', 'title', 'assignee', 'assignee_name',
            'status', 'priority', 'due_date', 'created_at', 'comments'
        ]


class GroupSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)

    class Meta:
        model = Group
        fields = ['id', 'board', 'title', 'color', 'position', 'tasks']


class BoardSerializer(serializers.ModelSerializer):
    groups = GroupSerializer(many=True, read_only=True)

    class Meta:
        model = Board
        fields = ['id', 'workspace', 'name', 'description', 'created_at', 'groups']


class WorkspaceSerializer(serializers.ModelSerializer):
    boards = BoardSerializer(many=True, read_only=True)
    owner_name = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Workspace
        fields = ['id', 'name', 'description', 'owner', 'owner_name', 'members', 'created_at', 'boards']
        read_only_fields = ['owner']