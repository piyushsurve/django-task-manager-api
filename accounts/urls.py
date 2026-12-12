from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from .views import RegisterView
from .admin_views import UserListView, AssignRoleView

urlpatterns = [
    # Authentication
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Admin-only endpoints
    path('users/', UserListView.as_view(), name='user-list'),
    path(
        'users/<int:user_id>/assign-role/',
        AssignRoleView.as_view(),
        name='assign-role'
    ),
]
