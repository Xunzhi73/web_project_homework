from django.shortcuts import render,redirect,reverse
from django.http.response import JsonResponse
from django.urls.base import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods,require_POST,require_GET

from .models import BlogCategory, Blog, BlogComment, UserProfile
from .forms import PubBlogForm, UserProfileForm
from django.db.models import Q, Sum

# Create your views here.
def index(request):
    blogs=Blog.objects.all()
    return render(request,'index.html',context={"blogs":blogs})
def blog_detail(request,blog_id):
    try:
        blog=Blog.objects.get(pk=blog_id)
        # 增加阅读量
        blog.views += 1
        blog.save()
    except Exception as e:
        blog=None
    return render(request,'blog_detail.html',context={'blog':blog})
@require_http_methods(['GET','POST'])
@login_required(login_url=reverse_lazy("zlauth:login"))
def pub_blog(request):
    if request.method == 'GET':
        categories = BlogCategory.objects.all()
        return render(request,'pub_blog.html',context={'categories':categories})
    else:
        form=PubBlogForm(request.POST)
        if form.is_valid():
            title=form.cleaned_data.get('title')
            content=form.cleaned_data.get('content')
            category_id=form.cleaned_data.get('category')
            blog=Blog.objects.create(title=title,content=content,category_id=category_id,author=request.user)
            return JsonResponse({'code':200,'message':"博客发布成功！",'data':{"blog_id":blog.id}})
        else:
            print(form.errors)
            return JsonResponse({'code':400,'message':'参数错误！'})

@require_POST
@login_required(login_url=reverse_lazy("zlauth:login"))
def pub_comment(request):
        blog_id = request.POST.get('blog_id')
        content = request.POST.get('content')
        BlogComment.objects.create(blog_id=blog_id,content=content,author=request.user)
        return redirect(reverse('blog:blog_detail',kwargs={'blog_id':blog_id}))

@require_GET
def search(request):
    q=request.GET.get('q')
    blogs=Blog.objects.filter(Q(title__icontains=q)|Q(content__icontains=q)).all()
    return render(request,'index.html',context={"blogs": blogs})

@login_required(login_url=reverse_lazy("zlauth:login"))
def about(request):
    # 计算博客统计数据
    blog_count = Blog.objects.count()
    total_views = Blog.objects.aggregate(total=Sum('views'))['total'] or 0
    comment_count = BlogComment.objects.count()
    
    # 获取或创建用户资料
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        # 如果用户资料不存在，创建一个默认的
        profile = UserProfile.objects.create(user=request.user)
    
    # 将技术栈字符串转换为列表
    tech_stack = profile.tech_stack.split(',')
    
    return render(request, 'about.html', context={
        'profile': profile,
        'tech_stack': tech_stack,
        'blog_count': blog_count,
        'total_views': total_views,
        'comment_count': comment_count
    })

@login_required(login_url=reverse_lazy("zlauth:login"))
def edit_profile(request):
    # 获取或创建用户资料
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect(reverse('blog:about'))
    else:
        form = UserProfileForm(instance=profile)
    
    return render(request, 'edit_profile.html', context={'form': form})



