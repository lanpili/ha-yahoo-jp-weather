# Changelog

## 1.4.4

- Map Yahoo sleet (みぞれ, 霙 or code 52) to `snowy-rainy` so current conditions and forecasts show the correct icon.
- Hide the redundant forecast heading and attribution row in the optional Yahoo weather details enhancement without removing attribution metadata.

## 1.4.3

- Bundle the optional dashboard enhancement and all language packs in the HACS installation. The fixed JavaScript resource URL is `/yahoo_jp_weather/dashboard/yahoo-weather-card.js`.
- Serve the bundled files without persistent browser caching so later integration updates also update the dashboard enhancement.

## 1.4.2

- Assign independent entity identifiers to new locations so a previously configured municipality can be added again after moving an existing entry. Existing weather entity IDs are preserved.
- Validate the Yahoo App forecast before saving a new or changed location.
- Advance current weather and the hourly forecast together at the top of the hour using cached data.
- Update the optional dashboard enhancement to v2.3.1. Refresh in response to dashboard, dialog, and layout changes instead of polling the entire page.
- Make the GitHub release workflow safe to rerun when a release or some of its assets already exist.

## 1.4.1

- Advance hourly forecasts on open Home Assistant dashboards at the top of each hour without fetching Yahoo again.

## 1.4.0

- Use Yahoo's one-hour App forecast feed for true hourly weather data.
- Add hourly precipitation probability, one-hour temperatures, humidity, precipitation, wind speed, and wind direction.
- Map Yahoo thunderstorm weather codes to Home Assistant's `lightning-rainy` condition, including code 54 hourly and code 240 daily forecasts.
- Expose the forecast interval as one hour while retaining daily precipitation probability.
- Include the optional Yahoo weather card v2.3.0 enhancement with height-aware hourly details, full-card tap handling that preserves horizontal dragging, identical hourly-first tab order, and independently loadable JSON language packs.
- Match Yahoo!天気 Japanese terminology (`1時間ごと`, `週間天気`, `日の入`) and allow future languages to be added without changing the main JavaScript.
- Extend the scheduled live probe to cover both Yahoo location pages and the App forecast feed.
- Enforce the one-hour expiry cutoff, reject malformed or timezone-ambiguous App responses, and cap daily forecasts at 10 entries.
- Scope native weather-dialog enhancements strictly to Yahoo-attributed entities.
- Keep an identical dashboard layout in Chinese, Japanese, and English while following Home Assistant's active interface language.

## 1.3.0

- Harden Yahoo HTML section tracking and ignore script, style, template, and noscript content.
- Reject missing or stale publication timestamps, expired forecasts, unusable tables, and implausible weather values.
- Restrict imported, discovered, and requested URLs to Yahoo HTTPS municipality pages and reject redirects.
- Validate a new municipality before atomically committing a reconfiguration.
- Adopt typed config-entry runtime data and explicitly associate the update coordinator with its config entry for Home Assistant 2026.8 compatibility.
- Add config-entry version 2 migration while preserving the existing weather entity unique ID.
- Add privacy-safe diagnostics and categorized update errors.
- Expand standard Home Assistant weather condition mapping and parser format compatibility.
- Add real Home Assistant lifecycle, config-flow, coordinator, weather forecast, diagnostics, lint, typing, and coverage checks.
- Add pinned CI actions, weekly low-frequency live parsing probe, automated release assets, Dependabot, and community security templates.

## 1.2.0

- Add Home Assistant's native reconfigure flow for changing the selected location.
- Preserve the existing weather entity ID and Lovelace references when the location changes.
- Preselect the current prefecture, forecast area, and municipality during reconfiguration.
- Prevent selecting a municipality that is already used by another config entry.

## 1.1.0

- Add guided location selection: prefecture, forecast area, and municipality.
- Add Yahoo weekly forecast parsing for up to eight daily forecasts.
- Add daily precipitation probability.
- Add English, Japanese, and Simplified Chinese configuration UI.
- Preserve compatibility with legacy URL-based YAML imports.

## 1.0.0

- Initial Home Assistant weather entity.
- Add three-hour forecasts, two-day daily forecast, wind, humidity, and precipitation.
