from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render, get_object_or_404


from .models import Dish, Ingredient, Category


def index(request):
    template = loader.get_template('coffee/index.html')
    return HttpResponse(template.render({}, request))


def category(request):
    categories = Category.objects.all()
    context = {
        'categories': categories
    }
    template = 'coffee/category.html'
    return render(request, template, context)


def dish_category(request, slug):
    cat = get_object_or_404(Category, slug=slug)
    dishes = Dish.objects.filter(category=cat)
    context = {
        'category': cat,
        'dishes': dishes
    }
    template = 'coffee/dish_category.html'
    return render(request, template, context)


def all_dishes(request):
    dishes = Dish.objects.all()
    context = {
        'dishes': dishes
    }
    template = 'coffee/all_dishes.html'
    return render(request, template, context)


def dish_detail(request, pk):
    dish = get_object_or_404(Dish, id=pk)
    context = {
        'dish': dish
    }
    template = 'coffee/dish_detail.html'
    return render(request, template, context)


def about(request):
    template = loader.get_template('coffee/about.html')
    return HttpResponse(template.render({}, request))