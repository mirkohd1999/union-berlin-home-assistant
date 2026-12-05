from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from . import today_match

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([HomeMatch(entry.runtime_data)])

class HomeMatch(CoordinatorEntity, BinarySensorEntity):
    _attr_name = "Union Berlin Heimspiel"
    _attr_unique_id = "union_berlin_heimspiel"
    _attr_icon = "mdi:soccer"

    @property
    def is_on(self):
        return today_match(self.coordinator.data) is not None

    @property
    def extra_state_attributes(self):
        match = today_match(self.coordinator.data)
        return {"gegner": match[1], "anpfiff": match[0].isoformat(), "wettbewerb": match[2], "stadion": match[3]} if match else {}
