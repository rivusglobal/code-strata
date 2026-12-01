# A large framework with a thousand plugins: Home Assistant

`layers.json` here is for [home-assistant/core](https://github.com/home-assistant/core) at commit
`384b4052d0ac0aa334574a4f022d125471ed248e` (11,220 Python modules after excluding tests and benchmarks). Home Assistant is Apache-2.0 licensed;
nothing of its source is copied here, only module names and the import graph between them.

![Rings view for Home Assistant: about eleven thousand integration modules on one ring, the 48 imports from the framework into them in lime](rings-dark.png)

## The rule

Home Assistant is a framework (`homeassistant.core`, `helpers`, `util`, `auth`, ...) plus more than a thousand integrations under
`homeassistant.components`. I read the intended direction as one rule: **integrations depend on the framework, never the other way**. The startup
modules (`bootstrap`, `runner`, `__main__`) sit on top because they have to name the integrations they load. This is my reading, not a rule I
found Home Assistant publish.

## What it finds

36,921 imports cross between layers; **48 go from the framework into a specific integration**. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/home-assistant/layers.json --modules examples/home-assistant/modules.json` (the scanned
source uses Python 3.14 syntax, so scanning it yourself needs Python 3.14).

- **`helpers/service` knows 19 integrations by name.** It imports `alarm_control_panel`, `camera`, `climate`, `cover`, `fan`, `light`, `lock`, `media_player`,
  `vacuum` and others: the generic service helper depends on the specific things it serves.
- **Other helpers reach into integrations too.** `helpers/network` imports `cloud` and `hassio`, `helpers/config_entry_flow` imports `cloud`,
  `onboarding` and `webhook`, `helpers/recorder` imports `recorder`, `helpers/script` imports `scene`, `logger` and `device_automation`, and
  several import `sensor`.
- **`core_config` imports `frontend`.** A foundation module depends on an optional integration.

Not fixed here: some may be deliberate, since the integrations at the bottom of these imports (`recorder`, `cloud`, `sensor`) are core to the product.
The page turns the question into a number: 48 places where the framework depends on one specific integration.

## The 48 imports

### framework imports integrations (48)

- `homeassistant.core_config` -> `homeassistant.components.frontend.storage`
- `homeassistant.helpers.aiohttp_client` -> `homeassistant.components.zeroconf`
- `homeassistant.helpers.area_registry` -> `homeassistant.components.sensor`
- `homeassistant.helpers.collection` -> `homeassistant.components.websocket_api`
- `homeassistant.helpers.condition.conditions` -> `homeassistant.components.sensor`
- `homeassistant.helpers.condition.entity_condition` -> `homeassistant.components.recorder.history`
- `homeassistant.helpers.config_entry_flow` -> `homeassistant.components.cloud`
- `homeassistant.helpers.config_entry_flow` -> `homeassistant.components.onboarding`
- `homeassistant.helpers.config_entry_flow` -> `homeassistant.components.webhook`
- `homeassistant.helpers.data_entry_flow` -> `homeassistant.components.http`
- `homeassistant.helpers.data_entry_flow` -> `homeassistant.components.http.data_validator`
- `homeassistant.helpers.intent` -> `homeassistant.components.homeassistant.exposed_entities`
- `homeassistant.helpers.llm` -> `homeassistant.components.conversation`
- `homeassistant.helpers.network` -> `homeassistant.components.cloud`
- `homeassistant.helpers.network` -> `homeassistant.components.hassio`
- `homeassistant.helpers.recorder` -> `homeassistant.components.recorder`
- `homeassistant.helpers.recorder` -> `homeassistant.components.recorder.basic_websocket_api`
- `homeassistant.helpers.script` -> `homeassistant.components.device_automation.action`
- `homeassistant.helpers.script` -> `homeassistant.components.logger`
- `homeassistant.helpers.script` -> `homeassistant.components.scene`
- `homeassistant.helpers.service` -> `homeassistant.components.ai_task`
- `homeassistant.helpers.service` -> `homeassistant.components.alarm_control_panel`
- `homeassistant.helpers.service` -> `homeassistant.components.assist_satellite`
- `homeassistant.helpers.service` -> `homeassistant.components.calendar`
- `homeassistant.helpers.service` -> `homeassistant.components.camera`
- `homeassistant.helpers.service` -> `homeassistant.components.climate`
- `homeassistant.helpers.service` -> `homeassistant.components.cover`
- `homeassistant.helpers.service` -> `homeassistant.components.fan`
- `homeassistant.helpers.service` -> `homeassistant.components.humidifier`
- `homeassistant.helpers.service` -> `homeassistant.components.light`
- `homeassistant.helpers.service` -> `homeassistant.components.lock`
- `homeassistant.helpers.service` -> `homeassistant.components.media_player`
- `homeassistant.helpers.service` -> `homeassistant.components.notify`
- `homeassistant.helpers.service` -> `homeassistant.components.remote`
- `homeassistant.helpers.service` -> `homeassistant.components.siren`
- `homeassistant.helpers.service` -> `homeassistant.components.todo`
- `homeassistant.helpers.service` -> `homeassistant.components.update`
- `homeassistant.helpers.service` -> `homeassistant.components.vacuum`
- `homeassistant.helpers.service` -> `homeassistant.components.water_heater`
- `homeassistant.helpers.state` -> `homeassistant.components.lock`
- `homeassistant.helpers.state` -> `homeassistant.components.sun`
- `homeassistant.helpers.system_info` -> `homeassistant.components.hassio`
- `homeassistant.helpers.template.states` -> `homeassistant.components.sensor`
- `homeassistant.helpers.translation` -> `homeassistant.components`
- `homeassistant.helpers.trigger_template_entity` -> `homeassistant.components.sensor`
- `homeassistant.helpers.trigger_template_entity` -> `homeassistant.components.sensor.helpers`
- `homeassistant.loader` -> `homeassistant.components`
- `homeassistant.setup` -> `homeassistant.components.persistent_notification`

