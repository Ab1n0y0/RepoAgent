import os

from django.conf import settings
from django.core.wsgi import get_wsgi_application
from django.http import JsonResponse
from django.urls import path

settings.configure(
    DEBUG=False,
    LOGGING={
        "version": 1,
        "disable_existing_loggers": False,
        "handlers": {"console": {"class": "logging.StreamHandler"}},
        "loggers": {"django.db.query_budget": {"handlers": ["console"]}},
    },
    SECRET_KEY=os.environ["SECRET_KEY"],
    ALLOWED_HOSTS=os.environ.get("ALLOWED_HOSTS", "localhost").split(","),
    ROOT_URLCONF=__name__,
    MIDDLEWARE=["django.middleware.query_budget.QueryBudgetMiddleware"],
    DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": "/tmp/demo.db"}},
    QUERY_BUDGET={"MAX_QUERIES": 20, "MAX_REPEATS": 5, "ACTION": "log"},
)
application = get_wsgi_application()

from django.db import connection  # noqa: E402


def slow(request):
    """Deliberate N+1 so the warning shows in the logs."""
    with connection.cursor() as cursor:
        for i in range(10):
            cursor.execute("SELECT %s", [i])
    return JsonResponse({"queries": 10})


def health(request):
    return JsonResponse({"ok": True})


urlpatterns = [path("", health), path("slow/", slow)]
