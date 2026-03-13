from django.urls import path
from rest_framework.routers import DefaultRouter
from users.api.views import UserApiViewSet

router_users = DefaultRouter()
router_users.register(
    prefix='users', 
    viewset=UserApiViewSet,
    basename='users'
)

url_patterns = []