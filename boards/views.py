from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets, permissions
from .models import Workspace, Board, Group, Task, Comment
from .serializers import (
    WorkspaceSerializer, BoardSerializer, GroupSerializer,
    TaskSerializer, CommentSerializer, UserSerializer
)

@login_required(login_url='/login/')
def index(request):
    return render(request, 'boards/index.html', {'current_user': request.user})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    error = None
    if request.method == 'POST':
        action = request.POST.get('action')
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        if action == 'register':
            if not username or not password:
                error = "Username aur password dono bharna zaroori hai!"
            elif User.objects.filter(username=username).exists():
                error = "Yeh username pehle se liya ja chuka hai, koi aur try karo!"
            else:
                user = User.objects.create_user(username=username, password=password)
                ws = Workspace.objects.create(owner=user, name=f"{username}'s Space")
                Board.objects.create(workspace=ws, name="My First Board", description="Personal Aesthetic Workspace")
                login(request, user)
                return redirect('/')
        else:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('/')
            else:
                error = "Galat username ya password!"

    return render(request, 'boards/login.html', {'error': error})

def logout_view(request):
    logout(request)
    return redirect('/login/')

class WorkspaceViewSet(viewsets.ModelViewSet):
    serializer_class = WorkspaceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Workspace.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class BoardViewSet(viewsets.ModelViewSet):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Board.objects.filter(workspace__owner=self.request.user)

class TaskGroupViewSet(viewsets.ModelViewSet):
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Group.objects.filter(board__workspace__owner=self.request.user)

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(group__board__workspace__owner=self.request.user)

class TaskCommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Comment.objects.filter(task__group__board__workspace__owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]