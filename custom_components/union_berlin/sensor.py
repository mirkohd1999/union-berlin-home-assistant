from homeassistant.components.sensor import SensorEntity, SensorDeviceClass
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from . import next_match, now

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([NextMatch(entry.runtime_data), Opponent(entry.runtime_data), HomeSchedule(entry.runtime_data)])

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

class HomeSchedule(CoordinatorEntity, SensorEntity):
    _attr_name = "Union Berlin Heimspiele"
    _attr_unique_id = "union_berlin_heimspiele"
    _attr_icon = "mdi:calendar"

    @property
    def native_value(self):
        return sum(m[0].date() >= now().date() for m in self.coordinator.data)

    @property
    def extra_state_attributes(self):
        return {"spiele": [
            {"anpfiff": m[0].isoformat(), "gegner": m[1], "wettbewerb": m[2], "stadion": m[3]}
            for m in self.coordinator.data if m[0].date() >= now().date()
        ]}
