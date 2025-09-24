# from django.shortcuts import render

# def index(request):
#     return render(request,'index.html')

# from django.views.generic import View
# from django.http import HttpResponse

# class CBView(View):
#     def get(self,request):
#         return HttpResponse("CLASS BASED VIEWS ARE COOL!")


# from django.views.generic import View, TemplateView
# from django.http import HttpResponse

# class IndexView(TemplateView):
#     template_name = "index.html"

#     def get_context_data(self,**kwargs):
#         context = super().get_context_data(**kwargs)
#         context['injectme'] = 'BASIC INJECTION!'
#         return context


from django.views.generic import (View, TemplateView,
                                  ListView, DetailView,
                                  CreateView, UpdateView,
                                  DeleteView)
from .models import *

from django.urls import reverse_lazy


class IndexView(TemplateView):
    template_name = "index.html"

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        context['injectme'] = 'BASIC INJECTION!'
        return context

class SchoolListView(ListView):
    context_object_name = 'schools'
    model = School


class SchoolDetailView(DetailView):
    context_object_name = 'school_detail'
    model = School
    template_name = 'basic_app/school_detail.html'


class SchoolCreateView(CreateView):
    fields = ('name', 'principal', 'location')
    model = School


class SchoolUpdateView(UpdateView):
    fields = ('name', 'principal')
    model = School


class SchoolDeleteView(DeleteView):
    model = School
    success_url = reverse_lazy("basic_app:list")
