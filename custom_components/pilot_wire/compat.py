"""Enums of the light and select integrations.

Home Assistant before 2026.11 doesn't have them.
"""

from enum import StrEnum

try:
    from homeassistant.components.light import (
        LightEntityStateAttribute,
        LightService,
        LightServiceArgument,
    )
    from homeassistant.components.select import (
        SelectEntityCapabilityAttribute,
        SelectService,
        SelectServiceArgument,
    )
except ImportError:

    class LightEntityStateAttribute(StrEnum):
        """State attributes of a light."""

        BRIGHTNESS = "brightness"

    class LightService(StrEnum):
        """Actions of a light."""

        TURN_ON = "turn_on"

    class LightServiceArgument(StrEnum):
        """Action fields of a light."""

        BRIGHTNESS = "brightness"

    class SelectEntityCapabilityAttribute(StrEnum):
        """Capability attributes of a select."""

        OPTIONS = "options"

    class SelectService(StrEnum):
        """Actions of a select."""

        SELECT_OPTION = "select_option"

    class SelectServiceArgument(StrEnum):
        """Action fields of a select."""

        OPTION = "option"


__all__ = [
    "LightEntityStateAttribute",
    "LightService",
    "LightServiceArgument",
    "SelectEntityCapabilityAttribute",
    "SelectService",
    "SelectServiceArgument",
]
