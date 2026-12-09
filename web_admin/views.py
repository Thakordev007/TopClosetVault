from django.views.generic import TemplateView


class IndexView(TemplateView):
    template_name = 'web_admin/index.html'
