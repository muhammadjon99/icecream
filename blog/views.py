from django.shortcuts import render, redirect
from .models import *
# Create your views here.

def index(request):
    home = Home.objects.all()
    post = Post.objects.all()
    comment = Comment.objects.all()
    product = Product.objects.all()
    order = Order.objects.all()
    other = Other.objects.all()
    mahsulot = {
        'home': home,
        'post': post,
        'comment': comment,
        'product': product,
        'order': order,
        'other': other,
    }
    return render(request, 'sahifalar/index.html', context=mahsulot)
def about(request):
    return render(request, 'sahifalar/about.html')
def contact(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        content = request.POST.get('content')

        Other.objects.create(
            title=title,
            email=email,
            subject=subject,
            content=content
        )
        return redirect('contact')

    return render(request, 'sahifalar/contact.html')
def gallery(request):
    return render(request, 'sahifalar/gallery.html')
def service(request):
    return render(request, 'sahifalar/service.html')
def product(request):
    return render(request, 'sahifalar/product.html')

def detail(request, slug):
    maxsulot = Product.objects.get(slug = slug)
    return render(request, 'detail.html', {'product': maxsulot})
