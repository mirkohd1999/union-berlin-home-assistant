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

class UnionCoordinator(DataUpdateCoordinator):
    async def _async_update_data(self):
        session = async_get_clientsession(self.hass)
        n = now()
        season = n.year if n.month >= 7 else n.year - 1
        matches = {}
        try:
            async with asyncio.timeout(30):
                for year in (season, season + 1):
                    async with session.get(f"https://api.openligadb.de/getmatchdata/bl1/{year}") as response:
                        if year != season and response.status == 404:
                            continue
                        response.raise_for_status()
                        rows = await response.json(content_type=None)
                    for row in rows:
                        team = row["team1"]
                        if "union berlin" not in team["teamName"].casefold():
                            continue
                        stamp = datetime.fromisoformat(row["matchDateTimeUTC"].replace("Z", "+00:00"))
                        if stamp.tzinfo is None:
                            stamp = stamp.replace(tzinfo=ZoneInfo("UTC"))
                        matches[row["matchID"]] = (stamp.astimezone(BERLIN), row["team2"]["teamName"])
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
