from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register("", views.CatViewSet, basename="cat")

urlpatterns = router.urls
