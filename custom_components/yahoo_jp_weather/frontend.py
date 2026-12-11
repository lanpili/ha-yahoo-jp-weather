"""Serve the optional dashboard files included in the HACS package."""

from pathlib import Path

from aiohttp import hdrs, web
from homeassistant.components.http import HomeAssistantView

from .const import DOMAIN

DASHBOARD_URL = f"/{DOMAIN}/dashboard"
DASHBOARD_FILES = Path(__file__).with_name("dashboard")


class YahooWeatherDashboardView(HomeAssistantView):
    """Serve the module and language packs from one stable URL prefix."""

    name = f"{DOMAIN}:dashboard"
    url = f"{DASHBOARD_URL}/yahoo-weather-card.js"
    extra_urls = [
        f"{DASHBOARD_URL}/yahoo-weather-card-i18n/{{language:[a-z][a-z][a-z]?}}.json"
    ]
    requires_auth = False

    async def get(
        self, _request: web.Request, language: str | None = None
    ) -> web.FileResponse:
        """Serve only the bundled script or a language pack matched by the route."""
        if language is None:
            path = DASHBOARD_FILES / "yahoo-weather-card.js"
        else:
            path = DASHBOARD_FILES / "yahoo-weather-card-i18n" / f"{language}.json"
        return web.FileResponse(path, headers={hdrs.CACHE_CONTROL: "no-store"})

    head = get
