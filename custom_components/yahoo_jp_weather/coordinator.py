"""Yahoo! Japan weather data coordinator."""

from __future__ import annotations

import logging
from datetime import datetime
from urllib.parse import urlencode

import aiohttp
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_URL
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .api_parser import parse_weather_api
from .const import APP_API_URL, APP_API_USER_AGENT, DEFAULT_UPDATE_INTERVAL, DOMAIN
from .parser import WeatherData
from .regions import parse_location_url, validate_municipality_url

LOGGER = logging.getLogger(__name__)


class YahooWeatherError(Exception):
    """A Yahoo App request failed, with a category for diagnostics."""

    def __init__(self, category: str, message: str) -> None:
        super().__init__(message)
        self.category = category


def weather_api_url(municipality: str) -> str:
    """Build the Yahoo App forecast URL for a municipality."""
    query = urlencode(
        {
            "date": "week",
            "hours": "onehourand3",
            "jis": municipality,
            "output": "json",
            "precipdecimal": "1",
            "v": "2",
        }
    )
    return f"{APP_API_URL}?{query}"


async def async_fetch_weather(hass: HomeAssistant, url: str) -> WeatherData:
    """Fetch and validate the same forecast during setup and updates."""
    session = async_get_clientsession(hass)
    try:
        async with session.get(
            url,
            headers={"User-Agent": APP_API_USER_AGENT},
            timeout=aiohttp.ClientTimeout(total=20),
            allow_redirects=False,
        ) as response:
            if 300 <= response.status < 400:
                raise YahooWeatherError(
                    "redirect", "Yahoo weather redirect was rejected"
                )
            if response.status != 200:
                raise YahooWeatherError(
                    f"http_{response.status}", f"Yahoo returned HTTP {response.status}"
                )
            payload = await response.text(encoding="utf-8")
        return parse_weather_api(payload)
    except TimeoutError as err:
        raise YahooWeatherError("timeout", "Yahoo weather request timed out") from err
    except aiohttp.ClientError as err:
        raise YahooWeatherError(
            "network", f"Yahoo weather request failed: {err}"
        ) from err
    except ValueError as err:
        raise YahooWeatherError("parse", f"Invalid Yahoo weather data: {err}") from err


class YahooJapanWeatherCoordinator(DataUpdateCoordinator[WeatherData]):
    """Fetch and parse Yahoo! Japan weather."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(
            hass,
            LOGGER,
            config_entry=entry,
            name=DOMAIN,
            update_interval=DEFAULT_UPDATE_INTERVAL,
        )
        self.url = validate_municipality_url(entry.data[CONF_URL])
        location = parse_location_url(self.url)
        if location is None:
            raise ValueError("Yahoo municipality code was not found")
        self.api_url = weather_api_url(location[2])
        self.last_error_category: str | None = None
        self.last_successful_update: datetime | None = None

    async def _async_update_data(self) -> WeatherData:
        try:
            data = await async_fetch_weather(self.hass, self.api_url)
        except YahooWeatherError as err:
            self.last_error_category = err.category
            raise UpdateFailed(str(err)) from err
        self.last_error_category = None
        self.last_successful_update = dt_util.now()
        return data
