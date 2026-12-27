from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from posts.models import Post, Group, Comment
from django.shortcuts import get_object_or_404
from .serializers import PostSerializer, GroupSerializer, CommentSerializer
from .permissions import IsAuthorOrReadOnly


class PostViewSet(viewsets.ModelViewSet):
    """Представление для работы с постами."""
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = (
        IsAuthenticated,
        IsAuthorOrReadOnly,
    )

    def perform_create(self, serializer):
        """Сохраняет пост, назначая автором текущего пользователя."""
        serializer.save(author=self.request.user)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Представление для работы с группами."""
    queryset = Group.objects.all()
    serializer_class = GroupSerializer


class CommentViewSet(viewsets.ModelViewSet):
    """Представление для работы с комментариями."""
    serializer_class = CommentSerializer
    permission_classes = (
        IsAuthenticated,
        IsAuthorOrReadOnly,
    )

    def get_post(self):
        """Возвращает пост по идентификатору или сообщает о его отсутствии."""
        return get_object_or_404(Post, pk=self.kwargs['post_id'])

    def get_queryset(self):
        """Возвращает комментарии указанного поста."""
        return Comment.objects.filter(post=self.get_post())

    def perform_create(self, serializer):
        """Сохраняет комментарий с указанием автора и связанного поста."""
        serializer.save(
            author=self.request.user,
            post=self.get_post()
        )
