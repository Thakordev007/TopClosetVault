from django.conf import settings

def brand(request):
    return {
        'BRAND_NAME': 'TopClosetVault',
        'CONCIERGE_PHONE': settings.CONCIERGE_PHONE,
        'CONCIERGE_PHONE_LINK': settings.CONCIERGE_PHONE_LINK,
    }
