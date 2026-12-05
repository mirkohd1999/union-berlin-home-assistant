from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import logging
import asyncio
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.helpers.event import async_track_time_change
from homeassistant.core import callback

DOMAIN = "union_berlin"
BERLIN = ZoneInfo("Europe/Berlin")
PLATFORMS = ["binary_sensor", "sensor"]

def now():
    return datetime.now(BERLIN)

def today_match(data):
    return next((m for m in data if m[0].date() == now().date()), None)

def next_match(data):
    return next((m for m in data if m[0].date() >= now().date()), None)

ESPN_URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/teams/598/schedule"

def parse_events(events):
    matches = {}
    for event in events:
        for competition in event.get("competitions", []):
            status = competition.get("status", {}).get("type", {})
            label = (status.get("name", "") + " " + status.get("description", "")).lower()
            if any(word in label for word in ("cancel", "postpon", "abandon", "suspend")):
                continue
            if competition.get("neutralSite"):
                continue
            teams = competition.get("competitors", [])
            home = next((t for t in teams if t.get("homeAway") == "home"), {})
            away = next((t for t in teams if t.get("homeAway") == "away"), {})
            if str(home.get("team", {}).get("id")) != "598":
                continue
            stamp = datetime.fromisoformat(event["date"].replace("Z", "+00:00"))
            opponent = away.get("team", {}).get("displayName", "Unbekannt")
            league = event.get("season", {}).get("name") or event.get("league", {}).get("name") or "Unbekannt"
            venue = competition.get("venue", {}).get("fullName", "")
            matches[str(event["id"])] = (stamp.astimezone(BERLIN), opponent, league, venue)
    return matches

class UnionCoordinator(DataUpdateCoordinator):
    async def _async_update_data(self):
        session = async_get_clientsession(self.hass)
        matches = {}
        try:
            async with asyncio.timeout(30):
                # Include results so the sensor stays on after the final whistle.
                for params in ({}, {"fixture": "true"}):
                    async with session.get(ESPN_URL, params=params) as response:
                        response.raise_for_status()
                        payload = await response.json(content_type=None)
                    matches.update(parse_events(payload["events"]))
            return sorted(matches.values())
        except Exception as err:
            raise UpdateFailed(f"Spielplan konnte nicht geladen werden: {err}") from err

async def async_setup_entry(hass, entry):
    coordinator = UnionCoordinator(hass, logging.getLogger(__name__), name=DOMAIN, update_interval=timedelta(minutes=30))
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    @callback
    def tick(_):
        coordinator.async_update_listeners()
    entry.async_on_unload(async_track_time_change(hass, tick, minute=0, second=0))
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True

async def async_unload_entry(hass, entry):
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
