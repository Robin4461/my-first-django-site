from django import template
from blog.models import *

register = template.Library()



@register.inclusion_tag('blog/blog-popular.html')
def latestpost():
    blogpost = Post.objects.filter(status=True).order_by('-published_date')[:2]
    return {'blogpost':blogpost}



@register.inclusion_tag('blog/blog-category.html')
def postcategories():
    blogpost = Post.objects.all()
    categories = Category.objects.all()
    category_dict = {}
    for name in categories:
        category_dict[name] = blogpost.filter(category=name).count()
    return {'allcategories' : category_dict}



# @register.simple_tag('blog/blog-home.html')
# def CountComments(blogid):
#     return Comments.objects.filter(post=blogid).count()
 