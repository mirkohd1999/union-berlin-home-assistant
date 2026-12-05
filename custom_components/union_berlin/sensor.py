from homeassistant.components.sensor import SensorEntity, SensorDeviceClass
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from . import next_match

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([NextMatch(entry.runtime_data), Opponent(entry.runtime_data)])

class NextMatch(CoordinatorEntity, SensorEntity):
    _attr_name = "Union Berlin Naechstes Heimspiel"
    _attr_unique_id = "union_berlin_naechstes_heimspiel"
    _attr_device_class = SensorDeviceClass.TIMESTAMP

    @property
    def native_value(self):
        match = next_match(self.coordinator.data)
        return match[0] if match else None

class Opponent(CoordinatorEntity, SensorEntity):
    _attr_name = "Union Berlin Gegner"
    _attr_unique_id = "union_berlin_gegner"
    _attr_icon = "mdi:soccer"

    @property
    def native_value(self):
        match = next_match(self.coordinator.data)
        return match[1] if match else None
