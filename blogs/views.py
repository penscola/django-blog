from django.shortcuts import render
from django.http import HttpResponse
from .models import Blog

def posts_by_category(request, category_id):
    # Fetch the post that belong to the category with id category_id
    posts = Blog.objects.filter(status='Published', category=category_id)
    context = {
        'posts': posts
    }
    return render(request, 'posts_by_category.html', context)