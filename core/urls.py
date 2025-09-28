
from django.contrib import admin
from django.urls import path
from users.views import UserDetail, UsersList, AuthToken
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.conf.urls.static import static
from django.conf import settings

schema_view = get_schema_view(
    openapi.Info(
        title="Monitor API",
        default_version='v0.0.1',
        description="Monitor API ",
        contact=openapi.Contact(email="contact@bechirmady.tech"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("users", UsersList.as_view(), name="user_list"),
    path("users/<int:pk>", UserDetail.as_view(), name="user_detail"),
    path('login', AuthToken.as_view(), name="login_user"),
    path('docs/swagger', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('docs/redoc', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
