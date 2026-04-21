from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.shortcuts import render, redirect
from django.views.generic import DetailView, CreateView, UpdateView, DeleteView

from .config import OwnewComment
from .forms import LoginUserForm, RegisterUserForm, CommentForm
from .models import Category, Product, Branches, News, ApiVisitor, Comment
from .tests import get_api_visitor
from django.views.generic import ListView, TemplateView
from django.urls import reverse


def page_not_found(request, exception):
    return render(request, '404.html', status=404)


# def main_page(request):
#     categories = Category.objects.all()
#     latest_news = News.objects.order_by('-id').first()
#
#     popular_products = Product.objects.annotate(
#         views_count=Count('views')
#     ).order_by('-views_count', '-id')[:8]
#
#     context = {
#         'title': 'MyCafe',
#         'cats': categories,
#         'latest_news': latest_news,
#         'popular_products': popular_products,
#     }
#     return render(request, 'MyCafe/index.html', context)

class MainPage(TemplateView):
    template_name = 'MyCafe/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['title'] = 'MyCafe'
        context['cats'] = Category.objects.all()
        context['latest_news'] = News.objects.order_by('-id').first()
        context['popular_products'] = Product.objects.annotate(
            views_count=Count('views')
        ).order_by('-views_count', '-id')[:8]
        if self.request.user.is_authenticated:
            context['comment_form'] = CommentForm()
        context['comments'] = Comment.objects.all().order_by('-id')
        return context


# def menu_page(request, slug=None):
#     categories = Category.objects.all()
#     products = Product.objects.all().order_by('-id')
#     if slug:
#         products = products.filter(category__slug=slug).order_by('-id').distinct()
#     context = {
#         'title': 'MyCafe',
#         'cats': categories,
#         'products': products,
#     }
#     return render(request, 'MyCafe/menu.html', context)

class MenuPage(ListView):
    model = Product
    template_name = 'MyCafe/menu.html'
    context_object_name = 'products'

    def get_queryset(self):  # вывод продуктов + по слагу категории без повторения
        query = Product.objects.all().order_by('-id')
        slug = self.kwargs.get('slug')
        if slug:
            query = query.filter(category__slug=slug).distinct()
        return query

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'MyCafe/menu'
        context['cats'] = Category.objects.all()
        return context


class ProductDetail(DetailView):
    model = Product
    template_name = 'MyCafe/product_detail.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.object
        ip = get_api_visitor(self.request)
        if ApiVisitor.objects.filter(ip=ip).exists():
            product.views.add(ApiVisitor.objects.get(ip=ip))
        else:
            ApiVisitor.objects.create(ip=ip)
            product.views.add(ApiVisitor.objects.get(ip=ip))

        context['title'] = product.title
        context['cats'] = Category.objects.all()
        context['related_products'] = Product.objects.filter(
            category__in=product.category.all()
        ).exclude(
            id=product.id
        ).distinct()[:4]
        return context


# def news_page(request):
#     news = News.objects.all().order_by('-id')
#     categories = Category.objects.all()
#
#     context = {
#         'title': 'MyCafe/news',
#         'news': news,
#         'cats': categories
#     }
#     return render(request, 'MyCafe/news.html', context)

class NewsPage(ListView):
    model = News
    template_name = 'MyCafe/news.html'
    context_object_name = 'news'
    ordering = ['-id']

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'MyCafe/branches'
        context['cats'] = Category.objects.all()
        return context


class NewsDetail(DetailView):
    model = News
    template_name = 'MyCafe/news_detail.html'
    context_object_name = 'news'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        news = self.object

        ip = get_api_visitor(self.request)
        visitor, created = ApiVisitor.objects.get_or_create(ip=ip)

        if not news.views.filter(id=visitor.id).exists():
            news.views.add(visitor)

        context['title'] = news.title
        categories = Category.objects.all()
        context['cats'] = categories

        return context


# def branches_page(request):
#     categories = Category.objects.all()
#     branches = Branches.objects.all().order_by('-id')
#     context = {
#         'title': 'MyCafe/news',
#         'branches': branches,
#         'cats': categories,
#
#     }
#     return render(request, 'MyCafe/branches.html', context)

class BranchesPage(ListView):
    model = Branches
    template_name = 'MyCafe/branches.html'
    context_object_name = 'branches'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'MyCafe/branches'
        context['cats'] = Category.objects.all()
        return context


def login_user_view(request):
    if request.user.is_authenticated:
        return redirect('main')
    else:
        if request.method == 'POST':
            form = LoginUserForm(data=request.POST)
            if form.is_valid():
                user = form.get_user()
                if user:
                    login(request, user)
                    return redirect('main')
        else:
            form = LoginUserForm()

    context = {
        'title': 'Авторизация',
        'form': form,
        'cats': Category.objects.all()

    }
    return render(request, 'MyCafe/login.html', context)


def logout_user_view(request):
    logout(request)
    return redirect('main')


def register_user_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = RegisterUserForm(data=request.POST)
            if form.is_valid():
                user = form.save()
                return redirect('login')
        else:
            form = RegisterUserForm()

        context = {
            'title': 'Регистрация',
            'form': form,
            'cats': Category.objects.all()

        }
        return render(request, 'MyCafe/register.html', context)
    else:
        return redirect('main')


def comment_save(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CommentForm(data=request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.author = request.user
                comment.save()
        return redirect('main')
    else:
        return redirect('login')


class CommentUpdate(LoginRequiredMixin, OwnewComment, UpdateView):
    form_class = CommentForm
    model = Comment
    login_url = 'login'
