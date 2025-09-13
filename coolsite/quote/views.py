import random

from django.db.models import F
from django.http import HttpResponseNotFound
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .forms import *
from .models import *

menu = [{'title': "Цитатник", 'url_name': 'home'},
        {'title': "Добавить цитату", 'url_name': 'add_page'}
        ]


def random_post(posts):
    if len(posts) != 0:
        numbers = []
        weights = []
        for p in posts:
            numbers.append(p.pk)
            weights.append(p.weight)
        num = random.choices(numbers, weights)
        post = posts.get(pk=num[0])
    else:
        post = posts
    return post


def index(request):
    posts = Quote.objects.all()
    post = random_post(posts)
    if len(posts) != 0:
        post.views = F('views') + 1
        post.save()

    context = {
        'post': post,
        'menu': menu,
        'cats': Category.objects.all(),
        'title': 'Главная страница',
        'views': posts.get(slug=post.slug).views,
        'cat_selected': 0,
    }

    return render(request, 'quote/index.html', context=context)


def like(request, slug):
    post = Quote.objects.get(slug=slug)
    post.likes = F('likes') + 1
    post.save(update_fields=['likes'])
    return redirect('home')


def dislike(request, slug):
    post = Quote.objects.get(slug=slug)
    post.dislikes = F('dislikes') + 1
    post.save(update_fields=['dislikes'])
    return redirect('home')


class AddPage(CreateView):
    form_class = AddPostForm
    template_name = 'quote/addpage.html'
    success_url = reverse_lazy('home')

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Добавление цитаты'
        context['menu'] = menu
        return context


def editpost(request, slug):
    post = get_object_or_404(Quote, slug=slug)
    if request.method == 'GET':
        context = {
            'post': post,
            'slug': slug,
            'menu': menu,
            'title': 'Редактирование цитаты',
            'form': EditForm(instance=post)
        }
        return render(request, 'quote/edit.html', context=context)

    elif request.method == 'POST':
        form = AddPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            context = {
                'title': 'Редактирование цитаты',
                'post': post,
                'menu': menu,
                'form': form
            }
            return render(request, 'quote/edit.html', context=context)


class QuoteCategory(ListView):
    model = Quote
    template_name = 'quote/categories.html'
    context_object_name = 'posts'
    allow_empty = False

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Категория - ' + str(context['posts'][0].cat)
        context['menu'] = menu
        context['cat_selected'] = context['posts'][0].cat_id
        return context

    def get_queryset(self):
        return Quote.objects.filter(cat__slug=self.kwargs['cat_slug'], is_published=True)


def pageNotFound(request, exeption):
    return HttpResponseNotFound('<h1>Страница не найдена</h1>')
