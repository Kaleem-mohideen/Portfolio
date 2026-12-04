from django.conf import settings
from django.views.generic import DetailView, ListView

from .models import Post


class PostListView(ListView):
    template_name = "blog/post_list.html"
    context_object_name = "posts"

    def get_paginate_by(self, queryset):
        return settings.BLOG_PAGE_SIZE

    def get_queryset(self):
        queryset = Post.objects.published()
        tag = self.request.GET.get("tag")
        if tag:
            queryset = queryset.filter(tags__icontains=tag)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["active_tag"] = self.request.GET.get("tag", "")
        return context


class PostDetailView(DetailView):
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return Post.objects.published()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["more_posts"] = Post.objects.published().exclude(pk=self.object.pk)[:2]
        return context
