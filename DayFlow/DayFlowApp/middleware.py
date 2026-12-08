import zoneinfo
from urllib.parse import unquote

from django.utils import timezone


class TimezoneMiddleware:
    """Активирует часовой пояс пользователя из cookie 'tz' (его ставит браузер)."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tzname = unquote(request.COOKIES.get('tz', ''))
        if tzname:
            try:
                timezone.activate(zoneinfo.ZoneInfo(tzname))
            except Exception:  # мусор в cookie не должен ронять сайт
                timezone.deactivate()
        else:
            timezone.deactivate()  # используется TIME_ZONE из settings.py
        return self.get_response(request)