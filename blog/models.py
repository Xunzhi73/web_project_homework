from django.db import models
from django.contrib.auth import get_user_model
User=get_user_model()

# Create your models here.
class BlogCategory(models.Model):
    name=models.CharField(max_length=200,verbose_name='分类名称')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name='博客分类'
        verbose_name_plural=verbose_name

class Blog(models.Model):
    title=models.CharField(max_length=200,verbose_name="标题")
    content=models.TextField(verbose_name="内容")
    pub_time=models.DateTimeField(auto_now_add=True,verbose_name="发布时间")
    category=models.ForeignKey(BlogCategory,on_delete=models.CASCADE,verbose_name="分类")
    author=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name="作者")
    views=models.IntegerField(default=0,verbose_name="阅读量")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name='博客'
        verbose_name_plural=verbose_name
        ordering=['-pub_time']

class BlogComment(models.Model):
    content=models.TextField(verbose_name="内容")
    pub_time=models.DateTimeField(auto_now_add=True,verbose_name="发布时间")
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE,related_name='comments',verbose_name="所属博客")
    author=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name="作者")

    def __str__(self):
        return self.content

    class Meta:
        verbose_name='评论'
        verbose_name_plural=verbose_name
        ordering = ['-pub_time']

class UserProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,verbose_name="用户")
    name=models.CharField(max_length=100,verbose_name="姓名",default="博主名称")
    bio=models.TextField(verbose_name="个人简介",default="你好！我是一名热爱技术的开发者，专注于Web开发和编程技术分享。这个博客是我记录学习心得、分享技术经验的地方。我希望通过这个平台，与更多志同道合的朋友交流学习，共同进步。")
    avatar=models.CharField(max_length=255,verbose_name="头像",default="image/xiang.jpg")
    email=models.EmailField(verbose_name="邮箱",default="example@example.com")
    github=models.URLField(verbose_name="GitHub",default="https://github.com/username")
    wechat=models.CharField(max_length=100,verbose_name="微信",default="wechat_username")
    tech_stack=models.CharField(max_length=255,verbose_name="技术栈",default="Python,Django,HTML/CSS,JavaScript,Bootstrap,MySQL")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name='用户资料'
        verbose_name_plural=verbose_name