from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Service, BlogPost


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'monthly'

    def items(self):
        return ['home', 'about', 'services', 'testimonials', 'blog', 'appointment', 'contact']

    def location(self, item):
        return reverse(item)


class ServiceSitemap(Sitemap):
    priority = 0.9
    changefreq = 'monthly'

    def items(self):
        return Service.objects.filter(is_active=True)

    def location(self, item):
        return reverse('service_detail', args=[item.slug])


class BlogSitemap(Sitemap):
    priority = 0.7
    changefreq = 'weekly'

    def items(self):
        return BlogPost.objects.filter(is_published=True)

    def location(self, item):
        return reverse('blog_detail', args=[item.slug])

    def lastmod(self, item):
        return item.created_at
