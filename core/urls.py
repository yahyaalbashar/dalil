from django.urls import path
from core.views import home_page, EntityDetailView

urlpatterns = [
    path('', home_page, name='home'),
    path('entity/<int:pk>/', EntityDetailView.as_view(), name='entity_detail'),
]