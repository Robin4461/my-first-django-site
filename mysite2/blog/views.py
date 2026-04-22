from django.shortcuts import render, HttpResponse, get_object_or_404
from blog.models import *
from blog.forms import *
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.contrib import messages

# Create your views here.



def blog_home(request, **kwargs):
    post = Post.objects.all()
    if kwargs.get('cat_name') != None:
        post = post.filter(category__name=kwargs['cat_name'])
    if kwargs.get('w_username') != None:
        post = post.filter(writer__username=kwargs['w_username'])

    paginator = Paginator(post, 3)
    try:
        page_numb = request.GET.get('page')
        post = paginator.get_page(page_numb)
    except PageNotAnInteger:
        post = paginator.get_page(1)
    except EmptyPage:
        post = paginator.get_page(1)

    context = {'blogpost':post}
    return render(request, 'blog/blog-home.html', context=context)




def blog_single(request, blogid):
    if request.method == 'POST':
        thisform = CommentForm(request.POST)
        if thisform.is_valid():
            thisform.save()
            messages.add_message(request, messages.SUCCESS, 'good')
        else:
            messages.add_message(request, messages.ERROR, 'nnnothing')
    

    post = get_object_or_404(Post, pk=blogid)
    #post = Post.objects.all() --> کد غلط
    allcomment = Comments.objects.filter(post=post.id)
    thisform = CommentForm()
    context = {'blogpost':post, 'comments':allcomment, 'form':thisform}
    return render(request, 'blog/blog-single.html', context=context)


# def blog_category(request, cat_name):
#     post = Post.objects.filter(status=True)
#     blogpost = post.filter(category__name=cat_name)
#     context = {'blogpost': blogpost}
#     return render(request, 'blog/blog-home.html', context)



def blog_search(request):
    post = Post.objects.filter(status=1)
    if request.method == 'GET':
        # به کد زیر walrus  می گویند
        if s:= request.GET.get('s'):
            post = post.filter(bodytext__contains=s, title=s)
    context = {'blogpost':post}
    return render(request, 'blog/blog-home.html', context)




