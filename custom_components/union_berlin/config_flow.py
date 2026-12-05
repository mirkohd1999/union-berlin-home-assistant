from homeassistant import config_entries

class UnionConfigFlow(config_entries.ConfigFlow, domain="union_berlin"):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id("union_berlin")
        self._abort_if_unique_id_configured()
        return self.async_create_entry(title="Union Berlin", data={})
