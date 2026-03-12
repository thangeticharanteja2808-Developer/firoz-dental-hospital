from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from clinic.sitemaps import StaticViewSitemap, ServiceSitemap, BlogSitemap

admin.site.site_header = "🦷 Firoz Dental Hospital Admin"
admin.site.site_title = "Firoz Dental Admin"
admin.site.index_title = "Hospital Management Dashboard"

sitemaps = {
    'static': StaticViewSitemap,
    'services': ServiceSitemap,
    'blog': BlogSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('', include('clinic.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
