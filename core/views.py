from django.shortcuts import render
from django.views.generic import DetailView
from core.models import Entity

# Create your views here.
def home_page(request):
    return render(request, 'core/home.html')


class EntityDetailView(DetailView):
    model = Entity
    template_name = 'core/entity_detail.html'
    context_object_name = 'entity'

