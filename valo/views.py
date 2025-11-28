from django.shortcuts import render
from django.views.generic import TemplateView, ListView
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import CharacterPostForm, MapPostForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import CharacterPost, MapPost
from django.views.generic import DetailView
from django.views.generic import DeleteView

# Create your views here.

class IndexView(ListView):
    template_name = 'index.html'
    queryset = MapPost.objects.order_by('-posted_at')
    paginate_by = 9

@method_decorator(login_required, name = 'dispatch')
class CreateMapView(CreateView):

    form_class = MapPostForm
    template_name = 'post_map.html'
    success_url = reverse_lazy('valo:post_done')

    def form_valid(self, form):
        postdata = form.save(commit = False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)
    
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'

class CategoryView(ListView):

    template_name = 'index.html'
    paginate_by = 9

    def get_queryset(self):
        category_id = self.kwargs['category']
        categories = MapPost.objects.filter(category = category_id).order_by('-posted_at')
        return categories
    
class UserView(ListView):
    
    template_name = 'index.html'
    paginate_by = 9

    def get_queryset(self):
        user_id = self.kwargs['user']
        user_list = MapPost.objects.filter(user = user_id).order_by('-posted_at')
        return user_list
    
class DetailView(DetailView):
    template_name = 'detail.html'
    model = MapPost

class MypageView(ListView):
    
    template_name = 'mypage.html'
    paginate_by = 9

    def get_queryset(self):
        queryset = MapPost.objects.filter(user = self.request.user).order_by('-posted_at')
        return queryset
    
class ValoDeleteView(DeleteView):
    
    model = MapPost
    template_name = 'valo_delete.html'
    success_url = reverse_lazy('valo:mypage')

    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
