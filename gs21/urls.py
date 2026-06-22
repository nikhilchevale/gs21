from django.contrib import admin
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from myapp import views

#Creating router object
router = DefaultRouter()

#Register StudentViewset with router
router.register('studentapi',views.StudentModelViewSet,basename='student')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include(router.urls)),
    path('auth/',include('rest_framework.urls',namespace='rest_framework'))
]
