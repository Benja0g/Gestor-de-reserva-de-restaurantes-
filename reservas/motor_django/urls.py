from django.contrib import admin
from django.urls import path, include
from restaurante.views import inicio
from restaurante.urls import api_urlpatterns, web_urlpatterns

urlpatterns = [
    path('', inicio, name='inicio'),
    path('', include(web_urlpatterns)),
    path('admin/', admin.site.urls),
    path('api/', include(api_urlpatterns)),
]