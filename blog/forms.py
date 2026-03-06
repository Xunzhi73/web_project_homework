from django import forms

from blog.models import BlogCategory
from .models import UserProfile


class PubBlogForm(forms.Form):
    title=forms.CharField(max_length=200,min_length=2)
    content=forms.CharField(min_length=2)
    category=forms.IntegerField()


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['name', 'bio', 'avatar', 'email', 'github', 'wechat', 'tech_stack']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'tech_stack': forms.TextInput(attrs={'placeholder': '用逗号分隔，如：Python,Django,HTML/CSS'})
        }
        labels = {
            'name': '姓名',
            'bio': '个人简介',
            'avatar': '头像路径',
            'email': '邮箱',
            'github': 'GitHub',
            'wechat': '微信',
            'tech_stack': '技术栈'
        }