---
title: ZHA
description: Configure ControllerX with ZHA (zha_event) and find the controller ID (device IEEE address) of your device.
---

This integration (**`zha`**) listens to `zha_event` events. By default it builds the action by concatenating the command with its arguments; some controller classes interpret the payload themselves.

## Parameters

| Parameter | Description       | Default |
| --------- | ----------------- | ------- |
| `name`\*  | Integration name. | `zha`   |

_\* Required fields_

## How to extract the `controller` attribute

To find the controller ID for ZHA, go to `Developer Tools > Events`, subscribe to `zha_event` at the bottom of the page and start listening. Then, press any button on the controller and copy the `device_ieee` from the `data` object of the event. It looks like `00:67:88:56:06:78:9b:3f`.

## Aqara WXKG11LM single press

For `WXKG11LMSensorSwitchLightController`, set `single_press_on_off: true` if a single press only reports `on_off` (attribute `0`) and multi-presses only report the click count (attribute `32768`):

```yaml
integration:
  name: zha
  single_press_on_off: true
```

Leave this off if your switch also reports `on_off` during multi-presses, or one gesture can trigger both `single` and the multi-press action.
