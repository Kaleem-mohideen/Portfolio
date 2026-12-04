from .models import Post


def get_latest_posts(limit=3):
    return Post.objects.published()[:limit]
