from django.contrib import admin
from django.urls import path
from profileapp.views import profile_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', profile_view),
]
