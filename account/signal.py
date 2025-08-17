import itertools
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.utils.text import slugify
from .models import Blog

@receiver(pre_save, sender=Blog)
def generate_unique_slug(sender, instance, **kwargs):
    if not instance.slug:
        base_slug = slugify(instance.blog_title)
        slug = base_slug
        for i in itertools.count(1):
            if not Blog.objects.filter(slug=slug).exists():
                break
            slug = f"{base_slug}-{i}"
        instance.slug = slug
